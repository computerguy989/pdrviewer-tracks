# PDR Viewer community track maps

Track map files for the PDR Viewer app. The app reads `index.json` from this
repository and lets you download any of these tracks straight into your own
track library, so you don't have to build a map for a circuit somebody has
already driven.

Everything here is public domain under [CC0](LICENSE) -- use it for anything,
no attribution needed.

## Contributing a track

Record a session at the circuit, open it in PDR Viewer, and use
**Track tools -> Share this track**. That exports the `.gpx` and starts a
submission with the details already filled in. Tracks are reviewed before
being merged, so expect a short delay.

**One hard rule: the track must come from your own recorded GPS data.**

Do not submit track maps extracted or converted from a vehicle
manufacturer's built-in circuit database, from commercial timing products, or
from anyone else's mapping data. Those aren't yours to place in the public
domain, and a single one of them poisons the whole repository for everyone
downstream. A track you drove and recorded yourself is fine; a track you
copied out of another product is not.

## What makes a good submission

- A clean, complete lap -- no in-lap or out-lap, no pit entry
- Recorded with a decent GPS lock (the app will show a warning if fixes are missing)
- Named the way the circuit is normally called, plus the configuration if the
  venue runs more than one (e.g. "NJMP Thunderbolt", "Autobahn Country Club North")

## index.json format

```json
{
  "version": 1,
  "license": "CC0-1.0",
  "tracks": [
    {
      "name": "Road Atlanta",
      "file": "tracks/road-atlanta.gpx",
      "location": "Braselton, Georgia, USA",
      "lengthMeters": 4060.0,
      "waypoints": 1108,
      "startLat": 34.143156,
      "startLon": -83.818682,
      "contributor": "computerguy989"
    }
  ]
}
```

`startLat`/`startLon` let the app tell you which of these tracks matches a
recording you already have, without downloading every file first.

PDR Viewer is an independent app and is not affiliated with, endorsed by, or
sponsored by any vehicle manufacturer.
