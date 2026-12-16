# Reading and fitting parts with SixM

[SixM](https://github.com/traidy2222/sixm) gives Lua scripts two calls for a car's parts. Full details are in SixM's
own scripting reference (`docs/modding/reference.md`); this is what we learned using them.

## `car.looks()`: read

Gives `{kit, parts = {{slot, item}, ...}}` for the car you're in, as hex strings, paint and livery first. This is how
every code in this repository was found: get in a real police car on the street, read it, save it.

- **Aircraft, boats and (at the time of writing) motorcycles can't be read.** Fitting parts on a motorcycle works;
  reading them doesn't, so motorcycles can't be copied.
- Up to 256 items per car. Our biggest police cars have about 160.

## `car.fit(looks, remove)`: fit

Fits the game's own mod items on the car you're driving: parts, liveries, light sets, paint. It takes what
`car.looks()` gives. Added to SixM by our pull request [#430](https://github.com/traidy2222/sixm/pull/430) (merged;
in SixM from build 194).

- **Driver's seat, your own car, standing still.**
- **`remove` goes first.** Use it to swap a livery, a light set or a colour: the old item stays otherwise.
- **The kit must match.** If you pass a `kit`, it must be the car's own; `car.fit` never changes the kit. Spawn the
  right model, or apply the preset first (see [presets](presets-and-kits.md)), then fit.
- **The game doesn't say whether an item took.** An item the model has no slot for is ignored, and one it has no
  drawable for is fitted but not drawn (the police Tempesta's body is one).
- It answers `false` and a reason when nothing could be sent.

## Recipes

**Exact copy of a real car:** take its parts from [`street-copies.json`](../data/street-copies.json), spawn the same
model (`model_hash`), get in, and `car.fit({kit = copy.kit, parts = pairs})`, where `pairs` is each part as
`{slot, item}`.

**Clean copy:** the same, but leave out the `wear_*` slots' items and add the six `cmn_wearstate_*_clean` items
([wear](wear-and-condition.md)).

**Repaint:** `car.fit(new_colour_items, old_colour_items)`, both lists covering layers 1 to 3 ([paint](paint-colours.md)).

**Unmarked:** leave out the livery and light items, and give it an everyday colour.
