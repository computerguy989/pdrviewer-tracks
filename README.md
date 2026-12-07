# PDR Viewer community track maps

Track map files for the PDR Viewer app. The app reads `index.json` from this
repository and lets you download any of these tracks straight into your own
track library, so you don't have to build a map for a circuit somebody has
already driven.

Everything here is public domain under [CC0](LICENSE) -- use it for anything,
no attribution needed.

## Using a track

In PDR Viewer, open **Track tools -> Community tracks...** and tap
**Download** next to a circuit. You need a track library folder set first;
the `.gpx` is saved into that folder under the track's name. An existing file
is never overwritten -- if you already have a different track with the same
name, the download is saved as "Name (2)" instead.

Once it's in your library, a downloaded track behaves exactly like one you
made yourself: the app's automatic track detection matches your recordings
against everything in the library folder, and you can also pick it by hand.

## Contributing a track

1. Record a session at the circuit and turn it into a track map in PDR Viewer
   (**Track tools -> Track from recording...**), then select that track.
2. Open **Track tools -> Share this track...**, fill in the circuit location
   and (optionally) the name to credit, and tick the box confirming the track
   comes from your own recorded GPS data and that you dedicate it to the
   public domain.
3. Tap **Export GPX...** and save the file.
4. Tap **Continue to Submit...**. This opens a new GitHub issue on this
   repository with the details already filled in. Attach the `.gpx` you just
   exported and submit the issue (you need a GitHub account).

Nothing is uploaded by the app itself. Submissions may be added or edited at
the maintainer's discretion, so a track may not appear right away, or at all.

**One hard rule: the track must come from your own recorded GPS data.**

Do not submit track maps extracted or converted from a vehicle
manufacturer's built-in circuit database, from commercial timing products, or
from anyone else's mapping data. Those aren't yours to place in the public
domain, and a single one of them poisons the whole repository for everyone
downstream. A track you drove and recorded yourself is fine; a track you
copied out of another product is not.

By submitting a track you confirm that it is derived from your own recorded
GPS data and that you dedicate it to the public domain under
[CC0 1.0 Universal](LICENSE).

## What makes a good submission

- A clean, complete lap -- no in-lap or out-lap, no pit entry
- Recorded with a decent GPS lock (the app will show a warning if fixes are missing)
- Named the way the circuit is normally called, plus the configuration if the
  venue runs more than one (e.g. "NJMP Thunderbolt", "Autobahn Country Club North")

Published files contain only the track points: timestamps and other
`<metadata>` are removed before a track is added here.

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
      "lengthMeters": 4060.3,
      "waypoints": 1108,
      "startLat": 34.143156,
      "startLon": -83.818682,
      "contributor": "computerguy989"
    }
  ]
}
```

`name` and `file` (a relative `tracks/*.gpx` path) are required. The app
shows `location`, `lengthMeters` and `contributor` in the track list.
`waypoints`, `startLat` and `startLon` are informational; the current app
does not use them (track matching happens after download, against your local
library).

`version` is bumped only for a breaking change to this format; older app
versions then show an "update the app" message instead of misreading the
list.

## Checks

Every push and pull request runs `scripts/validate.py` (Python standard
library only), which checks that `index.json` parses and points at existing
files, and that each GPX is well-formed, has track points with valid
coordinates, and carries no `<time>` or `<metadata>`. Run it locally with
`python3 scripts/validate.py`.

PDR Viewer is an independent app and is not affiliated with, endorsed by, or
sponsored by any vehicle manufacturer.
