# Changelog

Versions follow the roadmap phases in
[docs/single_player_changes.md](docs/single_player_changes.md). Every
version keeps battery saves (`.sav`) from the earlier ones working.

## Unreleased

**Save compatibility: fully backward compatible — validated** (saves from
1.8.0).

### New

- **More wild Pokémon in Johto before the Elite Four** (Phase 1.7.1):
  Pikachu, Clefairy, Houndour, Murkrow, Slugma, Magmar, Misdreavus, Grimer,
  Electabuzz, Chansey and Larvitar. See
  [docs/single_player_changes.md](docs/single_player_changes.md#phase-171--more-wild-pokémon-in-johto).
- **Baby Pokémon in the wild** (Phase 1.7.2): Pichu, Cleffa, Igglybuff,
  Togepi, Tyrogue, Smoochum, Elekid and Magby in Johto before the Elite
  Four. See
  [docs/single_player_changes.md](docs/single_player_changes.md#phase-172--baby-pokémon-in-the-wild).

### QA

- `t_wild_johto` checks the new encounters; the runner uses the latest tag
  (including `HEAD` with uncommitted changes) as the save baseline.
- The QA environment needs Pillow as well as PyBoy.

## 1.8.0

First tagged release. It contains every phase so far.

**Save compatibility: fully backward compatible — validated.** Saves from
any earlier build of this fork load and keep working.

### New

- **All 251 Pokémon in one save** (phases 1 to 1.7): Gold and Silver
  exclusives and all six starters in the wild; Zapdos, Moltres, Articuno and
  Mewtwo; Omanyte and Kabuto; Celebi through the GS Ball; a Mew event on
  Cinnabar Island; the five Johto legendaries before the Elite Four, with a
  Silver Wing side quest in Cianwood.
- **Seafoam Islands and Cerulean Cave**, rebuilt from Pokémon Red.
- **Evolutions without trading**: Kadabra, Machoke, Graveler and Haunter
  evolve by level; King's Rock, Metal Coat, Dragon Scale and Up-Grade work
  from the Bag; an evolution shop in Goldenrod.
- **Friendship**: value and evolution notice on the stats screen, Soothe
  Bell, daily haircuts, Friend Ball in the shop.
- **Shiny Pokémon** (Phase 1.8): 10% for wild Pokémon, 14% for starters,
  gifts, legendaries and Day-Care Eggs, Red Gyarados always shiny. A roaming
  beast keeps its shininess until caught. See
  [docs/SHINY_SYSTEM.md](docs/SHINY_SYSTEM.md).

### Fixed

About fifty bugs inherited from the original game (phases 1.5.1 to 1.5.7):
save and engine stability, capture and Poké Balls, battle mechanics and
held items, Day-Care experience, trainer AI, battle animations, music and
sound effects. See [docs/UPSTREAM_BUG_AUDIT.md](docs/UPSTREAM_BUG_AUDIT.md).

### Known limitations

- Link battles against an unmodified Gold, Silver or Crystal can desync,
  because some battle calculations were fixed.
- Zapdos, Articuno, Mewtwo and Mew use generic overworld sprites.
- A save interrupted while the PC boxes are being written can still be
  damaged (P0-001, blocked pending a save format decision).
