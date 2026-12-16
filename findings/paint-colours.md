# Paint colours

Data: [`data/paint.json`](../data/paint.json). Search: [colours](https://therym1br.github.io/gta6-vehicle-research/#t=colour).

## How paint works

A car's paint isn't one setting. It's a set of mod items, one per **paint layer**, each in its own slot:

| Layer | What it paints | Colour slot | Specular slot |
|---|---|---|---|
| 1 | body | `paint1_colour` `fdb508cb` | `paint1_specular` `ace68306` |
| 2 | body | `paint2_colour` `96853611` | `paint2_specular` `7f520968` |
| 3 | body | `paint3_colour` `5a3d8325` | `paint3_specular` `05271c29` |
| 4 | trim | `paint4_colour` `e2a9482f` | `paint4_specular` `68dbe4f2`, plus `paint4_type` `6791dbb5` |

The colour items are named `cmn_paint<layer>_colour_<colour>`. A colour needs its layer 1, 2 and 3 items to cover
the body; layer 4 is the trim. For example, black:

```
fdb508cb:cd483452   paint1_colour = cmn_paint1_colour_black
96853611:7d72166d   paint2_colour = cmn_paint2_colour_black
5a3d8325:82b443e2   paint3_colour = cmn_paint3_colour_black
```

## The colours

Seen on real cars (the codes are in `paint.json`, and any colour's code is `joaat("cmn_paint<n>_colour_<colour>")`):

| Colour | Where we saw it |
|---|---|
| `off_white` | The game's white police cars and ambulances. Most "white" emergency vehicles are this, not `white`. |
| `black` | Black patrol cars. A complete black also fills an unnamed slot `32a87bf6` with `f9fd95f8`. |
| `white` | An ambulance, a Riot, a '19 Buffalo. |
| `frost_white` | An ambulance. |
| `off_white2` | A pale white in several of the game's police presets. |
| `dark_green` | Sheriff green (Leonard County). |
| `taxi_yellow` | Taxis (Granger, Minivan). |
| `bright_red` + `lime` | Fire trucks. |
| `sage_green` | A '19 Buffalo. |

`red` and `spinnaker_blue` hash to codes in the same pattern but haven't been seen on a car yet.

## What we learned the hard way

- **The old colour wins.** If a car already has a colour item on a layer and you fit another one, the old one stays.
  Remove the old layer items first (`car.fit(new, old)` takes a list to remove), then fit the new ones.
- **`exterior_paint1_colour_*` is something else.** Fitting `exterior_paint1_colour_black` on white patrol cars left
  them white.
- **No finish part is known.** Nothing we found chooses gloss, satin or matte. Some presets come out satin and we
  can't change that yet.
- **Sheriff green isn't one item set.** A real Leonard County car wears `13ac6127` (dark_green, layer 1),
  `5efdceed` (off_white, layer 2), `6e0a9b3e` (dark_green, layer 3) and `beeaae72` in slot `32a87bf6`. Copy that
  combination for the exact look.

## Still open

- The name of slot `32a87bf6`, and of items `f9fd95f8` and `beeaae72` in it.
- Orange (the Coast Guard's boats), silver, grey and blue: no codes seen yet.
- What the specular and `paint4_type` items do to the look.
