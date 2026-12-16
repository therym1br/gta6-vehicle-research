# Adding to this

Thanks for helping. Anything found in a running game is welcome: a name, a colour, a preset that works or doesn't,
a correction.

## The easy way: open an issue

[New issue](https://github.com/therym1br/gta6-vehicle-research/issues/new/choose) and pick a form:
- **New name or code**: a name you think a code has, and where you saw the code.
- **Test result**: a preset, livery or car you tried, and what happened.
- **Correction**: something here that's wrong.

## The direct way: a pull request

1. Edit the file in `data/` (keep the format; one row or entry per finding).
2. For a name, add a row to `data/names.tsv`: `hash`, `name`, `kind` (`item` or `slot`), `source` (your name and
   "own research", or where it came from), `evidence` (where the code was seen, and what pattern the name fits).
3. Run `python tools/check.py` (it hashes every name again) and `python tools/build_index.py` (rebuilds the search).
4. Open the pull request. The same check runs on it automatically.

## Rules

- **Only what you can share under MIT.** Your own findings, or data whose licence allows MIT (with its notice added
  to `THIRD_PARTY_NOTICES.md`). No data from GPL projects (Save Garage, the Florinida library), no game files, no
  ripped assets.
- **Evidence, not guesses.** A name is kept when its hash matches a code seen in game *and* it fits a pattern. Say
  which build of the game and of SixM you used.
- **Credit.** Your name goes in the `source` column and the changelog. By contributing you agree your contribution is
  under the MIT licence.
- Be kind; see [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
