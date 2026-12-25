# Changelog

Versions follow the roadmap phases in
[docs/single_player_changes.md](docs/single_player_changes.md). Every
version keeps battery saves (`.sav`) from the earlier ones working.

## Unreleased

**Save compatibility: fully backward compatible — validated** (battery
saves from 1.10.0 load, save and reload intact).

### Added

- **Pokégear rematches for 16 badges** (Phase 1.11.12): the 24 trainers who ask
  for rematches have one more team, at levels 82–84, once all 16 badges are won.
- **Three trainers in Olivine Gym** (Phase 1.11.11): Sailor Ferris, Lass Marta
  and Super Nerd Roswell, at levels 44–45, on the way to Jasmine. Her gym had
  none. Saves that already have the badge can fight them too.

### Changed

- **Full parties in Kanto and evolved Pokémon** (Phase 1.11.13.1): Kanto's
  trainers have as many Pokémon as in 1.10.0 again, at levels 65–84, and no longer
  repeat a species where their class offers another. In both regions, Pokémon
  that had passed the level of their evolution are now evolved. Levels follow,
  since the player gains more: Johto from Chuck on, the first Elite Four (62–69),
  the Kanto leaders (71–89), Silver, the Elite Four rematch (82–91), Red (91–95)
  and the Pokégear teams. The levels given for each phase below are those of that
  phase.
- **Party EXP starts at ×0.5** (Phase 1.11.13) instead of ×0.25, also in
  existing saves that kept the default. **A save where ×0.25 was chosen in the
  Option menu also moves to ×0.5**, because the game stored both the same way;
  choose ×0.25 again to keep it. OFF, ×0.5, ×0.6 and ×1 stay as chosen.
- **Kanto and the endgame** (Phase 1.11.13): the trainers of Kanto's routes
  (levels 62–74), the gyms (leaders 67–79), the S.S. Aqua (61–64), Silver at Mt.
  Moon (69) and Indigo Plateau (78), the Elite Four rematch (74–83) and Red
  (84–88) follow the player's new level. Route and gym trainers have one or two
  Pokémon instead of three to six, so the experience no longer takes the player
  far above them. Leaders and Red have better moves, and Silver's Pokémon in
  Kanto have the same quality as in Johto. The rematch teams for 16 badges went
  up to level 76.
- **Pokégear rematches** (Phase 1.11.12): 76 teams rebuilt. Each rematch is now
  stronger than the one before and close to the level of a player at that point
  of the story, with TM moves and up to four Pokémon.
- **First Elite Four and the way to it** (Phase 1.11.10): **Will**, **Koga**,
  **Bruno** and **Karen** have new teams of five (levels 59–64) and **Lance** six
  (60–65), with TM moves and held items. **Silver's** battle in Victory Road has
  levels 61–63. The trainers of Routes 26 and 27, the Wise Trio, and Hugh and
  Kiyo in Mt. Mortar have new teams too. The rematch teams of the Elite Four,
  for players with 16 badges, did not change.
- **Trainers from the Radio Tower to Blackthorn City** (Phase 1.11.9): 65
  parties with new teams and TM moves: Team Rocket in Goldenrod City, Routes 44
  to 46, Blackthorn Gym, the Dragon's Den, and the parts of Route 34, Union Cave
  and the Ruins of Alph reached with Surf. **Clair** has six Pokémon: Dragonair,
  Gyarados, Rhydon, Ampharos, Dragonite and Kingdra (level 57). **Silver's**
  battle in the Goldenrod Underground has levels 53–56, with Magneton and his
  starter fully evolved.
- **Trainers of Mahogany Town, the Lake of Rage and the Rocket Base** (Phase
  1.11.8): 33 trainers with new teams, from Route 42 to Mahogany Gym, with TM
  and HM moves. **Pryce** has six Pokémon: Dewgong, Cloyster, Jynx, Slowking,
  Lapras and Piloswine (level 52). The two Rocket Executives have four each.
- **Better moves for leaders and notable trainers** (Phase 1.11.7.1): the six
  finished Gym Leaders, Silver, the Kimono Girls, Eusine and several gym
  trainers use TM and HM moves, such as Whitney's Girafarig with Psychic and
  Thunderbolt, Gengar with Thunderbolt and Poliwrath with Ice Beam. The leaders
  are now balanced for a player who uses TMs. Chuck's team is 2 levels higher
  and Steelix is level 44.
- **Trainer AI** (Phase 1.11.7.1): trainers no longer insist on Fury Cutter and
  Rollout against Pokémon that resist them.
- **Trainers of Olivine City, Cianwood City and the way between them** (Phase
  1.11.7): 38 trainers with new teams, Eusine included. **Chuck** has six
  Pokémon: Hitmonlee, Hitmonchan, Sudowoodo, Heracross, Machamp and Poliwrath
  (level 48). **Jasmine** has six: Magneton, Forretress, Skarmory, Ampharos,
  Scizor and Steelix (level 44).
- **Trainers in Ecruteak City** (Phase 1.11.6): 12 trainers, the Kimono Girls
  included, with new teams. **Morty** has six Pokémon: Haunter, Misdreavus,
  Marowak, Hypno, Umbreon and Gengar (level 34). **Silver's** battle in the
  Burned Tower has five Pokémon, with Sneasel.
- **Trainers from Ilex Forest to Goldenrod City** (Phase 1.11.5): 28 trainers
  with new teams. **Whitney** has six Pokémon: Clefairy, Dunsparce, Girafarig,
  Tauros, Snorlax and Miltank (level 30).
- **Trainers from Route 32 to Azalea Town** (Phase 1.11.4): 23 trainers,
  Team Rocket in Slowpoke Well included, with new teams. **Bugsy** has four
  Pokémon: Butterfree, Beedrill, Shuckle and Scyther (level 20). **Silver's**
  battle in Azalea Town has four Pokémon, with Magnemite.
- **Trainers from New Bark Town to Violet City** (Phase 1.11.3): 13 trainers
  with more varied and stronger teams, such as Ledyba, Spinarak, Natu and
  Hoothoot, instead of rows of level 3 Bellsprout. **Falkner** has three
  Pokémon: Hoothoot, Spearow and Pidgeotto (level 13), with Mud-Slap against
  Rock and Electric types. Trainers already beaten in a save stay beaten. See
  [docs/JOHTO_TRAINERS.md](docs/JOHTO_TRAINERS.md).
- **Trainer AI** (Phase 1.11.2): Youngsters, Lasses, Bug Catchers, Campers,
  Picnickers, Hikers, Sailors, Burglars, Firebreathers and Teachers now use
  type advantage, and Twins, who had no AI, no longer use moves without
  effect. Kanto's trainers of these classes are slightly harder.

### Internal

- **Room for trainer parties** (Phase 1.11.2): the parties are in two banks of
  their own, with 17.6 KB free instead of 300 bytes. Every party loads as
  before. See [docs/JOHTO_DIFFICULTY.md](docs/JOHTO_DIFFICULTY.md#capacity-and-saves).

### QA

- **Johto progression baseline** (Phase 1.11.1): a progression model of the
  Johto campaign (`tools/balance/johto.py`) and battle benchmarks against every
  leader, the first League and every Johto trainer (`t_johto_*`). See
  [docs/BALANCE.md](docs/BALANCE.md#phase-1111-johto-progression-baseline).
- `t_rematches` checks every rematch script and team, and fights the last two
  teams of the 24 trainers in the game (Phase 1.11.12).
- `t_olivine_gym` walks through Olivine Gym and loads 1.10.0 saves made inside it
  (Phase 1.11.11).
- `t_johto_trainers` checks the changed Johto trainers: rules, levels, and the
  leaders met in their gyms (Phase 1.11.3).
- `t_trainer_data` loads all 546 parties, names and phone callers;
  `t_ai_strategy` tests the AI of 50 trainer classes and the strategies planned
  for the Gym Leaders (Phase 1.11.2).

## 1.10.0

**Save compatibility: fully backward compatible — validated** (battery
saves from 1.9.0 load, save and reload intact).

### New

- **Type tags in battle** (Phase 1.10.1): the enemy's current types are shown
  in color left of its level, and follow Transform, Conversion and
  Conversion2. TYPE TAGS in the Option menu picks FOE (default), BOTH or OFF.
  See
  [docs/single_player_changes.md](docs/single_player_changes.md#phase-1101--type-tags-in-battle).
- **Types in the Pokédex** (Phase 1.10.2): the entry page of every caught
  Pokémon shows its types, with the same tags. See
  [docs/single_player_changes.md](docs/single_player_changes.md#phase-1102--types-in-the-pokédex).

### Changed

- The level of a genderless Pokémon is one column further right in battle,
  where every other Pokémon has it, to make room for its type tag.
- FRAME takes one line in the Option menu, to make room for TYPE TAGS.
- The type and PP box of the move menu is one column narrower, and says
  "DISABLED" instead of "Disabled!".

### QA

- `t_type_tags1`–`4` check the tags pixel by pixel, and the video memory
  behind them in every frame, in wild and trainer battles, and the option.
- `t_dex_types1`–`5` check the types of all 251 Pokémon in the Pokédex, the
  AREA and PRNT screens, the page shown after a capture, and that overworld
  sprites survive closing the Pokédex.

## 1.9.0

**Save compatibility: fully backward compatible — validated** (battery
saves from 1.8.0 and every phase since load, save and reload intact).

### New

- **More wild Pokémon in Johto before the Elite Four** (Phase 1.7.1):
  Pikachu, Clefairy, Houndour, Murkrow, Slugma, Magmar, Misdreavus, Grimer,
  Electabuzz, Chansey and Larvitar. See
  [docs/single_player_changes.md](docs/single_player_changes.md#phase-171--more-wild-pokémon-in-johto).
- **Baby Pokémon in the wild** (Phase 1.7.2): Pichu, Cleffa, Igglybuff,
  Togepi, Tyrogue, Smoochum, Elekid and Magby in Johto before the Elite
  Four. See
  [docs/single_player_changes.md](docs/single_player_changes.md#phase-172--baby-pokémon-in-the-wild).

- **Kanto trainers after the Elite Four** (Phase 1.8.1): the 72 trainers
  on Kanto's routes are now levels 45–63, with evolved Pokémon, legal
  movesets, held items and slightly larger parties. See
  [docs/KANTO_TRAINERS.md](docs/KANTO_TRAINERS.md).
- **Kanto gyms** (Phase 1.8.2): the eight Kanto Gym Leaders have six
  Pokémon of their type, aces at levels 57–70 (57–61 for the gyms open on
  arrival, after Phase 1.8.4; Blue 70), and the gym trainers sit 3–7
  levels below their leader with held items. Red is unchanged. See
  [docs/KANTO_GYMS.md](docs/KANTO_GYMS.md).

- **Elite Four rematch** (Phase 1.8.3): with all 16 badges, the Elite Four
  and Lance use six-Pokémon teams at levels 68–77; repeatable, and existing
  saves with 16 badges qualify automatically.

- **Difficulty curve** (Phase 1.8.4): the gyms open on arrival in Kanto
  (Lt. Surge, Misty, Erika, Sabrina) now have aces at 57–61 instead of
  65–67, after real-battle tests showed a spike there. See
  [docs/BALANCE.md](docs/BALANCE.md).

- **Party-wide experience** (Phase 1.9.1): Pokémon that did not fight get
  60% of the experience they would get alone; participants keep their full
  experience. See [docs/PARTY_EXP_SHARE.md](docs/PARTY_EXP_SHARE.md).
- **Party EXP option and Exp. Share** (Phase 1.9.2): choose OFF, ×0.25,
  ×0.5, ×0.6 or ×1 in the Option menu; the Exp. Share now gives its holder
  full experience without halving the participants.
- **Party EXP default 25%** (Phase 1.9.3): at 60% teams outgrew the Kanto
  curve and the Elite Four rematch, so the default is now ×0.25. Saves that
  kept the default switch to ×0.25; a value chosen in the menu is kept. See
  [docs/BALANCE.md](docs/BALANCE.md#phase-193-progression-with-the-party-share).

### QA

- `t_kanto_gyms` checks the gym parties, the ROM data and two real battles
  in Pewter Gym (Camper Jerry and Brock).
- `t_party_exp` checks the experience of every party slot in real battles
  against independently computed values.
- `t_balance` (slow, `--slow`) plays real battles with legitimate teams;
  the trainer generators are deterministic.
- `t_elite_four` plays three full League challenges (15 badges, 16 badges,
  16 again) and checks the teams and the Hall of Fame.
- `t_kanto_trainers` checks the rebalanced parties, the ROM data and three
  real battles; the runner no longer reports a suite as skipped when one of
  its checks failed.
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
