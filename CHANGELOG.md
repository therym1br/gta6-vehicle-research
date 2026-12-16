# Changelog

## Unreleased

- Added `data/street-log/`: a one-off log of what the game's traffic spawned on a few drives (146 models, 1,501 builds,
  1,313 paint combinations, spawn spots). Run out of curiosity and to test a logger; it won't be run again or updated.

## 1.1.0 (16 Dec 2026)

The re-check.
- Police preset results re-checked after the fixes: 298 answers now (30 more street copies), 257 work, 8 work with a
  known issue, 5 changed again and waiting for a look, 2 not right yet, 26 taken out.
- `police-presets-in-sixm`: `verdict` is the latest answer; new statuses "not right yet" and "re-checked after a fix:
  still not right"; the write-up has a section on what the re-check found.

## 1.0.0 (16 Dec 2026)

First release.
- 336 names (234 our own, 102 from NotHGM's gta6-hash-database), every one checked with joaat.
- 42 real emergency and service vehicles copied off the street, 5,901 parts.
- 12 paint colours with their four layer codes; the wear and condition parts.
- 268 in-game test results for the game's police, fire and EMS presets in SixM (client build 192).
- Search page, command-line search, hash calculator, data checker (runs on every push).
