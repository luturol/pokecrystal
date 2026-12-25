# Johto difficulty overhaul — plan (series 1.11)

**Status: all phases done, released as 1.11.0. Every Johto trainer up to
the first Elite Four has been reviewed.** It is the backlog
of phases 1.11.1 to 1.11.14 of the
[roadmap](single_player_changes.md#111--johto-difficulty-overhaul).
The roadmap and its order by region are approved. The series comes
before the narrative phases that add battles
([NARRATIVE_EXPANSION.md](NARRATIVE_EXPANSION.md)).

The [decisions](#decisions) are approved. The [targets](#initial-targets) are a
starting point that Phase 1.11.1 refines.


## Why

In casual play without grinding (sessions of 15–40 minutes, Party EXP at
50%), the project owner reached Falkner with a Quilava around level 16 and a
Pidgey at 13–14, and beat him easily with Pidgey alone. Pidgey had gone from
level 8 to 13 in Sprout Tower.


## Approved direction

- Moderately challenging to challenging, not a Kaizo-style hack.
- Favorite Pokémon stay usable, and grinding is never required.
- Ordinary trainers can beat an unprepared player but stay below the gyms.
  They usually have 2–4 Pokémon, and strong late-game trainers may have 5 or 6.
  Some short battles stay, for pacing.
- One Pokémon with basic attacks should not clear whole gyms.
- Difficulty comes from teams and strategy, not from excessive levels,
  artificial stats or unfair rules.
- The party-wide experience share stays.
- Teams use Pokémon from Kanto and Johto, fitting evolutionary stages,
  meaningful moves, coverage, status, held items and an identity for each
  trainer class. No repeated species without a thematic reason.
- The AI may be improved where a test shows the need, always with the Kanto
  regression.
- Species, levels, moves and items are chosen only after Phase 1.11.1.

### Gym leaders

| Leader | Pokémon now | Wanted | Possible identity |
|---|---:|---:|---|
| Falkner | 2 | 3 | Speed, accuracy reduction, coverage |
| Bugsy | 3 | 4 | Status, offensive pressure, coverage of common weaknesses |
| Whitney | 2 | 6 | Durability, recovery, Attract, paralysis, strong physical attackers |
| Morty | 4 | 6 | Sleep, confusion, immunities, special attacks |
| Chuck | 2 | 6 | Physical pressure, coverage of Psychic and Flying |
| Jasmine | 3 | 6 | Resistances, coverage of Fire and Ground |
| Pryce | 3 | 6 | Speed control, Ice attacks, Water coverage |
| Clair | 4 | 6 | Strong attacks, elemental coverage, paralysis |

Each leader keeps their type and recognizable ace. Species of another type are
allowed where they fit and Generation II has few choices. Whitney stays a
memorable milestone with Miltank as her ace.


## Audit findings

This was the first estimate, before Phase 1.11.1. Its levels and battles are
**replaced by the measured
[baseline](BALANCE.md#phase-1111-johto-progression-baseline)**; the notes on
trainers, AI and capacity still hold.

### Experience

- The share does not explain the Falkner battle. Pidgey needs 947 points from
  level 8 to 13 and Sprout Tower gives about 1,290 to a Pokémon that fights
  every battle, even with the share OFF.
- Wild battles matter early: Quilava needs about 2,400 points from level 5 to
  16, and all the trainers before Falkner give 1,918 in total.

Expected level before each leader, for medium slow growth and a team that
grows to six. Wild battles are left out, so early values are low. The
*explorer* beats every trainer available by then; *necessary* counts only the
battles needed (an approximation).

| Leader | Ace now | Necessary, 50% | Explorer, OFF | Explorer, 25% | Explorer, 50% | Explorer, 60% | Explorer, 100% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Falkner | 9 | 11 | 12 | 13 | 13 | 14 | 15 |
| Bugsy | 16 | 14 | 16 | 18 | 19 | 20 | 22 |
| Whitney | 20 | 16 | 21 | 24 | 26 | 27 | 30 |
| Morty | 25 | 19 | 23 | 27 | 29 | 30 | 34 |
| Chuck | 30 | 20 | 27 | 32 | 37 | 38 | 43 |
| Jasmine | 35 | 21 | 27 | 33 | 37 | 38 | 43 |
| Pryce | 31 | 26 | 29 | 36 | 41 | 43 | 48 |
| Clair | 40 | 36 | 35 | 44 | 50 | 52 | 59 |
| Elite Four (Will) | 42 | 38 | 37 | 47 | 54 | 56 | 63 |

- At 50%, the necessary battles and full exploration differ by up to 17
  levels. Higher trainer levels alone would force grinding.
- 50% more trainer experience, as larger parties may give, adds about 2
  levels early and 7 at the Elite Four.

### Trainers

Of the 229 regular trainers met for the first time:

- 154 have one or two Pokémon, and 79 have one;
- 180 use automatic level-up moves, and 5 have held items;
- 46 have a team of one repeated species.

Levels stall in the middle: the median ace is 20 before Chuck and 19 before
Pryce, and Pryce's ace (31) is below Jasmine's (35).

### Battles against the current leaders

Three emulator battles per case, one sample team, level-up moves only, no
items and no voluntary switching: a small sample.

| Leader | Team wins | One Pokémon alone, at the explorer's level |
|---|---|---|
| Falkner | — | Pidgey at 13: 3/3; at 9: 0/3 |
| Bugsy | 6/6 at levels 17 and 19 | 4/6 |
| Whitney | 0/3 at 22, 3/3 at 26 | 4/6 |
| Morty | 1/3 at 25, 2/3 at 29 | 2/6 |
| Chuck | 6/6 at 31 and 37 | Pidgeot 3/3, 3 turns each |
| Jasmine | 6/6 at 31 and 37, over 90% HP left | Typhlosion 3/3 |
| Pryce | 6/6 at 36 and 41, over 90% HP left | 6/6 |
| Clair | 6/6 at 44 and 50, 2 fainted | 1/6 |

Falkner, Chuck, Jasmine and Pryce are the weak points. Whitney and Morty are
already dangerous.

### Trainer AI

Measured in Phase 1.11.2 by calling the game's own `AIChooseMove` on prepared
battles (`t_ai_strategy`, `tools/qa/harness/aichoice.py`), and by counting
switches and items in 72 real battles.

**What works.** Gym Leaders, Silver, the League, Cooltrainers, Executives and a
few other classes have the full AI. In the tests they heal at 20% HP (95–98%)
and not at 90%, use Dream Eater only on a sleeping Pokémon, Sleep Talk while
asleep and DynamicPunch after Mind Reader, take a sure knockout, and do not
repeat Attract, Curse, Spikes, screens or weather that already work.

**What changed.** Youngster, Lass, Bug Catcher, Camper, Picnicker, Hiker, Sailor,
Burglar, Firebreather and Teacher ignored type advantage: with a move four times
as strong they used it 20–48% of the time. Twins had no AI at all and even used
moves without effect. They are 57 of Johto's 227 trainers in the model. All of
them now have `AI_TYPES`, and Twins the basic checks too
(`data/trainers/attributes.asm`). No AI code changed in that phase.

In Kanto this reaches 34 trainers. In 136 battles against them the player still
won all; HP left went from 80% to 75% and fainted Pokémon from 0.8 to 1.1.

**Phase 1.11.7.1.** The choices of the six finished leaders were measured against
every Pokémon the model gives the player. Most of their Pokémon already picked
their strongest attack. The problems were:

- **Fury Cutter and Rollout** were encouraged even when resisted: Scyther used
  Fury Cutter against Quilava and Pidgeotto 88% of the time. `AI_Smart_Rollout`
  now discourages them when they are not very effective. This is the only change
  of AI code, and it reaches every trainer with the full AI.
- **Filler moves.** Leer, Growl, Scary Face and similar moves took up to half of
  the turns. From Bugsy on, attacks took the place of most of them.
- **Moves that hit many times** (Double Kick, Fury Attack) are never judged weak,
  so they were used over a stronger attack.

**Rules for designing teams**

| Behavior | Rule |
|---|---|
| Stat moves are used about half the time on the first turn and hardly ever later. Curse is the exception, up to +2 or +4 | One setup move at most; Curse for slow, bulky Pokémon |
| Paralysis is used 80–90% of the time by a slower Pokémon, and hardly ever by a faster one after its first turn | Give it to slow Pokémon, or to the lead |
| Sleep moves: about 70% with Dream Eater or Nightmare, 20–30% without | Pair them |
| Without the full AI, a trainer heals about 30% of the time at any HP below full | No recovery moves for ordinary classes |
| After Mind Reader or Lock-On, any inaccurate move may follow | Only one inaccurate move on that Pokémon |
| Fury Cutter and Rollout are preferred over a stronger neutral attack | Only on the Pokémon built around them (Scyther, Shuckle, Miltank) |
| Moves that hit two to five times are never judged weak | Not next to a stronger attack |
| Thief takes the player's held item for good | Never; `regions.py` reports it |
| Accuracy-lowering moves are repeated even at the minimum | Rare; harmless with other good moves |
| Switching by choice happened 4 times in 72 battles | Do not count on it |
| After a knockout the next Pokémon is chosen by type | Only the lead is certain |
| Bag items belong to the class, for its highest-level Pokémon only | Falkner, Bugsy, Whitney and Morty have none; Chuck has a Full Heal |
| Silver's first Pokémon never has its held item (`RIVAL1`, in `InitEnemyTrainer`) | Give items to the others |

### Capacity and saves

- **Party data** (Phase 1.11.2): the parties moved out of the bank of "Enemy
  Trainers", which had 300 bytes left, into two sections in banks of their
  own. The 10.2 KB of today leave **17.6 KB free**. The regions of 1.11 need
  about 6 KB, which leaves almost 12 KB, or some 230 parties of six with items
  and moves, for 2.x and later ideas. A class can be in either bank, because
  `TrainerGroupBanks` keeps the bank of each; its trainers stay together.
- **Trainer IDs:** the order stays; new parties go at the end of their class.
- **Saves:** no RAM or SRAM symbol moves. One byte of RAM that nothing used,
  not saved, holds the bank being read. Beaten trainers stay beaten,
  so an existing save shows only the changes ahead of it.
- **Rematches:** the Pokégear teams already unlock by story progress. A tier
  for 16 badges needs scripts and parties, not engine work.
- **Jasmine's gym** uses 5 of 15 `object_event`s since Phase 1.11.11, which took
  three of the 26 event flags left at the end of the table.


## Phases

| Order | Phase | Scope | Needs |
|---:|---|---|---|
| 1 | 1.11.1 | Johto progression baseline | — |
| 2 | 1.11.2 | Trainer data capacity and AI audit | 1.11.1 |
| 3 | 1.11.3 | New Bark Town to Violet City: Falkner | 1.11.2 |
| 4 | 1.11.4 | Route 32 to Azalea Town: Bugsy | 1.11.3 |
| 5 | 1.11.5 | Ilex Forest to Goldenrod City: Whitney | 1.11.4 |
| 6 | 1.11.6 | Ecruteak City: Morty | 1.11.5 |
| 7 | 1.11.7 | Olivine City and Cianwood City: Chuck and Jasmine | 1.11.6 |
| 8 | 1.11.8 | Mahogany Town and the Rocket Base: Pryce | 1.11.7 |
| 9 | 1.11.9 | Radio Tower to Blackthorn City: Clair | 1.11.8 |
| 10 | 1.11.10 | Victory Road and the first Elite Four | 1.11.9 |
| 11 | 1.11.11 | Trainers for Jasmine's gym | 1.11.7 |
| 12 | 1.11.12 | Pokégear rematches | 1.11.10 |
| 13 | 1.11.13 | Kanto and endgame revalidation | 1.11.10, 1.11.12 |
| 14 | 1.11.14 | Campaign validation and release | all |

The work is split by region because the experience of each region sets the
player's level in the next one.

### Every phase

- Moves are legal in Generation II.
- The full regression suite passes, with new checks for the phase.
- No WRAM or SRAM symbol moves. A battery save from the previous release
  loads, saves and reloads. Until then the class is **expected to be
  compatible — validation pending**.
- A before/after list of the changed trainers, as in
  [KANTO_TRAINERS.md](KANTO_TRAINERS.md).

### Phase 1.11.1 — Johto progression baseline (done)

- **Scope:** extend `tools/balance/curve.py` and the battle suite to Johto.
  - Three players (necessary battles, casual explorer, completionist), several
    starters, team compositions and party sizes, and every Party EXP setting.
  - Realistic wild experience: encounters met while exploring, their levels,
    and Pokémon caught along the way.
  - Mid-Johto is not linear: after Ecruteak, Olivine, Cianwood and Mahogany can
    be visited in more than one order. The model covers the realistic orders.
  - Evolution timing and battle length.
- **Not in this phase:** no change to trainer parties, moves, AI or balance.
- **Deliverables:** the tools, reproducible emulator benchmarks, a baseline in
  [BALANCE.md](BALANCE.md), and measurable targets for each region.
- **Acceptance:** the reported Falkner case is reproduced; two runs give the
  same results; the ROM is identical to 1.10.0.

### Phase 1.11.2 — Trainer data capacity and AI audit (done)

Results: [capacity](#capacity-and-saves) and [trainer AI](#trainer-ai).

- **Scope:** room for the new parties, with headroom for the battles of the 2.x
  series (Silver, Green, Giovanni, Team Rocket) and possible expansions, by the
  simplest change that gives it; one AI test for each strategy planned for the
  leaders; only the AI changes that a test proves necessary.
- **Acceptance:** every existing party loads as before; the free space left after
  1.11 and the estimate for 2.x are written down; if a class changes, the Kanto
  battles are measured again.

### Phases 1.11.3 to 1.11.10 — The regions

Done: **1.11.3** (New Bark Town to Violet City), **1.11.4** (Route 32 to
Azalea Town), **1.11.5** (Ilex Forest to Goldenrod City), **1.11.6** (Ecruteak
City) and **1.11.7** (Olivine City and Cianwood City), all reviewed in
**1.11.7.1** (TM and HM moves for leaders and notable trainers), **1.11.8**
(Mahogany Town and the Rocket Base), **1.11.9** (Radio Tower to Blackthorn City) and
**1.11.10** (Routes 26 and 27, Victory Road and the first Elite Four). Teams in
[JOHTO_TRAINERS.md](JOHTO_TRAINERS.md), results in
[BALANCE.md](BALANCE.md#series-111-results-by-region).

The trainers changed by each phase are listed in `tools/balance/regions.py`,
which writes JOHTO_TRAINERS.md and is read by the tests.

- **Scope:** route, optional and dungeon trainers, gym trainers and leader,
  Team Rocket, and Silver's existing battle in that region with its three
  starter variants. Trainers reached later, such as those behind Surf, are
  balanced for when they are reached. Hugh and Kiyo, deep in Mt. Mortar, are
  left to 1.11.10 for that reason.
- **Silver:** Azalea Town (1.11.4), Burned Tower (1.11.6), Goldenrod
  Underground (1.11.9), Victory Road (1.11.10); Cherrygrove City is reviewed
  in 1.11.3. His Pokémon stay recognizable. No new scene or dialogue.
- **1.11.10** also covers Routes 26 and 27, the Elite Four and Lance, and the
  step into Kanto. The rematch teams of Phase 1.8.3 do not change here.
- **Acceptance:** the battles meet the targets of 1.11.1, no profile has to
  grind, and the model is computed again with the new parties.

### Phase 1.11.11 — Trainers for Jasmine's gym (done)

- **Scope:** a separate content change: three trainers with dialogue, flags and
  existing sprites.
- **Acceptance:** the gym works before and after the badge, and in saves that
  already have it.
- **Result:** Sailor Ferris (Onix), Lass Marta (Scyther) and Super Nerd Roswell
  (Magnemite and Electrode) stand along the way to Jasmine. Their words hint at
  the Metal Coat evolutions and at what beats steel. As in the other gyms,
  beating Jasmine marks those not fought yet as beaten; saves that already have
  the badge can still fight them. The gym's scripts moved to another bank,
  because theirs was full. Tested by `t_olivine_gym`.

### Phase 1.11.12 — Pokégear rematches (done)

- **Scope:** better teams for each existing tier (in the
  finished regions, many first rematches are now weaker than the first battle), compared with four
  badges, eight badges and the first League, and a new tier for 16 badges.
- **Acceptance:** every tier can be reached, also in saves already at the last
  one; first encounters do not get harder.
- **Result:** 24 trainers, 76 rebuilt teams and 24 new ones. The story still
  decides which team comes next, and the first rematch still repeats the first
  battle. A save already at the last team fights it once more and then gets the
  one for 16 badges; the counter uses a value no earlier release wrote, and an
  earlier release reads it as the last team. Gifts of the last team come after
  either one.

  | Unlocked by | Strongest Pokémon | Party |
  |---|---:|---:|
  | Goldenrod City | 29 | 1–2 |
  | Ecruteak City | 34 | 2 |
  | Olivine City | 37 | 2 |
  | Cianwood City | 44 | 2 |
  | Mahogany Town, Lake of Rage | 47–48 | 2–3 |
  | Rocket Base | 52 | 2–3 |
  | Radio Tower, Blackthorn City | 57–58 | 2–3 |
  | Elite Four | 66 | 2–4 |
  | Power restored to Kanto | 70 | 3–4 |
  | 16 badges | 84 | 4–5 |

### Phase 1.11.13 — Kanto and endgame revalidation (done)

- **Scope:** Silver at Mt. Moon and Indigo Plateau, with the `RIVAL2` DVs
  deferred in 1.5.5; the Party EXP default from 25% to 50% (J10); a check of the
  Kanto trainers and gyms, the Elite Four
  rematch and Red.
- **Acceptance:** the finished Kanto phases change only where a test shows a
  problem.
- **Result:** the model showed one everywhere: a player who arrives at level 65
  and beats every trainer left Kanto at 87, over opponents of 45–70. Levels went
  up and parties were shortened together, for routes, gyms, the S.S. Aqua,
  Silver, the Elite Four rematch and Red. `RIVAL2` has the DVs of `RIVAL1`, and
  Party EXP starts at 50%. Results in
  [BALANCE.md](BALANCE.md#phase-11113-kanto-and-the-endgame).

### Phase 1.11.13.1 — Full parties and evolved Pokémon (done)

- **Scope:** asked for by the project owner after 1.11.13. Kanto's trainers have
  the party sizes of 1.10.0 again (3.3 Pokémon on average), at the new levels;
  trainers and leaders have no Pokémon in an earlier form than its level calls
  for (J12, J13).
- **Result:** in [BALANCE.md](BALANCE.md#phase-111131-full-parties-and-evolved-pokémon).
  `regions.py` reports a Pokémon that should have evolved, with a list of the
  exceptions and their reasons.

### Phase 1.11.14 — Campaign validation and release (done)

- **Scope:** a code review and QA of everything changed since 1.10.0; checkpoints of the whole campaign for each profile, a playtest by
  the project owner, documentation and the release.
- **Acceptance:** no spike, no required grinding and no progression lock.
- **Result:** met for the explorer at 50%, the reference (J1); players who skip
  battles or lower Party EXP need training. See
  [BALANCE.md](BALANCE.md#phase-11114-the-whole-campaign). The owner's playtest is
  still open.


## Initial targets

For a sensible team of the casual explorer at 50%, to be refined in 1.11.1.
They guide the design and are not rigid requirements. The measurable targets
of each region are in the
[baseline](BALANCE.md#targets-for-the-regional-phases).

- About 60–80% of first attempts against a leader are won.
- A single Pokémon rarely beats a whole gym.
- Ordinary trainers cost real HP and beat an unprepared player.

The number of fainted Pokémon is measured to understand a battle. It is not a
target.


## Decisions

Approved by the project owner on 2026-12-24; J10 came during Phase 1.11.6 and J11
after Phase 1.11.7.

| ID | Subject | Decision |
|---|---|---|
| J1 | Reference | The casual explorer with Party EXP at 50%. Every setting and player profile is validated too |
| J2 | Targets | 60–80% first-attempt wins against leaders, as an initial target |
| J3 | Source of difficulty | Strategy, teams, moves, coverage, held items and AI before levels. No required grinding |
| J4 | Trainer AI | Targeted improvements backed by evidence, with mandatory Kanto regression |
| J5 | Party sizes | Leaders as in the table above. Ordinary trainers 2–4, strong late-game trainers up to 5–6, some short battles |
| J6 | Jasmine's gym | Three new trainers |
| J7 | Release | 1.10 is released first, as the baseline |
| J8 | Silver | His existing battles are rebalanced in the regions of 1.11; his story stays in 2.x |
| J9 | Party data | Headroom for 2.x and possible expansions, without unnecessary engine complexity |
| J10 | Party EXP default | From 25% to 50%, the reference of this series, in Phase 1.11.13 with the check of Kanto. Values chosen in the menu stay, except 25%, which the menu stored as the default since 1.9.3 and cannot be told apart from it |
| J11 | TMs | The owner plays with TMs, so leaders are calibrated against a team that has them. Leaders and notable trainers use TM and HM moves too, chosen so that the AI uses them well |
| J12 | Kanto's parties | As many Pokémon as in 1.10.0, at high levels. The reference player for Kanto changes team and takes turns with nine Pokémon |
| J13 | Forms | Evolved by the level of the evolution; with a stone, an item or friendship from level 36 (Golbat from 48). Exceptions only for a reason (dialogue, a joke, Silver's Golbat until 2.2) |


## Risks

| Risk | Response |
|---|---|
| Larger parties give more experience and undo the balance | Compute the model again in every region |
| Difficulty turns into grinding for players who skip trainers | Test the *necessary battles* profile |
| The AI does not use a planned strategy | Test it in 1.11.2 before designing the team |
| AI changes shift the finished Kanto balance | Prefer moves and items; measure Kanto again |
| Party data does not fit | Solved in 1.11.2: 17.6 KB free |
| Long battles become tiring | Measure turns; vary party sizes |
| Few test teams give misleading results | Several teams, starters and random states |

No Crystal Map Studio feature is needed: Jasmine's trainers use existing
sprites and simple placement.
