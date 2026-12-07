#!/usr/bin/env python3
"""Validate index.json and every track GPX in this repository.

Standard library only. Exits non-zero and prints one line per problem.
Checks:
  - index.json parses, has version 1 and a "tracks" list
  - every entry has a non-empty name and a safe relative tracks/*.gpx path
    that exists; no duplicate files
  - every .gpx under tracks/ is listed in index.json
  - every GPX is well-formed XML with a <gpx> root and at least one <trkpt>
  - every trkpt has numeric lat in [-90, 90] and lon in [-180, 180]
  - no <time> or <metadata> elements (no timestamps / personal metadata)
  - optional numeric fields in index.json (lengthMeters, waypoints,
    startLat, startLon) have the right types and ranges
"""
import json
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_GPX_BYTES = 8_000_000  # same cap the app enforces on download
SUPPORTED_INDEX_VERSION = 1

errors = []


def err(msg):
    errors.append(msg)


def local(tag):
    return tag.rsplit("}", 1)[-1]


def safe_repo_path(p):
    if not isinstance(p, str) or not p or p.startswith("/") or not p.lower().endswith(".gpx"):
        return False
    if any(ord(c) < 0x20 or ord(c) == 0x7F or c in "\\:%?#" for c in p):
        return False
    return all(part not in ("", ".", "..") for part in p.split("/"))


def finite_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def check_gpx(path):
    rel = path.relative_to(ROOT).as_posix()
    size = path.stat().st_size
    if size > MAX_GPX_BYTES:
        err(f"{rel}: {size} bytes exceeds {MAX_GPX_BYTES}")
        return
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as e:
        err(f"{rel}: not well-formed XML: {e}")
        return
    if local(root.tag) != "gpx":
        err(f"{rel}: root element is <{local(root.tag)}>, expected <gpx>")
    trkpts = 0
    for el in root.iter():
        name = local(el.tag)
        if name in ("time", "metadata"):
            err(f"{rel}: contains <{name}>; remove timestamps/metadata before publishing")
        elif name == "trkpt":
            trkpts += 1
            try:
                lat = float(el.get("lat"))
                lon = float(el.get("lon"))
            except (TypeError, ValueError):
                err(f"{rel}: trkpt #{trkpts} has missing or non-numeric lat/lon")
                continue
            if not (math.isfinite(lat) and -90.0 <= lat <= 90.0):
                err(f"{rel}: trkpt #{trkpts} lat {lat} out of range")
            if not (math.isfinite(lon) and -180.0 <= lon <= 180.0):
                err(f"{rel}: trkpt #{trkpts} lon {lon} out of range")
    if trkpts == 0:
        err(f"{rel}: no <trkpt> elements")
    return trkpts


def main():
    index_path = ROOT / "index.json"
    try:
        index = json.loads(index_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        err(f"index.json: cannot parse: {e}")
        index = None

    listed = set()
    if isinstance(index, dict):
        if index.get("version") != SUPPORTED_INDEX_VERSION:
            err(f"index.json: version must be {SUPPORTED_INDEX_VERSION}")
        tracks = index.get("tracks")
        if not isinstance(tracks, list):
            err('index.json: "tracks" must be a list')
            tracks = []
        for i, t in enumerate(tracks):
            where = f"index.json tracks[{i}]"
            if not isinstance(t, dict):
                err(f"{where}: not an object")
                continue
            name = t.get("name")
            if not isinstance(name, str) or not name.strip():
                err(f"{where}: missing or empty name")
            f = t.get("file")
            if not safe_repo_path(f) or not f.startswith("tracks/"):
                err(f"{where}: unsafe or invalid file path {f!r}")
                continue
            if f in listed:
                err(f"{where}: duplicate file {f}")
            listed.add(f)
            if not (ROOT / f).is_file():
                err(f"{where}: file {f} does not exist")
            for key in ("lengthMeters", "startLat", "startLon"):
                if key in t and not finite_number(t[key]):
                    err(f"{where}: {key} must be a number")
            if "waypoints" in t and (not isinstance(t["waypoints"], int) or isinstance(t["waypoints"], bool) or t["waypoints"] < 1):
                err(f"{where}: waypoints must be a positive integer")
            if finite_number(t.get("startLat")) and not -90 <= t["startLat"] <= 90:
                err(f"{where}: startLat out of range")
            if finite_number(t.get("startLon")) and not -180 <= t["startLon"] <= 180:
                err(f"{where}: startLon out of range")
            for key in ("location", "contributor"):
                if key in t and t[key] is not None and not isinstance(t[key], str):
                    err(f"{where}: {key} must be a string")
    elif index is not None:
        err("index.json: top level must be an object")

    gpx_files = sorted((ROOT / "tracks").rglob("*")) if (ROOT / "tracks").is_dir() else []
    checked = 0
    for p in gpx_files:
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        if p.suffix.lower() != ".gpx":
            err(f"{rel}: unexpected non-.gpx file under tracks/")
            continue
        if rel not in listed:
            err(f"{rel}: not listed in index.json")
        check_gpx(p)
        checked += 1

    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        print(f"{len(errors)} problem(s) found.")
        return 1
    print(f"OK: index.json has {len(listed)} track(s); {checked} GPX file(s) validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
