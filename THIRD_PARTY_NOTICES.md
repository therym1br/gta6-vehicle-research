# Third-party notices

## NotHGM's gta6-hash-database (MIT)

102 rows of `data/names.tsv` (marked `NotHGM/gta6-hash-database (MIT)` in the `source` column) are names from
https://github.com/NotHGM/gta6-hash-database, commit 66a512b7, for codes we read off real cars. The same names
appear as `slot_name` / `item_name` in `data/street-copies.json`, `data/street-copies-parts.csv` and the search
index. Its licence:

```
MIT License

Copyright (c) 2026 NotHGM

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Kerosene (MIT)

The `name` and `category` values in `data/street-log/*.csv` come from the vehicle list of
https://github.com/ACDevkit/Kerosene. MIT licence, Copyright (c) 2026 ACDevkit and the Kerosene contributors
(https://github.com/ACDevkit/Kerosene, https://kerosene.gg). Its permission notice is the same MIT text as above.

## Not included, on purpose

These are great resources we learned from, but their licences don't allow putting their data in an MIT repository,
so none of it is here. Go to the source:

- **Save Garage** by NotHGM (https://github.com/NotHGM/save-garage, GPL-3.0 with additional terms): the full part
  lists of the game's police, fire and EMS presets and each police model's department liveries and light sets. Our
  test results (`data/police-presets-in-sixm.json`) name presets only by their hash, so you can look them up there.
- **Florinida Research Library** by ItsMK1 (https://github.com/ItsMK1/florinida-research-library,
  GPL-3.0-or-later): the game's livery table. Our livery test rows give the vehicle and department, not the livery
  code.
- **gta6-runtime-hashes** by shyncf (https://github.com/shyncf-source/gta6-runtime-hashes): the game's shop list
  with English labels. No licence is stated, so we only point to it.

Nothing in this repository was taken from game files. Every code was read from a running game through SixM's
scripting (`car.looks()`), or is the joaat hash of a name we can show.
