# Wear and condition

Data: [`data/condition.json`](../data/condition.json).

Dirt, rust and wear are mod items too, each in a `wear_*` slot:

| Slot | Code | "Clean" item | Code |
|---|---|---|---|
| `wear_bodywork` | `fde34ad2` | `cmn_wearstate_bodywork_clean` | `0baf33d1` |
| `wear_wheels` | `369585aa` | `cmn_wearstate_wheels_clean` | `94b4b4bc` |
| `wear_tires` | `2c29ea96` | `cmn_wearstate_tires_clean` | `94dd81f3` |
| `wear_engine` | `2a69584d` | `cmn_wearstate_engine_clean` | `f9c270bb` |
| `wear_interior` | `542b6530` | `cmn_wearstate_interior_clean` | `1296d630` |
| `wear_exhaust` | `082beb2b` | `cmn_wearstate_exhaust_clean` | `1dfb7dd6` |
| `wear_truckbed` | `582e3d32` | | |

Each model also has its own condition parts, named `<model>_clean`, `<model>_used`, `<model>_worn`,
`<model>_tarnished` and `<model>_rusty` (for example `burrito_rusty`). `condition.json` lists the codes for 22
models.

## Why it matters

A car copied off the street brings its wear with it. Our copy of a Belville Burrito came out rusty, and a Vice-Dale
Lowline came out with a dark, dirty windscreen. Leaving out the copied car's own `wear_*` entries and fitting the six
clean items gives a clean car with everything else exactly as it was.
