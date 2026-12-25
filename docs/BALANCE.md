# Post-Elite Four balance (Phase 1.8.4)

This phase checks the progression added in Phases 1.8.1–1.8.3: from the first
Elite Four through the Kanto routes, the Kanto gyms, the Elite Four rematch and
Red. It keeps two kinds of evidence apart:

- **Technical validation:** the data is what was intended and the game runs it
  correctly (levels, legality, ROM contents, saves).
- **Gameplay balance validation:** whether battles are challenging but fair for
  a player with a normal team, measured in real battles in the emulator.

## Technical validation

| Check | Result |
|---|---|
| Full regression (`python3 tools/qa/run.py`) | 42 suites pass, including battery saves from v1.8.0 and the RAM/SRAM layout check |
| Trainer moves | 2,722 trainer moves checked against level-up, TM, HM and Crystal tutor data; 2,658 are learnable in Generation II. Every move of the teams changed in Phases 1.8.1–1.8.4 is, except Rock Slide on the rematch Steelix, Machamp and Aerodactyl: a Generation I TM (Time Capsule transfer) that the original League teams already use. The 61 others (30 Generation I TMs, 31 egg or event moves) belong to the original game's teams, which were not changed, Red's Espeon's Reflect among them |
| Wild encounters | Unchanged in Phases 1.8.1–1.8.4 |
| Red | Unchanged: Pikachu 81, Espeon 73, Snorlax 75, Venusaur 77, Charizard 77, Blastoise 77 |
| Elite Four rematch | Still optional and repeatable (`t_elite_four`: three full challenges) |
| Generators | `tools/kanto_trainers` and `tools/kanto_gyms` were not deterministic: moves with the same score came out in the order of a Python set, which changes between runs. Ties are now broken by name, and the output is the same under any hash seed. `tools/kanto_gyms/rebalance.py --gyms=...` rewrites only the gyms named, and its audit shows the parties as written in the ROM data |

## Experience model

`tools/balance/curve.py` adds up the trainer experience of each step of Kanto
(Generation II formula: base experience × level / 7 × 1.5 for trainers), splits
it over the team, and converts it to levels for the three growth rates most
teams use. Wild Pokémon are ignored: Kanto's wild levels (2–45) give little.
The player arrives at level 48, the level a team that just beat Lance (44–50)
usually has.

### Six Pokémon trained evenly

| Point | Trainer experience so far | Level (medium fast) | Level (medium slow) | Level (slow) | Next opponents | Their aces |
|---|---:|---:|---:|---:|---|---|
| Arrival in Vermilion | 0 | 48 | 48 | 48 | early routes 45–52 | 45–52 |
| After the early routes | 151,825 | 51 | 51 | 50 | early gyms (Surge, Misty, Erika, Sabrina) | 59, 57, 60, 61 |
| After the early gyms | 299,980 | 54 | 54 | 53 | intermediate routes 50–57 | 50–57 |
| After the intermediate routes | 460,313 | 57 | 57 | 55 | Janine | 67 |
| After Janine and the advanced routes | 628,397 | 59 | 59 | 57 | Brock, Blaine | 68, 69 |
| After seven gyms | 665,780 | 60 | 60 | 58 | Blue | 70 |
| After all 16 badges | 683,177 | 60 | 60 | 58 | Elite Four rematch, Red | 72–77, 81 |

### Four Pokémon carrying the team

| Point | Trainer experience so far | Level (medium fast) | Level (medium slow) | Level (slow) | Next opponents | Their aces |
|---|---:|---:|---:|---:|---|---|
| Arrival in Vermilion | 0 | 48 | 48 | 48 | early routes 45–52 | 45–52 |
| After the early routes | 151,825 | 52 | 52 | 52 | early gyms (Surge, Misty, Erika, Sabrina) | 59, 57, 60, 61 |
| After the early gyms | 299,980 | 57 | 56 | 55 | intermediate routes 50–57 | 50–57 |
| After the intermediate routes | 460,313 | 60 | 60 | 58 | Janine | 67 |
| After Janine and the advanced routes | 628,397 | 64 | 64 | 61 | Brock, Blaine | 68, 69 |
| After seven gyms | 665,780 | 65 | 64 | 62 | Blue | 70 |
| After all 16 badges | 683,177 | 65 | 65 | 62 | Elite Four rematch, Red | 72–77, 81 |

A full League challenge gives 42,048 experience with the original teams and
83,076 with the rematch teams.

### Reading the model

- The order of the gyms changes when experience is earned, not how much there
  is. What matters is how early each gym can be reached: Vermilion, Cerulean,
  Celadon and Saffron are open as soon as the S.S. Aqua docks; Fuchsia needs
  the southern routes or the Cycling Road; Pewter and Cinnabar come last
  (Diglett's Cave or Route 2, and Surf over the sea routes); Viridian needs
  seven badges.
- Phase 1.8.2 put every leader at 65–70 so the gyms could be taken in any
  order. A team arriving in Kanto is around level 51 when it can first reach
  Lt. Surge (ace 65), Misty (65), Erika (66) or Sabrina (67): a gap of 14–16
  levels at the very start, while the later gyms meet a team of 59–60 at
  68–70.
- After 16 badges, a team trained evenly is around level 60, 8–17 levels below
  the rematch (68–77). This was a design choice of Phase 1.8.3 (the rematch is
  optional endgame content); each attempt gives about 83,000 experience.

## Gameplay balance validation

### Method

`tools/qa/tests/t_balance.py` (a slow suite: run it with `--only t_balance` or
`--slow`) plays real battles in the emulator:

- **Teams**, no legendaries, species a Crystal player has at that point:
  - A: Feraligatr, Ampharos, Espeon, Machamp, Pidgeot, Vileplume;
  - B: Typhlosion, Lapras, Alakazam, Heracross, Donphan, Gengar.
- **Stats** from the Generation II formula: base stats, DVs 11/10/11/10, stat
  experience of 400 × level per stat (20,800 at level 52), full HP and PP. No
  inflated stats, and no HP or PP restored during a battle.
- **Moves:** the best legal moves for the level (level up, TM, HM, tutor). A
  real player may not have every TM.
- **Player:** picks the move with the best expected damage (type chart, STAB,
  accuracy), sends the next Pokémon when one faints, never switches by choice
  and uses no items. This is a lower bound for a real player.
- **Levels** come from the model. Each gym is tested at the worst case: fought
  as soon as it can be reached.
- Each battle is played three times (different random states) with both teams.

### Results

Wins out of 6 (2 teams × 3 runs) unless noted, and how many of the player's
Pokémon had fainted when the battle was won.

| Battle | Player level | Before this phase | After this phase |
|---|---:|---:|---:|
| Lt. Surge, the first gym reachable | 52 | 4/6 | 6/6, 2–3 fainted |
| Misty | 53 | 4/6 | 5/6, 2–5 fainted |
| Erika | 53 | 6/6 | 6/6, 1–3 fainted |
| Sabrina | 54 | 0/6 | 5/6, 3–5 fainted |
| Janine, after the intermediate routes | 56 | 6/6, about 4 fainted | not changed |
| Blaine, late | 59 | 2/3 (team A) | not changed |
| Brock, late | 59 | 3/3 (team B), 1–2 fainted | not changed |
| Blue, the last gym | 61 | 6/6, 2–5 fainted | not changed |
| Will rematch | 65 | 3/3 (team A), 2–3 fainted | not changed |
| Karen rematch | 65 | 3/3 (team B), 1–4 fainted | not changed |
| Lance rematch | 65 | 1/3 (team A) | not changed |
| Lance rematch | 70 | 3/3 (team B), 1–5 fainted | not changed |

### Corrections

Only the four gyms open on arrival in Kanto changed, with their gym trainers,
because they were the only spike the battles showed:

| Leader | Ace before → after | Team after |
|---|---|---|
| Lt. Surge | 65 → 59 | 54–59 |
| Misty | 65 → 57 | 52–57 |
| Erika | 66 → 60 | 55–60 |
| Sabrina | 67 → 61 | 56–61 |

Their 15 gym trainers follow their leader (3–7 levels below), as in Phase
1.8.2. Each of these aces is still above every route trainer reachable before
the gym (the early routes, 45–52), so the gyms can still be taken in any order;
`t_kanto_gyms` now checks this rule per gym instead of comparing every leader
with every route trainer.

Misty first went to 59 like Lt. Surge, which gave 3/6. Her team is all Water,
with Ice Beam on most Pokémon and a Quagsire immune to Electric, so it is
harder than its level suggests; at 57 it gives 5/6.

Janine was also tried at 63. She was already 6/6 at 67 with the same end
state, so she stayed at 67: the battles did not support the change. Brock,
Blaine, Blue, the route trainers, the Elite Four rematch and Red did not change.

### Remaining limitations

- The player in the tests uses no items and never switches by choice; a real
  player with potions and type switching does better, so the rates above are a
  lower bound. Two teams and three runs per battle are a sample, not a proof.
- The moves come from the best legal set, which may include TMs a player does
  not have; that makes the player side stronger.
- Gym trainers, route trainers and Red were not tested in battle for balance
  (only their data, and the representative battles of Phases 1.8.1–1.8.3).
- The Elite Four rematch is the steepest step: a team trained evenly reaches it
  around level 60, and Lance's rematch needs about level 70. It is optional and
  every attempt gives experience, but players should expect to train for it.
- The model ignores wild Pokémon, Exp. Share and the Lucky Egg, and assumes
  every trainer is fought.

## Phase 1.9.3: progression with the party share

Phases 1.9.1–1.9.2 let every party Pokémon earn experience (default 60% for
those that do not fight, configurable in the Option menu). This section checks
what that does to the curve above.

### Model

`tools/balance/curve.py [start level] [team size] [share %]` now includes the
share: with one participant per defeated Pokémon rotating through a team of n,
each Pokémon gets reward × (1/n + share × (n − 1)/n), about four times more than
without the share at 60%.

Johto, before the first Elite Four (the 185 regular trainers, the eight leaders
and the League, no phone rematches, no wild Pokémon), team of six from level 5:

| Share | Level at Lance (medium fast / medium slow / slow) |
|---:|---|
| OFF | 34 / 35 / 31 (real players arrive around 45 with wild battles) |
| 25% | 44 / 45 / 41 |
| 60% | 53 / 54 / 50 |

Kanto, team of six arriving at level 53 (the 60% Johto estimate):

| Point | Opponents | 60% | 25% | OFF |
|---|---|---:|---:|---:|
| Early gyms | 57–61 | 63 | 59 | 55 |
| Janine | 67 | 76 | 68 | 60 |
| Brock, Blaine | 68–69 | 82 | 72 | 63 |
| Blue | 70 | 84 | 73 | 63 |
| Elite Four rematch | 72–77 | 84 | 73 | 63 |

(medium fast growth; slow growth is 3–6 levels lower.)

### Battles

Same method as above (two teams, three runs, no items), at the levels of the
model:

| Battle | Share 60% | Share 25% |
|---|---|---|
| Lt. Surge | level 63: 6/6, 0–2 fainted | level 59: 6/6, 0–2 fainted |
| Janine | level 76: 6/6 | level 68: 6/6 |
| Blue | level 84: 6/6, 0–2 fainted, 65–97% HP left | level 73: 6/6, 0–3 fainted, 50–89% HP left |
| Lance rematch | level 84: 6/6, 1–2 fainted | level 73: 6/6, 1–3 fainted |
| Karen rematch | level 84: 3/3, 1–3 fainted | level 73: 3/3, 0–3 fainted |

### Findings

- At the default 60%, a team that fights the trainers it meets is above the
  whole Kanto curve after the first gyms and 7–12 levels above the Elite Four
  rematch; the post-Elite Four content of Phases 1.8.1–1.8.4 becomes easy.
- At 25%, the team follows the opponents' curve closely (early gyms at the
  same level, Blue and the rematch about level 73), and the battles stay
  challenging and are always won.
- OFF gives the curve measured in Phase 1.8.4, with the grinding it implies.
- Nothing is wrong technically: the share works as designed. The question is
  which default the game should have.

### Decision

The project owner chose a **25% default**: the curve of the trainer phases is
kept, and players can still pick ×0.6 or ×1 for less grinding. Trainers, wild
Pokémon and experience yields stay as they are.

Option byte 0 (the default, and every save made before the option) now means
25%. The values a Phase 1.9.2 player could choose keep their meaning (2 is
still 25%), and 60% got the new value 5, so no save needs a migration; only a
1.9.2 player who left the default at 60% moves to 25%.

### Regression

- Full suite and the slow `t_balance` suite pass on the Phase 1.9.2 build.
  `t_balance` now also recognizes a lost battle when every Pokémon has
  fainted (it used to report such a battle as not finished).
- Battery saves from v1.8.0, Phase 1.9.1 and Phase 1.9.2 load, save and
  reload with their data intact (`t_saves`, `t_compat_shiny` with each as
  baseline).


## Phase 1.11.1: Johto progression baseline

Measured on 1.10.0, before any Johto trainer changes. Later phases of the
[Johto difficulty overhaul](JOHTO_DIFFICULTY.md) are compared with it. No game
data changed in this phase.

### Tools

| Tool | What it does | Time |
|---|---|---|
| `python3 tools/balance/johto.py` | Progression model: levels at every leader. `--route` shows each leg, `--trainers` every trainer next to the player's level, `--wander 0.5` fewer wild battles | 5 s |
| `t_johto_play` (normal suite) | Checks the model against the game's experience and repeats the reported playthrough | 1 min |
| `t_johto_<leader>1`–`4`, `t_johto_trainers1`–`20` (slow suites) | Real battles against every leader, the first League and every Johto trainer | 8 min in all |
| `python3 tools/balance/bench_report.py` | Tables of the last benchmark run | — |
| `python3 tools/balance/sample.py CHUCK` | 36 battles against one leader; `--share 25`, `--tms` (Phase 1.11.7) | 1 min |

The model walks the real maps ([world.py](../tools/balance/world.py)): it finds
the trainers that cannot be avoided and counts the steps in grass, caves and
water, which give the expected wild battles. The battles use the game's own
engine, AI and experience.

| Player | Way | Trainers | Wild Pokémon |
|---|---|---|---|
| Necessary | Shortest | Only those that cannot be avoided | Runs from all |
| Explorer | The same, plus every item and trainer on the way | All | Fights those it meets |
| Complete | The same, plus side areas | All | Fights those it meets |

### The reported playthrough

Reproduced. With Party EXP at 50%, a level 8 Pidgey that fights all of Sprout
Tower reaches level 13, and the model's explorer meets Falkner with a starter
at 15 and Pidgey at 14 (reported: about 16 and 13–14). Nothing was tuned to
get there. Falkner against Pidgey alone, without items:

| Pidgey's level | 9 | 11 | 13 | 14 |
|---|---:|---:|---:|---:|
| Won | 0/6 | 4/6 | 6/6 | 6/6 |

### Levels

Average level of the party when each leader is met, for three teams (one for
each starter) that grow to six Pokémon caught on the way.

| Leader | Ace | Necessary OFF | Necessary 25% | Necessary 50% | Necessary 60% | Necessary 100% | Explorer OFF | Explorer 25% | Explorer 50% | Explorer 60% | Explorer 100% | Complete OFF | Complete 25% | Complete 50% | Complete 60% | Complete 100% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Falkner | 9 | 7 | 8 | 8 | 8 | 8 | 12 | 13 | 14 | 14 | 15 | 12 | 13 | 14 | 14 | 15 |
| Bugsy | 16 | 10 | 11 | 12 | 12 | 13 | 16 | 17 | 19 | 19 | 21 | 16 | 17 | 19 | 19 | 21 |
| Whitney | 20 | 12 | 14 | 14 | 15 | 16 | 19 | 22 | 24 | 25 | 28 | 19 | 22 | 24 | 25 | 28 |
| Morty | 25 | 14 | 16 | 17 | 18 | 19 | 21 | 25 | 28 | 29 | 32 | 21 | 25 | 28 | 29 | 32 |
| Chuck | 30 | 18 | 21 | 24 | 24 | 27 | 26 | 32 | 36 | 37 | 42 | 26 | 32 | 36 | 37 | 42 |
| Jasmine | 35 | 18 | 22 | 24 | 25 | 28 | 26 | 32 | 36 | 38 | 42 | 26 | 32 | 36 | 38 | 42 |
| Pryce | 31 | 19 | 23 | 26 | 27 | 30 | 28 | 35 | 40 | 42 | 47 | 29 | 36 | 40 | 42 | 48 |
| Clair | 40 | 23 | 28 | 32 | 33 | 38 | 32 | 41 | 47 | 49 | 55 | 34 | 43 | 49 | 51 | 58 |
| Will | 42 | 24 | 30 | 34 | 36 | 40 | 36 | 46 | 52 | 54 | 62 | 37 | 48 | 54 | 57 | 65 |

Explorer at 50%, highest member / average:

| Leader | 1 Pokémon | 2 Pokémon | 3 Pokémon | 4 Pokémon | 6 Pokémon | 4 Pokémon, starter 50% | 6 Pokémon, starter 40% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Falkner | 16 / 16 | 15 / 14 | 14 / 14 | 15 / 14 | 15 / 14 | 15 / 14 | 14 / 14 |
| Bugsy | 23 / 23 | 21 / 21 | 21 / 19 | 20 / 19 | 20 / 19 | 22 / 18 | 21 / 19 |
| Whitney | 31 / 31 | 28 / 28 | 28 / 27 | 28 / 25 | 27 / 24 | 30 / 25 | 29 / 24 |
| Morty | 35 / 35 | 32 / 32 | 31 / 30 | 31 / 29 | 30 / 28 | 34 / 29 | 33 / 28 |
| Chuck | 45 / 45 | 41 / 41 | 40 / 39 | 39 / 38 | 39 / 36 | 42 / 38 | 42 / 36 |
| Jasmine | 45 / 45 | 42 / 42 | 40 / 40 | 40 / 38 | 39 / 36 | 42 / 38 | 42 / 36 |
| Pryce | 50 / 50 | 46 / 46 | 45 / 44 | 44 / 42 | 43 / 40 | 47 / 42 | 47 / 40 |
| Clair | 58 / 58 | 53 / 53 | 51 / 51 | 50 / 49 | 49 / 47 | 53 / 49 | 53 / 47 |
| Will | 64 / 64 | 59 / 58 | 56 / 56 | 55 / 54 | 54 / 52 | 59 / 54 | 59 / 52 |

After Morty, Chuck, Jasmine and Pryce can be beaten in any order. Explorer at
50%, average level:

| Order | Chuck | Jasmine | Pryce | Clair | Will |
|---|---:|---:|---:|---:|---:|
| Chuck, Jasmine, Pryce | 36 | 36 | 40 | 47 | 52 |
| Chuck, Pryce, Jasmine | 36 | 40 | 40 | 47 | 52 |
| Jasmine, Chuck, Pryce | 38 | 36 | 41 | 48 | 53 |
| Jasmine, Pryce, Chuck | 41 | 36 | 40 | 48 | 53 |
| Pryce, Chuck, Jasmine | 40 | 40 | 35 | 47 | 52 |
| Pryce, Jasmine, Chuck | 41 | 40 | 35 | 48 | 53 |

Half as many wild battles change these levels by 1 at most, and twice as many
by 2.

### Leaders and first League

Battles won. The player attacks with the best expected damage, uses only moves
learned by level, no items, and never switches by choice, so a person does
better. The *simple player* sends its Pokémon in order; the others lead with,
and replace a fainted Pokémon by, the best matchup. *Alone* is each Pokémon of
the explorer's team by itself. League members are fought one at a time, at
full health.

| Opponent | Level at 50% | explorer 50%, simple player | explorer 50% | necessary 50% | explorer 0% | explorer 25% | explorer 100% | alone | Fainted in wins | HP left in wins | Turns |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Falkner | 14 | 12/12 | 12/12 | 0/6 | 6/6 | 6/6 | 6/6 | 4/6 | 0.2 | 75% | 5 |
| Bugsy | 19 | 12/12 | 12/12 | 4/6 | 6/6 | 5/6 | 6/6 | 5/10 | 0.5 | 78% | 8 |
| Whitney | 24 | 12/12 | 12/12 | 0/6 | 4/6 | 6/6 | 6/6 | 7/14 | 0.5 | 82% | 7 |
| Morty | 28 | 9/12 | 11/12 | 0/6 | 1/6 | 4/6 | 6/6 | 5/15 | 0.7 | 81% | 12 |
| Chuck | 36 | 12/12 | 12/12 | 3/6 | 5/6 | 6/6 | 6/6 | 8/17 | 0.4 | 90% | 6 |
| Jasmine | 36 | 12/12 | 12/12 | 0/6 | 1/6 | 6/6 | 6/6 | 2/17 | 0.9 | 79% | 8 |
| Pryce | 40 | 12/12 | 12/12 | 4/6 | 6/6 | 6/6 | 6/6 | 11/18 | 0.1 | 95% | 6 |
| Clair | 47 | 12/12 | 12/12 | 0/6 | 1/6 | 6/6 | 6/6 | 1/18 | 1.1 | 76% | 12 |
| Will | 52 | 12/12 | 12/12 | 0/6 | 0/6 | 6/6 | 6/6 | 7/18 | 0.5 | 85% | 11 |
| Koga | 52 | 12/12 | 12/12 | 2/6 | 3/6 | 6/6 | 6/6 | 5/18 | 0.8 | 81% | 14 |
| Bruno | 52 | 12/12 | 12/12 | 0/6 | 3/6 | 6/6 | 6/6 | 4/18 | 0.6 | 83% | 10 |
| Karen | 52 | 12/12 | 12/12 | 1/6 | 0/6 | 6/6 | 6/6 | 2/18 | 1.6 | 67% | 16 |
| Champion | 52 | 8/12 | 9/12 | 0/6 | 0/6 | 2/6 | 6/6 | 0/18 | 3.6 | 34% | 20 |

### Ordinary trainers

Each trainer once with each team, explorer at 50%, simple player. HP lost is a
share of the whole party's HP.

| Before | Trainers | Battles won | Battles without a faint | Median HP lost | Trainers that cost 25% HP or more | Turns (median) |
|---|---:|---:|---:|---:|---:|---:|
| Falkner | 16 | 39/42 | 93% | 6% | 4 | 4 |
| Bugsy | 23 | 69/69 | 100% | 3% | 0 | 3 |
| Whitney | 31 | 87/87 | 97% | 0% | 3 | 3 |
| Morty | 15 | 39/39 | 87% | 1% | 2 | 3 |
| Chuck | 38 | 114/114 | 99% | 0% | 0 | 2 |
| Pryce | 31 | 93/93 | 100% | 0% | 0 | 2 |
| Clair | 61 | 177/177 | 99% | 0% | 0 | 2 |
| Will | 22 | 60/60 | 100% | 0% | 0 | 3 |

The typical trainer's strongest Pokémon is this far below the player's
average:

| Before | Falkner | Bugsy | Whitney | Morty | Chuck | Pryce | Clair | Elite Four |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Levels | −6 | −6 | −8 | −10 | −13 | −18 | −20 | −17 |

### Findings

1. **Ordinary trainers are no danger.** The explorer won 678 of 681 battles
   and lost only Cherrygrove's equal battle with Silver. Most cost no HP worth
   mentioning.
2. **The main cause is the levels of the trainers, not the share.** The player
   gains about 38 levels from Falkner to the League. The trainers fall behind
   from 6 to 20 levels. With the share OFF the explorer still beats Falkner,
   Bugsy and Pryce every time.
3. **Leaders do not stop the explorer at 50%.** Only Morty (20 of 24) and Lance
   (17 of 24) won any battle. Pryce and Chuck are the weakest: a single Pokémon
   often beats them (11 of 18 and 8 of 17).
4. **The setting matters a lot.** Without the share, Morty, Jasmine, Clair,
   Will, Karen and Lance usually beat the explorer; at 100% nobody does.
5. **Skipping everything already needs training.** The necessary player loses
   every battle against Falkner, Whitney, Morty, Jasmine and Clair in the
   current game. No design can suit both this player and the explorer.
6. **Wild Pokémon stop being useful.** Routes 42 and 43 have levels 13–17 for a
   player around 37, and Route 44 has 22–26 for one around 46. A new team member
   starts far behind.
7. **The League hands over a stronger team than Kanto expects:** about level
   52 before the League at 50%, where Kanto's early routes are 45–52.

### Targets for the regional phases

For the explorer at 50%, measured with these tools. They are starting points,
to be judged together with real play.

| Measure | Now | Target |
|---|---|---|
| Battles won against a leader (24 per leader, both kinds of player) | 83–100% | 50–75%. A person, with items and switching, should then win about 60–80% of first attempts |
| A leader beaten by one Pokémon alone | 1 of 18 to 11 of 18 | At most 1 in 10 |
| Explorer at 25% | 4 to 6 of 6 | Can win: at least 2 of 6 |
| Explorer at 100% | 6 of 6 | Easier, but the leader still makes Pokémon faint |
| Ordinary trainers: median HP lost | 0–6% | 10–25% |
| Ordinary trainers that cost 25% of the party's HP or more | 9 of 237 | About one in four |
| Ordinary battles won | 99.6% | 90–97% |
| Trainer's strongest Pokémon against the player's average | −6 to −20 | −4 to 0 |
| Turns, ordinary trainers (median) | 2–4 | 4–8 |

Starting level for each ace, near the explorer's level at 50%:

| Leader | Ace now | Start testing at |
|---|---:|---:|
| Falkner | 9 | 13–14 |
| Bugsy | 16 | 18–19 |
| Whitney | 20 | 23–25 |
| Morty | 25 | 27–29 |
| Chuck, Jasmine, Pryce (any order) | 30, 35, 31 | 35–38 |
| Clair | 40 | 45–48 |
| Elite Four and Lance | 42–50 | 49–54 |

Larger parties give more experience, so each region runs the model again
before its levels are final, and levels are raised only as far as the battles
need.

### Limits of the baseline

- Three teams and 24 battles per leader: a difference of two or three battles
  means nothing.
- The test player uses no status moves, items, TMs or voluntary switches.
- Trainers that turn around count as looking everywhere; a careful player can
  pass some of them.
- Not in the model: rematches, the Bug-Catching Contest, fishing, Headbutt, the
  Lucky Egg, traded Pokémon and lost battles.
- The necessary player's count of trainers is a minimum. Nobody plays exactly
  like that.
- The complete player differs little from the explorer until Clair, because
  Johto has few side areas with trainers before that.


## Series 1.11: results by region

Measured like the baseline above, after each regional phase. The parties before
and after are in [JOHTO_TRAINERS.md](JOHTO_TRAINERS.md).

### Phase 1.11.3: New Bark Town to Violet City

| Measure (explorer at 50%) | 1.10.0 | Now | Target |
|---|---:|---:|---:|
| Battles won against Falkner | 24 of 24 | 32 of 48 (67%) | 50–75% |
| The same with Party EXP at 25% | 6 of 6 | 7 of 12 | at least 1 in 3 |
| The same with Party EXP at 100% | 6 of 6 | 12 of 12 | easier |
| Falkner against Pidgey alone, level 13–14 | 12 of 12 | 0 of 12 | at most 1 in 10 |
| Ordinary battles won | 93% | 93% | 90–97% |
| Median HP lost to an ordinary trainer | 6% | 23% | 10–25% |
| Trainer's strongest Pokémon against the player | −6 | −4 to −2 | −4 to 0 |

- The player reaches Falkner around level 15–16 instead of 14, because the
  trainers give 3,567 experience instead of 2,147. Later leaders are reached at
  the same level as before, or one above.
- **The starter matters.** Quilava with Pidgey won all 16 battles, and Quilava
  alone still wins often. Chikorita with Pidgey won 13 of 16. Totodile with
  Bellsprout, the worst pair against birds, usually loses and does better with
  another partner.
- Nine of the sixteen trainers cost 25% of the party's HP or more, above the
  target of one in four. Parties of one or two Pokémon make that share high; the
  median is in the target, and only Elder Li and Silver win battles.
- Silver's first battle did not change: one starter against another, both at
  level 5. A defeat there does not stop the game.


### Phase 1.11.4: Route 32 to Azalea Town

| Measure (explorer at 50%) | 1.10.0 | Now | Target |
|---|---:|---:|---:|
| Battles won against Bugsy | 24 of 24 | 33 of 48 (69%) | 50–75% |
| The same with Party EXP at 25% | 5 of 6 | 4–5 of 12 | at least 1 in 3 |
| The same with Party EXP at 100% | 6 of 6 | 10 of 12 | easier |
| Bugsy against one Pokémon alone | 5 of 10 | 1 of 10 (2 of 24 in a longer run) | at most 1 in 10 |
| Silver in Azalea Town | 3 of 3 | 7 of 9 | 50–75% |
| Ordinary battles won, Silver included | 100% | 99% | 90–97% |
| Median HP lost to an ordinary trainer | 3% | 12% | 10–25% |
| Trainers that cost 25% of the party's HP or more | 0 of 23 | 8 of 26 | about 1 in 4 |

- **Bugsy** leads with sleep and paralysis, and Shuckle's Rollout answers the
  Fire and Flying types that used to sweep his gym. Every starter's team wins
  between 3 and 8 of 8 battles.
- **Silver** has Magnemite from here on, one battle earlier than before.
- The region gives 2.3 times the experience it gave (9,366 → 21,178, counting
  the three versions of Silver). The player meets Bugsy at level 24 instead of
  19 and Whitney at 27 instead of 24. From Chuck on, the difference is one level
  or none.
- The *necessary* player, at level 14, loses to Bugsy (0 of 12; before, 4 of 6).
  Someone who avoids every battle has to train.
- **Ralph's first Pokégear rematch (one Goldeen) is now weaker than his first
  battle**, and Liz's is about the same, until Phase 1.11.12 rebuilds the
  rematches.


### Phase 1.11.5: Ilex Forest to Goldenrod City

| Measure (explorer at 50%) | 1.10.0 | Now | Target |
|---|---:|---:|---:|
| Battles won against Whitney | 24 of 24 | 109 of 144 (76%, three runs) | 50–75% |
| The same with Party EXP at 25% | 6 of 6 | 11 of 36 | at least 1 in 3 |
| The same with Party EXP at 100% | 6 of 6 | 36 of 36 | easier |
| Whitney against one Pokémon alone | 7 of 14 | 0 of 14 | at most 1 in 10 |
| HP left when Whitney is beaten | 82% | 45–48%, about two fainted | — |
| Turns against Whitney | 7 | 22 | — |
| Ordinary battles won | 100% | 100% | 90–97% |
| Median HP lost to an ordinary trainer | 0% | 10% | 10–25% |

- **Whitney** uses sleep (Clefairy) and paralysis (Dunsparce) first, then
  strong attackers, a Snorlax that raises its stats with Curse and sleeps to
  recover, and Miltank with Rollout, Attract and Milk Drink. Meganium at level
  36, above the party's average, is the only Pokémon that beat her alone in a
  longer run (5 of 8).
- **The team matters.** The Cyndaquil and Chikorita teams win most battles; the
  Totodile team, with Growlithe and Nidorino caught late and still at levels
  26–28, won 5 of 16.
- **The player is stronger from here on.** The region gives 3.3 times the
  experience it gave. Whitney is met at level 33 instead of 24, and Morty at
  35 instead of 28. The gap closes by itself, since higher levels need more
  experience: 4 levels at Chuck and 2 at the first Elite Four. The next
  regions start from these levels.
- Ordinary trainers wear the party down but never won. With five Pokémon, one
  trainer is a small share of the party's HP.
- **Pokégear rematches:** the first one of Todd, Gina, Arnie, Irwin, Jack,
  Beverly, Liz and Alan is now below their first battle. Phase 1.11.12 rebuilds
  them.


### Phase 1.11.6: Ecruteak City

| Measure (explorer at 50%) | 1.10.0 | Now | Target |
|---|---:|---:|---:|
| Battles won against Morty | 20 of 24 | 63 of 84 (75%, two runs) | 50–75% |
| The same with Party EXP at 25% (the game's default) | 4 of 6 | **12 of 84 (14%)** | at least 1 in 3 |
| The same with Party EXP at 100% | 6 of 6 | 12 of 12 | easier |
| Morty against one Pokémon alone | 5 of 15 | 0 of 15 | at most 1 in 10 |
| Silver in the Burned Tower | 3 of 3 | 23 of 24; 13 of 24 at 25% | can be won at 25% |
| Ordinary battles won | 100% | 100% | 90–97% |
| Median HP lost to an ordinary trainer | 1% | 10% | 10–25% |

- **Morty** puts the party to sleep for Dream Eater, confuses it, and has
  Marowak against Electric types and Umbreon against Psychic ones.
- **Silver** has Sneasel from here on, one battle earlier than before. This
  battle cannot be avoided, so it is easier than a leader.
- The Kimono Girls keep one evolution of Eevee each: five short battles.
- The region gives 2.5 times the experience it gave. Morty is met at level 37
  and Chuck around 42.
- The *necessary* player, at level 23, cannot beat Morty (0 of 12, as in 1.10.0).

**The default of Party EXP.** From Goldenrod City on, the explorer at 25% is 3
to 4 levels below the one at 50%, and that decides the battles: other teams
tested for Morty gave 83–94% at 50% and still only 11–25% at 25%. The series is
balanced for 50%, while the game starts at 25%, chosen in Phase 1.9.3 for the
old trainers. At 25% the test player beat Bugsy in 14 of 36 battles and Whitney
in 10 of 36. The project owner decided to change the default to 50% in Phase
1.11.13, together with a new check of Kanto.


### Phase 1.11.7: Olivine City and Cianwood City

| Measure (explorer at 50%) | 1.10.0 | Now | Target |
|---|---:|---:|---:|
| Battles won against Chuck | 24 of 24 | 65 of 84 (77%) | 50–75% |
| Battles won against Jasmine | 24 of 24 | 63 of 84 (75%) | 50–75% |
| Chuck and Jasmine with Party EXP at 25% | 6 of 6 each | 27 and 28 of 48 | at least 1 in 3 |
| One Pokémon alone, Chuck and Jasmine | 8 and 2 of 17 | 1 of 17 each | at most 1 in 10 |
| Ordinary battles won | 100% | 99.7% | 90–97% |
| Median HP lost to one ordinary trainer | 0% | 6% | 10–25% |
| The nine trainers of the lighthouse, together | — | 90% of the party's HP | — |
| The fourteen swimmers of Routes 40 and 41, together | — | 125% of the party's HP | — |

- **Chuck** hits hard and answers his weaknesses: Hitmonchan's punches,
  Sudowoodo and Machamp against Flying types, Faint Attack against Psychic ones.
- **Jasmine** resists almost everything, with Earthquake against Fire types,
  Skarmory out of reach of Ground ones, and an Ampharos like the one of the
  lighthouse. A first version with Lanturn was dropped: the Chikorita team
  never beat it.
- **38 trainers in a row** would have given too much experience at the size of
  the earlier regions, and a player far above Kanto. Most have one or two
  Pokémon with better moves, and six have three. One alone costs little; the lighthouse and the sea in one go need
  healing.
- Chuck is met at level 46 instead of 42, Pryce around 49 and the first Elite
  Four around 58.
- **TMs help a lot.** With the TMs the story gives, the test player won 35 of 36
  battles against Chuck, 34 of 36 against Jasmine and 32 of 36 against Morty.
  Phase 1.11.7.1 answers this.


### Phase 1.11.7.1: TM and HM moves, for a player with TMs

The project owner plays with TMs and wants memorable battles, neither easy nor
impossible. The reference is now an explorer at 50% who has one copy of each TM
available at that point (the three elemental punches sold in Goldenrod City
included) and the HMs. 36 battles each (`tools/balance/sample.py --tms`), so a
difference of a few battles means nothing:

| Leader | With TMs | Without TMs | With TMs, Party EXP at 25% |
|---|---:|---:|---:|
| Falkner (no TMs before him) | 23 (64%) | 23 (64%) | 18 (50%) |
| Bugsy | 21 (58%) | 18 (50%) | 14 (39%) |
| Whitney | 30 (83%) | 28 (78%) | 7 (19%) |
| Morty | 29 (81%) | 25 (69%) | 9 (25%) |
| Chuck | 28 (78%) | 24 (67%) | 13 (36%) |
| Jasmine | 31 (86%) | 21 (58%) | 20 (56%) |

- **Whitney, Morty and Jasmine are at or a little above the 60–80% target.**
  Harder versions were tried and dropped: they left Whitney without a single win
  at 25%, and the Chikorita team with 2 of 12 against
  Jasmine, instead of 7.
- **The team still matters.** The Totodile team won 2 of 12 against Falkner, and
  the Cyndaquil team wins almost always.
- **At 25% Whitney and Morty are very hard** for a player who neither heals
  nor switches, and the Chikorita team never beat Jasmine. The default becomes 50% in Phase 1.11.13.
- **Silver** was beaten in 12 of 12 battles in Azalea Town and 11 of 12 in the
  Burned Tower with TMs (10 of 12 in both without), with about half of the HP left
  in the second. **Eusine** won 1 of 12. The Kimono Girls and the gym trainers
  changed here lost all their battles, as ordinary trainers should.
- **Kanto:** the trainers there who use Fury Cutter or Rollout, the moves of the
  AI change, were fought before and after: 50 of 52 won both times, with 58% of
  the HP left both times.
- **A fix in the test player.** When a Pokémon learned a move in the middle of a
  battle, it could lose its best attack or never leave the menu. The results of
  the earlier phases above were measured before this fix.


### Phase 1.11.8: Mahogany Town and the Rocket Base

| Measure (explorer at 50%, with TMs unless noted) | Now | Target |
|---|---:|---:|
| Battles won against Pryce | 71 of 108 (66%, three runs) | 60–80% |
| The same without TMs | 19 of 36 (53%) | — |
| The same with Party EXP at 25% | 10 of 36 (28%) | about 1 in 3 |
| Pryce against one Pokémon alone | 0 of 18 | at most 1 in 10 |
| Pryce before Chuck and Jasmine (level 45) | 4 of 18 | — |
| Ordinary battles won | 96 of 96 | 90–97% |
| Median HP lost to one ordinary trainer | 4% | 10–25% |
| The Rocket Base together | 91% of the party's HP | — |

- **Pryce** starts with Dewgong and its Rest and Sleep Talk, puts Pokémon to
  sleep with Jynx, and answers Fire, Electric, Rock and Fighting types with
  Piloswine's Earthquake, Slowking and Lapras. His ace has Icy Wind, the TM he
  gives. Every team of the model can win: the Cyndaquil one almost always, the
  Totodile one 4 or 5 times in 12.
- **He is now a leader for after Chuck and Jasmine.** The game lets the player
  reach him first, around level 45, and then he is very hard.
- **Most trainers have one Pokémon**, close to the player's level and with good
  moves. A first version with two or three each gave over 95,000 experience (34,717
  in 1.10.0) and took the player to level 61 at the first Elite Four; this one
  gives 80,944. The first Elite Four is still met around level 61, against
  58 before this phase. Phases 1.11.9 and 1.11.10 have to keep that in check, and
  Phase 1.11.13 checks Kanto, whose first leaders are at levels 57–59.
- The two Executives, with four Pokémon, and Cooltrainer Aaron, with three, are
  the hard battles of the region outside the gym. In one go, the base needs healing.
- Tully's, Brent's and Tiffany's first Pokégear rematches are now weaker than
  their first battles, until Phase 1.11.12.


### Phase 1.11.9: Radio Tower to Blackthorn City

| Measure (explorer at 50%, with TMs unless noted) | Now | Target |
|---|---:|---:|
| Battles won against Clair | 23 of 36 (64%) | 60–80% |
| The same without TMs | 14 of 36 (39%) | — |
| The same with Party EXP at 25% | 9 of 36 (25%) | about 1 in 3 |
| Clair against one Pokémon alone | 0 of 18 | at most 1 in 10 |
| Silver in the Goldenrod Underground | 10 of 12; 8 of 12 without TMs | can be lost |
| The Rocket boss of the Radio Tower | 9 of 12 | can be lost |
| Other battles won | 207 of 207 | 90–97% |
| Median HP lost to one ordinary trainer | 4% | 10–25% |
| Rocket battles of the takeover together, without Silver | 235% of the party's HP | — |

- **Clair** leads with a Dragonair that paralyzes, and Kingdra has Smokescreen
  and good coverage. Two versions were dropped: with Gyarados, Aerodactyl,
  Charizard and Dragonite, one Ampharos beat four of her six Pokémon, while the
  Totodile and Chikorita teams won 1 of 24. Rhydon now stops Electric types, and
  Ampharos replaces a fourth Flying type.
- **The team still matters:** the Cyndaquil team, with Ampharos and Alakazam, won
  12 of 12, the Totodile one 7 and the Chikorita one 4. Without TMs the Totodile
  team did not win.
- **Experience.** The trainers the explorer meets give 102,480, against 82,094 in
  1.10.0 (+25%, against more than double in the earlier regions). Most have one
  Pokémon, often one that has not evolved, with strong moves. Clair is met around
  level 58 and the first Elite Four around 62, one level more than before this
  phase for each.
- Silver keeps Golbat; its evolution belongs to Phase 2.2.
- The first Pokégear rematches of Vance, Wilton, Parry and Erin are now weaker
  than their first battles, until Phase 1.11.12.


### Phase 1.11.10: Routes 26 and 27, Victory Road and the first Elite Four

Battles won of 36 by an explorer, each one with a healed team. The experience of
the battles before each member counts.

| Opponent | With TMs, 50% | Without TMs, 50% | With TMs, 25% |
|---|---:|---:|---:|
| Will | 26 (72%) | 30 (83%) | 8 (22%) |
| Koga | 28 (78%) | 22 (61%) | 7 (19%) |
| Bruno | 31 (86%) | 28 (78%) | 11 (31%) |
| Karen | 28 (78%) | 25 (69%) | 15 (42%) |
| Lance | 23 (64%) | 13 (36%) | 8 (22%) |

- **The five battles come in a row**, without a Pokémon Center, so each one alone
  is a little easier than the 60–80% of a Gym Leader. The model does not measure
  the whole row: it uses no items, and a person needs them here.
- **At 25% the first Elite Four is very hard**, with a team at levels 54–56.
- **The team matters, most of all against Lance:** the Cyndaquil team, with
  Ampharos, won 12 of 12, the Totodile one 8 and the Chikorita one 3.
- **Silver** in Victory Road: 11 of 12 with TMs, 6 of 12 without. The other
  trainers lost all 48 battles, taking 6% of the party's HP on average.
- The trainers the explorer meets give 44,305 experience, against 35,667 in
  1.10.0, and the League 62,709 against 42,048. The player enters it around level
  62 and leaves it around 65 (56–57 at 25%).
- **Kanto comes next and starts below that:** Misty has levels 52–57 and Lt. Surge
  54–59. Silver at Mt. Moon has levels 41–45, below his battle in Victory Road.
  Phase 1.11.13 has to raise them.
- Lance keeps his three Dragonite, now with different moves. Bruno has Heracross
  instead of Hitmontop, which could not stop Psychic types, and Steelix instead
  of Onix; Koga has Tentacruel and Weezing instead of Ariados and Forretress;
  Will has Hypno instead of his second Xatu. Machamp and Aerodactyl keep Rock
  Slide, a TM only in Generation I, which they had in the original game.
- The first Pokégear rematches of Reena, José, Gaven and Beth are weaker than
  their first battles, until Phase 1.11.12.


### Phase 1.11.11: Jasmine's gym

- The explorer with TMs won all 36 battles against the three new trainers, losing
  5% to 9% of the party's HP in each.
- They give 5,128 experience together. The player meets Jasmine at level 47–48,
  as before, and Clair and the first Elite Four at the same levels. Jasmine lost
  31 of 36 battles, the same number as in Phase 1.11.7.1.
- Irene, Jenn and the twins of the Dragon's Den went up one level, to stay within
  five levels of the player.


### Phase 1.11.12: Pokégear rematches

Every team fought once by each of the three teams with TMs, at the level of the
moment that unlocks it (300 battles, no healing before or during).

| Unlocked by | Player | Battles won | HP lost |
|---|---:|---:|---:|
| Goldenrod City to Cianwood City | 30–46 | 30 of 30 | 5–18% |
| Mahogany Town to the Rocket Base | 49–52 | 24 of 24 | 9–11% |
| Radio Tower, Blackthorn City | 57 | 39 of 39 | 8–12% |
| Elite Four | 65 | 72 of 72 | 13% |
| Power restored to Kanto | 67 | 62 of 63 | 25% |
| 16 badges (teams of level 70) | 72 | 70 of 72 | 30% |

- The player's levels after the first Elite Four are an estimate until Phase
  1.11.13 measures Kanto again.
- The hardest are Reena, Beth and Gaven, who have five Pokémon with 16 badges.
- The notes above about rematches weaker than first battles no longer apply.
- Rematches are optional and not in the progression model.
- Phase 1.11.13 raised the teams for 16 badges by six levels, since the player
  ends Kanto around level 80.


### Phase 1.11.13: Kanto and the endgame

**The problem.** The explorer leaves the first Elite Four around level 65, not 48.
With the old parties, beating every trainer of Kanto took a team of six from
there to 87 at 50%, over opponents of 45 to 70. More levels alone would have made
it worse, because they give more experience.

**The change.** Higher levels and shorter parties: 72 route trainers and 20 gym
trainers with one Pokémon, two for the last one of each route and gym. The
experience of Kanto went from 683,177 to 434,076.

| Point (`python3 tools/balance/curve.py`) | Player | Next opponents |
|---|---:|---|
| Arrival in Vermilion | 65 | early routes 62–66 |
| After the early routes | 68 | Surge 69, Misty 67, Erika 72, Sabrina 68 |
| After those four gyms | 72–73 | intermediate routes 66–70 |
| After the intermediate routes | 75 | Janine 76 |
| After the advanced routes, 70–74 | 78 | Brock 78, Blaine 78 |
| After seven gyms | 80 | Blue 79 |
| After 16 badges | 80 | Elite Four rematch 78–83, Red 88 |

This assumes that every trainer is fought, so a casual player is a few levels
lower. The S.S. Aqua's trainers, not counted, can add up to three.

**Battles.** 20 against each: five teams, the two of Phase 1.8.4 and the three of
the Johto model, four times each, with TMs, no items and no switching.

| Opponent | Player | Won | | Opponent | Player | Won |
|---|---:|---:|---|---|---:|---:|
| Lt. Surge | 67 | 18 | | Silver, Mt. Moon | 69 | 13 |
| Misty | 67 | 13 | | Silver, Indigo Plateau | 77 | 13 |
| Erika | 69 | 20 | | Will, rematch | 80 | 17 |
| Sabrina | 69 | 16 | | Koga, rematch | 80 | 19 |
| Janine | 74 | 19 | | Bruno, rematch | 80 | 18 |
| Brock | 76 | 18 | | Karen, rematch | 81 | 16 |
| Blaine | 77 | 15 | | Lance, rematch | 81 | 14 |
| Blue | 78 | 12 | | Red | 83 | 9 |

- **First gym right after the ship**, at level 65: Lt. Surge 17, Misty 10, Erika 18
  and Sabrina 8 of 20.
- **Erika stays easy**: five common types beat Grass, and moves cannot fix it.
- All 122 trainers of the routes, gyms and ship tested once lost, taking 6% of the
  party's HP on average.
- **At 25%** the model gives about 57 on arrival and 70 at the end, so Kanto is
  very hard for whoever chooses that setting.
- **Red** is the hardest battle of the game. He has the same six Pokémon, now with
  better moves and items.
- The phase also covers three trainers that the Johto model does not see: Officers
  Keith and Dirk, met at night, and Jaime.


### Phase 1.11.13.1: full parties and evolved Pokémon

Replaces the party sizes and levels of Phase 1.11.13. The project owner prefers
fuller parties and changes Pokémon along the way, so for Kanto the reference is a
player who takes turns with **nine** Pokémon.

**Johto.** Evolving 100 trainers' Pokémon gives more experience: the explorer is
two or three levels higher from Chuck on. Leaders and trainers went up with them.

| Leader | Ace | Player | Won, with TMs |
|---|---:|---:|---:|
| Chuck | 50 | 48 | 23 of 36 |
| Jasmine | 45 | 49 | 29 of 36 |
| Pryce | 54 | 54 | 26 of 36 |
| Clair | 60 | 61 | 21 of 36 |
| Will | 65 | 66 | 29 of 36 |
| Koga | 68 | 66 | 21 of 36 |
| Bruno | 68 | 67 | 32 of 36 |
| Karen | 68 | 67 | 28 of 36 |
| Lance | 69 | 68 | 24 of 36 |

**Kanto.** Trainers give 935,569 experience in all.

| Point | Taking turns with 9 | Always the same 6 | 12 | Next opponents |
|---|---:|---:|---:|---|
| Arrival in Vermilion | 68 | 68 | 68 | early routes 66–70 |
| After the early routes | 73 | 75 | 72 | Surge 72, Misty 71, Erika 75, Sabrina 73 |
| After those four gyms | 77 | 81 | 75 | intermediate routes 74–78 |
| After the intermediate routes | 82 | 88 | 79 | Janine 82 |
| After the advanced routes, 80–84 | 86 | 93 | 82 | Brock 87, Blaine 87 |
| After 16 badges | 87 | 95 | 83 | Blue 89, Elite Four rematch 86–91, Red 95 |

| Opponent | Won of 20 | | Opponent | Won of 20 |
|---|---:|---|---|---:|
| Lt. Surge | 18 | | Silver, Mt. Moon (73) | 14 |
| Misty | 13 | | Silver, Indigo Plateau (86) | 17 |
| Erika | 20 | | Will, rematch | 17 |
| Sabrina | 16 | | Koga, rematch | 20 |
| Janine | 19 | | Bruno, rematch | 18 |
| Brock | 19 | | Karen, rematch | 14 |
| Blaine | 18 | | Lance, rematch | 17 |
| Blue | 14 | | Red | 11 |

- **Always the same six Pokémon makes the end of Kanto easy:** that team is six
  to eight levels higher than the opponents were set for.
- The trainers of the routes, gyms and ship took 12–23% of the party's HP each,
  against 6% with one Pokémon, and lost all 122 battles.
- **Recovery moves** (Softboiled, Recover…) left the classes without the full AI,
  which use them at any HP and make battles drag. `regions.py` now reports them.


### Phase 1.11.14: the whole campaign

The slow suites on the release ROM: 161 suites, none failed. This test player uses
no TMs, items or switches, so it is weaker than the one of the tables above.

| Opponent | Player at 50% | Explorer 50% | Necessary 50% | Explorer 0% | Explorer 25% | Explorer 100% |
|---|---:|---:|---:|---:|---:|---:|
| Falkner | 16 | 9/12 | 0/6 | 2/6 | 3/6 | 6/6 |
| Bugsy | 24 | 8/12 | 1/6 | 1/6 | 2/6 | 6/6 |
| Whitney | 33 | 9/12 | 0/6 | 0/6 | 0/6 | 6/6 |
| Morty | 37 | 5/12 | 0/6 | 0/6 | 1/6 | 6/6 |
| Chuck | 48 | 5/12 | 0/6 | 0/6 | 2/6 | 6/6 |
| Jasmine | 49 | 8/12 | 0/6 | 0/6 | 2/6 | 6/6 |
| Pryce | 54 | 8/12 | 0/6 | 0/6 | 1/6 | 6/6 |
| Clair | 61 | 4/12 | 0/6 | 0/6 | 0/6 | 6/6 |
| Will | 66 | 11/12 | 0/6 | 0/6 | 0/6 | 6/6 |
| Koga | 66 | 8/12 | 0/6 | 0/6 | 1/6 | 6/6 |
| Bruno | 66 | 10/12 | 0/6 | 0/6 | 2/6 | 6/6 |
| Karen | 67 | 7/12 | 0/6 | 0/6 | 2/6 | 6/6 |
| Lance | 68 | 4/12 | 0/6 | 0/6 | 0/6 | 6/6 |

- **No spike for the explorer.** Clair and Lance are the hardest, as intended.
- **Skipping battles, or Party EXP at 0% or 25%, needs training.** The series is
  balanced for the explorer at 50%, so this profile does not meet the "no required
  grinding" goal.
- **At 100% every leader falls.** It is the setting for an easy game.
- Trainers before the League: 679 of 690 battles won, with 6–24% of the party's
  HP lost to each.
- **Every trainer was fought:** 504 trainers of the maps, each to the end, with no
  crash and no endless battle.
- **The review found three trainers left at their old levels**, because a script
  starts their battles: the Rocket of Route 24 (30), Kevin on Route 25 (38) and the
  Trainer House opponent (50). They were raised, and `t_johto_trainers` now fails
  if any trainer of the maps still has its 1.10.0 party.


## Save compatibility

**Fully backward compatible — validated.** Only trainer party data changed; no
WRAM or SRAM symbol moved, and no flag or identifier changed. Kanto leaders
already beaten in an existing save stay beaten, so for them the change has no
effect.
