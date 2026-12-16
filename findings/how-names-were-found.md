# How the names were found

`car.looks()` only gives codes. A code is `joaat(name)`, the game's one-way name hash, so a name can't be worked back
from its code: you guess names and keep the ones whose hash matches.

1. **Collect real codes.** Every slot and item code read off real cars with `car.looks()` (about 6,000 parts on 42
   cars, plus our own spawns).
2. **Look them up.** [NotHGM's gta6-hash-database](https://github.com/NotHGM/gta6-hash-database) named about 8% of
   them (102 here, marked with its name in `names.tsv`).
3. **Guess from patterns.** The game names parts consistently (`cmn_paint1_colour_black`, `burrito_clean`,
   `respray_ext_bonnet`). A small tool combined the patterns' parts (layers, colour words, model names, slot words)
   and hashed every combination.
4. **Keep only patterns, not lucky hits.** With hundreds of millions of guesses, a few will match a code by
   chance: decoy runs (guessing against random codes) gave about 2 chance hits per 126 million guesses. So a name is
   kept only when it fits a pattern that matches more than once: a colour must match **all three of its layers on the
   same cars**; a slot name must match the slot the item sits in on every car.
5. **Check every row.** `tools/check.py` hashes every name again on every push; a typo can't get in.

Each row of `data/names.tsv` says where its name came from and the evidence for it.

## Try it yourself

```
python tools/joaat.py cmn_paint1_colour_orange cmn_paint2_colour_orange cmn_paint3_colour_orange
python tools/search.py <code>
```

If a guess gives a code that appears on real cars in our data, that's a finding:
[open an issue](https://github.com/therym1br/gta6-vehicle-research/issues/new/choose).
