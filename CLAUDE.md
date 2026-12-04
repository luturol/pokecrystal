# Development instructions

This repository is a fork of pret/pokecrystal that makes every Pokémon
obtainable in one save. See [README.md](README.md),
[docs/single_player_changes.md](docs/single_player_changes.md) (features and
roadmap) and [docs/UPSTREAM_BUG_AUDIT.md](docs/UPSTREAM_BUG_AUDIT.md)
(inherited bugs and engine limits).

Build with RGBDS 1.0.4: `make crystal`.


## Mandatory save compatibility policy

The project owner plays the ROM on a phone emulator and continues the same
playthrough across releases. Existing battery saves (`.sav`) must keep working.

For every change:

- Keep the SRAM layout and every persistent data offset. Compare the WRAM and
  SRAM symbols of `pokecrystal.sym` before and after a change: none may move.
- Keep existing Pokémon, item, move, map and event flag identifiers, and never
  reorder them. New event flags go in unused slots.
- New event flags start cleared in existing saves: make sure that is the right
  state, and that new content stays reachable for players who already passed
  the related story milestone.
- Keep party, PC boxes, bag, Pokédex, badges, money, play time, RTC and story
  progress.
- Test with copies of saves, never the player's original file. Load a battery
  save made with the previous release, check the data, save again with the new
  ROM, reload and check again.
- Emulator save states are not compatible across ROM versions and are never
  evidence of battery-save compatibility.

If a change needs an incompatible save format: stop before implementing it,
explain the limitation and the affected data, propose a compatible
alternative or a versioned migration, and wait for explicit approval.

Every implementation report and release note must classify save
compatibility as one of: **fully backward compatible — validated**,
**expected to be compatible — validation pending**, **compatible with
migration**, or **incompatible — explicit approval required**. A successful
build is not proof of compatibility.


## Engine limits for new content

See the table at the end of
[docs/UPSTREAM_BUG_AUDIT.md](docs/UPSTREAM_BUG_AUDIT.md): at most 5 nested
script calls, 15 `object_event`s per map, 32 sprite graphics loaded at once,
23 outdoor sprites per map group, 256 metatiles per tileset, and wild species
1–251.


## Repository safety

Do not commit, push, merge upstream, rebase, stash, reset, discard or clean
the working tree unless the project owner asks for it.
