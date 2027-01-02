# Changelog

Versions follow the roadmap phases in
[docs/single_player_changes.md](docs/single_player_changes.md). Every
version keeps battery saves (`.sav`) from the earlier ones working.

## Unreleased

**Save compatibility: fully backward compatible — validated** (battery saves from
1.12.0).

### New

- **"COMPLETE DEX" on the title screen**, below "CRYSTAL VERSION", to tell this
  game apart from the original and from other hacks.
- **Your rival remembers.** When he beats you, he comes back to the screen to
  gloat before you black out. On your next try he greets you accordingly, and he
  has something to say if you beat him after losing.
- **His Crobat has a moment of its own** at the Indigo Plateau. His weekly battle
  there now alternates between two teams, one of them with Umbreon.
- **Your rival has a life of his own.** Three new encounters in Johto and three in
  Kanto, two of them battles. All are optional: he is there, and you choose to talk
  to him. The ones in Kanto also appear in older saves, after Mt. Moon.
- **The Pokémon he left behind.** Your rival abandons a Teddiursa in Ilex Forest, and
  you can take it. He notices when you bring it, when it evolves and when it
  beats him. In older saves, he offers it in Pewter City after Mt. Moon.
- **Kanto remembers Red.** Gym Leaders, Mr. Fuji, Prof. Oak and others tell what a
  silent boy did three years ago. After his badge, Blue can be met on Route 22 and
  in Red's room, and the people who care about Red react when you beat him.
- **A new trainer in Kanto.** A girl who will not tell her name is looking for
  something, first at Silph Co. and then on a roof in Celadon City, where she
  wants to battle you. Her walking sprite is new, and her picture is based on the
  game's own.
- **Something is wrong in Kanto.** Power, people and crates disappear. Follow three
  clues, in any order, in the Power Plant, Lavender Town and Silph Co. It starts on
  the roof of Celadon Mansion, after the battle there and the Machine Part.
- **Team Rocket's secret laboratory and headquarters**, five new maps with new
  battles, on Cinnabar Island and in Celadon City.
- **Giovanni is back, in person.** Green knows where to look for him once his
  headquarters are empty. Your rival has something to settle there too, and what he
  decides can be seen later in New Bark Town and Lavender Town.
- **New Island**, a new place in the open sea with five maps, six battles and its own
  name on the Pokégear's map. After Giovanni, an old man in Vermilion City's port has
  a letter for you.
- **The one behind the great door.** Six copies of Pokémon, each with marks of its own,
  and an armored Mewtwo with its own base stats. Without the armor, it can be caught.
  It is not the Mewtwo of Cerulean Cave, which is still there.
- **The copies go free.** After that they can be met in the wild, now and then, in twelve
  places of Johto and Kanto. A copy keeps its marks in battle, in its stats screen and
  in the PC, and it can be shiny. Dr. Hale, in Lavender Town, hears where they are.
- **Your rival's last battle.** With all 16 badges he waits in the Pokémon Center of
  the Indigo Plateau, and this time he asks. It is the strongest team of the game (ace
  97), in two versions that take turns, once a day. What he says depends on what you
  have lived together. He no longer stops you there on Mondays and Wednesdays, and
  after the battle he goes back to Dragon's Den on Tuesdays and Thursdays.
- **The Trine Isles**, a new storyline for the middle of the game. With Jasmine's badge, a
  sailor in Olivine City, James, wants to see if you are ready for the storm: beat him and
  his Donphan, and he takes you to four isles in the open sea. It also works in older saves.
- **Three isles to explore, one for each legendary bird.** Ember Isle turns from grass into
  lava rock, Rime Isle into ice with a lake to surf on, and Spark Isle into a plain struck
  by lightning. Each has its own Pokémon, and its puzzle is on the open ground: slopes that
  only go down, slippery ice, and levers that open shutters.
- **Meridian**, a new organization that drains the power of the three birds. On each isle
  two agents have a team of one type that is strong against its bird, and no type comes twice.
  Calm the birds, get into the station, and turn off the Tide Engine.
  The agents and their director have pictures and walking sprites of their own, based on
  the game's.
- **A song of four notes** in the Tide Shrine calls the guardian of the sea. The birds and
  the Lugia of this story cannot be caught; the ones of the original quests are still there.

### Internal

- Groundwork for the story of ROM 2.0 (Phase 2.1): room for hundreds of new maps,
  and a way to recognize one Pokémon given by the rival.

## 1.12.0

People know what you have done, and a crash after updating the ROM is gone.

**Save compatibility: fully backward compatible — validated** (battery saves from
1.8.0, 1.9.0, 1.10.0 and 1.11.0), now also in the map where the save was made.

### Fixed

- **A reset or freeze after updating the ROM:** when a save made with an earlier
  version was loaded, talking to someone, or being seen by a trainer, before leaving
  the map could crash the game. It affected every version up to 1.11.0. **If you
  play 1.11.0 with an older save, leave the map before talking to anyone, or use
  this version.** The save itself is not damaged. See
  [docs/UPSTREAM_BUG_AUDIT.md](docs/UPSTREAM_BUG_AUDIT.md) (P0-005).

### New

- **People know what you have done** (Phase 1.12.1):
  - **Kanto Gym Leaders** meet the new Champion, each in their own way. Lt. Surge
    salutes, Brock talks about Lance's dragons, Sabrina saw that battle in a
    vision, Janine answers for her father, and Blue remembers being Champion.
    Misty counts your badges once you have 12, and Blaine opens with a quiz about
    them. Erika is as calm as ever.
  - **The Elite Four and Lance** no longer introduce themselves again: they have
    other words for a returning Champion, and others for someone with all 16
    badges, when they hold nothing back.
  - **In Johto**, Falkner, Whitney, Chuck, Jasmine and Clair react to your title.
  - Some trainers and gym guides of Kanto recognize the Champion too.
- **So does everyone else** (Phase 1.12.2): your mother welcomes the Champion home,
  Prof. Elm remembers your first Pokémon, and sixteen people in towns of Johto and
  Kanto react to what you did for them: the Radio Tower, Amphy's medicine, the
  Lake of Rage, a Gym Leader they know, or your title. Four trainers from the
  start of the journey have a new view of their defeat.

### QA

- `t_save_scripts` loads saves of the previous release in ten maps and talks to
  someone without leaving the map.
- `t_dialogue_kanto`, `t_dialogue_league`, `t_dialogue_others` and
  `t_dialogue_people` read the words from the screen, with several numbers of
  badges and every answer to the quiz.

## 1.11.0

The difficulty overhaul. Every trainer of Johto and Kanto was rebuilt so that
Gym Leaders are real battles for a player who explores, uses TMs and changes
Pokémon along the way, without grinding.

**Save compatibility: fully backward compatible — validated** (battery saves
from 1.8.0, 1.9.0 and 1.10.0 load, save and reload intact). Trainers already
beaten stay beaten. One setting changes: see Party EXP below.

### New

- **Three trainers in Olivine Gym:** Sailor Ferris, Lass Marta and Super Nerd
  Roswell stand on the way to Jasmine. Saves that already have the badge can
  fight them too.
- **Pokégear rematches for 16 badges:** the 24 trainers who ask for rematches have
  one more team, at levels 82–84, once all 16 badges are won.

### Changed

- **Gym Leaders and the Elite Four** have fuller teams, with moves from TMs and
  HMs, held items and answers to the types that used to sweep them:

| Leader | Team | Levels |
|---|---|---|
| Falkner | Hoothoot, Spearow, Pidgeotto | 11–13 |
| Bugsy | Butterfree, Beedrill, Shuckle, Scyther | 16–20 |
| Whitney | Clefairy, Dunsparce, Girafarig, Tauros, Snorlax, Miltank | 25–30 |
| Morty | Haunter, Misdreavus, Marowak, Hypno, Umbreon, Gengar | 30–34 |
| Chuck | Hitmonlee, Hitmonchan, Sudowoodo, Heracross, Machamp, Poliwrath | 47–50 |
| Jasmine | Magneton, Forretress, Skarmory, Ampharos, Scizor, Steelix | 41–45 |
| Pryce | Dewgong, Cloyster, Jynx, Slowking, Lapras, Piloswine | 51–54 |
| Clair | Dragonair, Gyarados, Rhydon, Ampharos, Dragonite, Kingdra | 54–60 |
| Will | Jynx, Exeggutor, Slowbro, Hypno, Xatu | 63–65 |
| Koga | Tentacruel, Venomoth, Weezing, Muk, Crobat | 66–68 |
| Bruno | Hitmonlee, Hitmonchan, Heracross, Steelix, Machamp | 66–68 |
| Karen | Umbreon, Vileplume, Murkrow, Gengar, Houndoom | 65–68 |
| Lance | Gyarados, Dragonite, Dragonite, Aerodactyl, Charizard, Dragonite | 64–69 |

- **Kanto** starts where Johto now ends. Its routes have trainers at levels 65–84:

| Leader | Team | Levels |
|---|---|---|
| Lt. Surge | Electrode, Lanturn, Ampharos, Jolteon, Electabuzz, Raichu | 67–72 |
| Misty | Golduck, Quagsire, Vaporeon, Lapras, Kingdra, Starmie | 66–71 |
| Erika | Jumpluff, Parasect, Victreebel, Exeggutor, Venusaur, Vileplume | 70–75 |
| Sabrina | Hypno, Girafarig, Mr. Mime, Slowbro, Espeon, Alakazam | 68–73 |
| Janine | Tentacruel, Venomoth, Nidoking, Weezing, Muk, Crobat | 77–82 |
| Brock | Golem, Omastar, Aerodactyl, Kabutops, Tyranitar, Rhydon | 82–87 |
| Blaine | Ninetales, Houndoom, Charizard, Rapidash, Magmar, Arcanine | 82–87 |
| Blue | Pidgeot, Alakazam, Rhydon, Gyarados, Exeggutor, Arcanine | 84–89 |

- **Silver** has stronger teams in every battle after the first one, and his
  Pokémon in Kanto have the same quality as in Johto.
- **The endgame:** the Elite Four rematch is at levels 82–91 and Red at 91–95, with
  better moves and items. The Trainer House opponent went from level 50 to 84.
- **Regular trainers**, Team Rocket and the S.S. Aqua included, have more varied
  teams near the player's level. Pokémon that had passed the level of their
  evolution are now evolved. Teams before and after are in
  [docs/JOHTO_TRAINERS.md](docs/JOHTO_TRAINERS.md),
  [docs/KANTO_TRAINERS.md](docs/KANTO_TRAINERS.md) and
  [docs/KANTO_GYMS.md](docs/KANTO_GYMS.md).
- **Pokégear rematches** are each stronger than the one before and fit the moment
  of the story that unlocks them.
- **Party EXP starts at ×0.5** instead of ×0.25, also in existing saves that kept
  the default. **A save where ×0.25 was chosen in the Option menu also moves to
  ×0.5**, because the game stored both the same way; choose ×0.25 again to keep it.
  OFF, ×0.5, ×0.6 and ×1 stay as chosen.
- **Trainer AI:** eleven simple classes, such as Youngsters and Hikers, now use type
  advantage; Twins no longer use moves without effect; and no trainer insists on
  Fury Cutter or Rollout against a Pokémon that resists them.

### Good to know

- The balance assumes Party EXP at ×0.5 and a player who explores. At ×0.25 or OFF,
  and for someone who avoids every optional battle, Gym Leaders need training.
- Keeping the same six Pokémon through all of Kanto makes its end easy.
- Mahogany's gym can be reached before Chuck's and Jasmine's, but it is meant for
  after them.

### Internal

- Trainer parties are in two banks of their own, with about 14 KB free.

### QA

- `t_johto_trainers`, `t_olivine_gym`, `t_rematches`, `t_ai_strategy` and
  `t_trainer_data` are new, and check the rules of every party, every leader in
  the gym, every rematch, and every party as the game reads it.
- Slow suites: a progression model of the campaign with battle benchmarks
  (`t_johto_*`), and `t_all_trainers`, which fights all 504 trainers of the maps.
- `t_cap2` and `t_roam` no longer fail by bad luck.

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
