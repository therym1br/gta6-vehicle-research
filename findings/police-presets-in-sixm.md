# The game's police presets in SixM: an in-game test

Data: [`data/police-presets-in-sixm.json`](../data/police-presets-in-sixm.json) (also [`.csv`](../data/police-presets-in-sixm.csv)).
Search: [SixM tests](https://therym1br.github.io/gta6-vehicle-research/#t=review).

On 16 Dec 2026 we spawned every police, sheriff, fire and EMS vehicle on our server (SixM client build 192), one
department at a time, looked at each one in game and answered yes or no with a note. We fixed what we could, and the
same day the tester went through every fixed one again. **298 answers, 33 presets, 22 departments.**

## How each vehicle was tested (`tested_as`)

| Tested as | What was spawned |
|---|---|
| the game's preset as it is | The preset, untouched. |
| preset + department livery and lights | The preset with one department's livery and light set fitted on top. |
| preset, livery and lights off (unmarked) | The preset with its livery and lights taken off. |
| livery on a plain vehicle | A plain boat, helicopter or van with the department's livery. |
| copied street car | A real car copied part by part off the street (see `street-copies.json`). |

## Results

| Now | Count |
|---|---|
| Works | 257 |
| Works, with a known issue (in its notes) | 8 |
| Changed after the re-check, waiting for another look | 5 |
| Not right yet | 2 |
| Taken out (doesn't work) | 26 |

`verdict` is the tester's latest answer: yes 240 times, no 57 times, "broken" once. A "no" can be a note ("correct
green", "lights work now"), so read `status` and `notes` for where a vehicle stands.

## The re-check

After the first round of fixes the tester looked at every changed vehicle again. 80 answers went from no to yes, and
30 street copies that the first pass had missed were tested (29 yes). What the re-check found:

- **Department colours work** once the department's colour is taken from a real copied car: Leonard County's green
  and white is the one off its copied Lowline.
- **Cases or crates in the back** of the Bison 1800 slicktop (`0846075e`) come and go at random and are gone after a
  respawn: the game's own build. Trunk accessories on the Bison 1800 (`a5c7ced3`) are random too.
- **A pearlescent red** shows through green on the Sovereign 107 helicopter (not fixed yet).
- **The SHERIFF text** on one Blast slicktop (`f6f6c993`, Leonard County) runs over the car's own markings, which
  the other sheriff Blasts don't do (not fixed yet).

## What went wrong, and the fixes

- **Wrong colour (most of the "no" answers).** A preset's own body paint beats a department colour fitted after it.
  Fix: take the preset's colour items off, then fit the department's. See [paint](paint-colours.md).
- **Unmarked cars all the same colour.** Fix: an everyday colour each spawn (black, white, off-white, frost white,
  pale white, dark green).
- **Lights that don't work.** The unmarked Montagne preset (`d054c877`) has light parts but no light pattern
  item, so nothing flashes. Fix: add the department's light pattern.
- **Slicktops that came out plain.** The Blast slicktop (`f6f6c993`) has no livery of its own. Fix: fit the
  department's livery and lights.
- **Copied cars came out dirty.** Fix: the clean wear items. See [wear](wear-and-condition.md).
- **A tracker part on Riots.** `military_tracker` (`6cfddd3e`) sits on some Riot presets; leave it out.

## Doesn't work (taken out)

- **Riot slicktop `2ad00ec2`**: comes out invisible. The other slicktop, `98a26a65`, works.
- **Bison 1800 `2f56bea2`** (bison1800_police_excon_rarevehicles_preset1) with most departments' liveries: odd
  underglow. It's fine with the Kelly and Lummox County liveries.
- Near-identical repeats (several Riots in Capri and Vice-Dale) and a few that showed up in the wrong department.

## Known issues we can't fix yet

- **Finish**: some come out satin or matte, not gloss; no part is known that sets it.
- **A box on the roof** of the '95 Bison 900 where a light bar would sit; it has none.
- **No lights** on boats and on some livery-only vehicles: those models may have no light parts.
- **Orange** for the Coast Guard's boats: no orange paint code known yet.
- **The driver's door** can come out a different colour on older models (`854b47c9`): the game does that.

The presets' own part lists aren't here: they're in [Save Garage](https://github.com/NotHGM/save-garage) by NotHGM
(GPL-3.0). Look a preset up there by its code.
