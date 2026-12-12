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

## Save compatibility

**Fully backward compatible — validated.** Only trainer party data changed; no
WRAM or SRAM symbol moved, and no flag or identifier changed. Kanto leaders
already beaten in an existing save stay beaten, so for them the change has no
effect.
