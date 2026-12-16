# Presets and kits

## Words

- **Kit**: the set of parts a car can take. A police car is the same model as the civilian one, on its police kit
  (Save Garage calls this a "spec"). `car.looks()` gives it as `kit`.
- **Preset**: a complete look the game builds a car with: a kit plus every part. The police presets are named like
  `bison1800_police_excon_rarevehicles_preset1` (`2f56bea2`). The code is joaat of the name.

## Applying a preset (`_APPLY_VEHICLE_PRESET_BY_HASH`)

Tested on 16 Dec 2026 on a plain car the player spawned, in the driver's seat, stopped:

| Car | Preset | Kit before → after | What it looked like |
|---|---|---|---|
| Bison 1800 | `2f56bea2` bison1800_police_excon_rarevehicles_preset1 | `b15d46ff` → `70612be3` | Police truck, Lummox County Sheriff livery, light bar, push bar. **No rear bumper.** |
| Coquette D10 (`coquette4`) | `a5088879` coquette4_excon_police_capri_preset1 | `c5d61e8b` → `40aaa8f5` | City of Capri police car with light bar, but **black** (real ones are off-white). |
| Tempesta | `1f500350` tempesta_excon_police_oceanbeach_preset1 | `c26db349` → `badbdc96` | **Body invisible**: wheels, light bar, plate and driver only. |

What this shows:
- **The preset switches the kit by itself.** Every "after" kit is that car's police kit; nothing needs setting first.
- **Copies of real police cars have the same kits** the presets set: Bison 1800 `70612be3` (3 copies), Coquette D10
  Capri `40aaa8f5`, Tempesta `badbdc96`.
- **A preset isn't always what's on the street.** The Coquette's preset is black, the real ones are off-white. The
  Bison's preset has no rear bumper, a real Lummox County Sheriff Bison does. Copying a real car (see
  [`street-copies.json`](../data/street-copies.json)) gives the exact street look.
- **The Tempesta's police body won't build on a spawned car**, by preset or by copying a real one: the body part
  (`tempesta_chassis_police`) is fitted but not drawn. The police Tempesta only exists on the street for now.
- Calling the native with a **kit** code instead of a preset code (we did, at first, with `70612be3`) gives a random
  stock look.
- Reading the parts straight after the call shows the old count, though the look has changed. The game seems to
  apply the parts a moment later.
