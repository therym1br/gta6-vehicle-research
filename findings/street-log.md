# What the game spawns on the street (a one-off test run)

> **This was run once, out of curiosity and to see whether our logger worked. It won't be run again or kept up to
> date.** It's published as is, in case it's useful to someone. It isn't complete and hasn't been checked by hand.

On 16 Dec 2026 we added a logger to our SixM server that read the game's own traffic and parked cars while we drove
around, and saved each new set of parts and each new paint combination it saw.

## The data

| File | Rows | What a row is |
|---|---|---|
| [`models.csv`](../data/street-log/models.csv) | 146 | A vehicle model, with how many builds, paints and sightings it got. |
| [`builds.csv`](../data/street-log/builds.csv) | 1,501 | One set of parts a model spawned with, as `slot:item` codes. Paint and named wear slots are left out. |
| [`paints.csv`](../data/street-log/paints.csv) | 1,313 | One paint combination a model spawned in, a column per paint slot, with the build it was first seen on. |
| [`spawn-spots.csv`](../data/street-log/spawn-spots.csv) | 876 | A model's sightings in one 200 m square: how many, and their average world position. |

## A few things it showed

- One model can spawn in dozens of ways: the Boxville got 49 different builds and the Animus 42 paint combinations.
- 10 of the 146 models weren't on the vehicle list we use. They have an empty `name`.
- Most paint and part codes seen on traffic don't have a known name yet.

## Read it with care

- **It's a sample of a few drives** on PC, game version 1.0, traffic density 0.6. A model or colour not being here
  doesn't mean it doesn't spawn.
- **Sightings are rough.** The same model within 40 m of a recent sighting wasn't counted again, at most the 64
  nearest cars were read at a time, and locations were only recorded for the later drives.
- **Boats and aircraft are by model only**: their parts can't be read.
- **Police/emergency isn't marked.** The logger had a tag for it, but it flagged civilian cars too, so it's left out.

## How it was read

A test build of SixM with one extra, read-only script function that lists nearby vehicles and their parts. That
function isn't in released SixM. Model names and categories come from [Kerosene](https://github.com/ACDevkit/Kerosene)'s
vehicle list (MIT, see [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)).
