# GTA VI vehicle research

[![Data check](https://github.com/therym1br/gta6-vehicle-research/actions/workflows/check.yml/badge.svg)](https://github.com/therym1br/gta6-vehicle-research/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Open data on GTA VI's vehicle parts, worked out in a running game through the [SixM](https://github.com/traidy2222/sixm)
multiplayer mod: what the parts are called, how paint works, every part on real police and EMS cars, and which of
the game's police presets work when you spawn them.

**Search it all: https://therym1br.github.io/gta6-vehicle-research/** (names, codes, cars, departments; type any
name to get its code).

By **Rym1br**. Free to use under the [MIT licence](LICENSE): keep the copyright notice and you're set.

## What's here

| File | What it is |
|---|---|
| [`data/names.tsv`](data/names.tsv) | 336 part and slot names with their codes, where each came from and the evidence. |
| [`data/paint.json`](data/paint.json) | How paint works: the 4 paint layers, their slots, 12 colours with each layer's code. |
| [`data/condition.json`](data/condition.json) | Wear slots, the "clean" parts, each model's clean/used/worn/tarnished/rusty parts. |
| [`data/street-copies.json`](data/street-copies.json) | 42 real police, sheriff, fire, EMS and taxi vehicles copied off the street: every part (5,901). Also as [`street-copies-parts.csv`](data/street-copies-parts.csv). |
| [`data/police-presets-in-sixm.json`](data/police-presets-in-sixm.json) | 298 in-game test results, re-checked after fixing: the game's police presets in 22 departments, what worked, what didn't and why. Also as [`.csv`](data/police-presets-in-sixm.csv). |
| [`data/departments.json`](data/departments.json) | The departments, as the game names them. |
| [`data/street-log/`](data/street-log) | **One-off test run, not maintained.** What the game's traffic spawned on a few drives: 146 models, 1,501 builds, 1,313 paint combinations. [Read this first](findings/street-log.md). |
| [`findings/`](findings) | The write-ups: what we found and how. |

## The short version

- **Every code is a name hash.** A part code is `joaat(name)` of its lower-case name: `cmn_paint1_colour_black` is
  `cd483452`. `python tools/joaat.py <name>` works it out.
- **Paint is three items, one per layer.** `cmn_paint<layer>_colour_<colour>`, layers 1–3 for the body, 4 for trim.
  Most "white" police cars are `off_white`. [More](findings/paint-colours.md)
- **A preset's own paint wins.** Fit a new colour on top of a preset and the old one stays: take the old colour
  items off first. [More](findings/police-presets-in-sixm.md)
- **Street cars come with their dirt.** Copy a real car and you get its rust and grime too; fit the six
  `cmn_wearstate_*_clean` items to clean it. [More](findings/wear-and-condition.md)
- **A preset fits its police kit by itself.** The game's `_APPLY_VEHICLE_PRESET_BY_HASH` switches the car to the
  police kit, and copies of real police cars have the same kits. [More](findings/presets-and-kits.md)
- **Some things don't work (yet).** The invisible Riot slicktop, the police Tempesta body on a spawned car, no
  known part for gloss/satin/matte, motorcycles can't be read. [More](findings/sixm-scripting.md)

## Use it

**In a SixM script**, fit a copied car's exact look on the car you're driving (`car.fit` is merged into SixM and
ships with build 194):

```lua
-- parts from data/street-copies.json: "slot:item" pairs
car.fit({ parts = { {"fdb508cb","07446f7b"}, {"96853611","5efdceed"}, {"5a3d8325","f124d5aa"} } })  -- off-white
```

**From the command line** (Python 3.8+, nothing to install):

```
python tools/search.py off_white               # everything mentioning off_white
python tools/search.py 07446f7b                # a code: its name and every car that has it
python tools/search.py --type copy sheriff     # only copied cars
python tools/search.py --hash wear_bodywork    # a name's code, and whether we know it
python tools/check.py                          # check every file (also run on every push)
```

**In a spreadsheet:** open the `.csv` files in `data/`.

## Where this came from

Everything was read from a running game (PC, version 1.0, through SixM client build 192) on our own server in
December 2026:
- **Codes** come from SixM's `car.looks()`, which lists every part fitted to the car you're in.
- **Names** are guesses from the game's own naming patterns, kept only when their hash matches a code we read and
  they fit a pattern (a colour must match all of its layers at once). [How](findings/how-names-were-found.md)
- **Test results** come from spawning each preset in game, looking at it, and writing down what was wrong.

SixM's `car.fit()`, which fits these parts from a script, is our own pull request to SixM
([#430](https://github.com/traidy2222/sixm/pull/430)).

## Credits

- **Rym1br**: the research, the in-game testing, the data.
- **NotHGM's [gta6-hash-database](https://github.com/NotHGM/gta6-hash-database)** (MIT): 102 of the names, marked on
  each row. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
- With thanks to [Save Garage](https://github.com/NotHGM/save-garage) (NotHGM), the
  [Florinida Research Library](https://github.com/ItsMK1/florinida-research-library) (ItsMK1) and
  [gta6-runtime-hashes](https://github.com/shyncf-source/gta6-runtime-hashes) (shyncf), which we learned from. None of
  their data is in here (their licences don't allow it); go to them for preset part lists, the livery table and
  shop labels.

Using this data? A link back is appreciated: GitHub's **Cite this repository** button (from
[CITATION.cff](CITATION.cff)) gives the reference.

## Add to it

Found a name, a colour, or a preset that does or doesn't work? [Open an issue](https://github.com/therym1br/gta6-vehicle-research/issues/new/choose)
or a pull request: see [CONTRIBUTING.md](CONTRIBUTING.md).

---

Fan research. Not affiliated with or endorsed by Rockstar Games or Take-Two Interactive. Grand Theft Auto is their
trademark. No game files are included.
