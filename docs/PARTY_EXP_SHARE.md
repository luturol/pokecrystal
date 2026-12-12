# Party-wide experience (Phase 1.9.1)

Every Pokémon in the party now earns experience from each victory, not only
the ones that fought. This is a gameplay change of this fork, meant to reduce
grinding; it keeps the Generation II rules for the Pokémon that fight.

## Rules

When an opponent faints:

1. **Participants** (the Pokémon that were sent out against it and have not
   fainted) get their normal experience, exactly as in the original game:
   split between the participants, with the trade, trainer battle and Lucky
   Egg bonuses, and with stat experience.
2. **Exp. Share holders** get their normal Exp. Share experience, as in the
   original game (see "Exp. Share" below).
3. **Every other party Pokémon** that is conscious, is not an Egg and is
   below level 100 gets **60%** of what it would get if it had defeated the
   opponent alone. It gets no stat experience.

The shared experience comes in addition to the participants' experience and
never reduces it. A Pokémon gets either rule 1, rule 2 or rule 3, never two of
them (a participant that holds an Exp. Share gets rules 1 and 2, as in the
original game). Fainted Pokémon, Eggs, Pokémon in the PC and level 100
Pokémon get nothing. There is no experience in link battles or the Battle
Tower, as before.

Example, one participant, an opponent worth 1,000 experience:

| Party member | Experience |
|---|---:|
| Participant | 1,000 |
| Each of the five others | 600 |
| Total | 4,000 |

## Calculation order and rounding

For each opponent, with its base experience B and level L:

- Participant (n participants): `floor(B / n)` × L / 7, rounded down; then
  × 1.5 for a traded Pokémon, × 1.5 in a trainer battle, × 1.5 with a Lucky
  Egg, in that order, each step rounded down (`x + floor(x / 2)`). This is the
  original code, unchanged.
- Party share: the same calculation with n = 1 and the recipient's own bonuses
  (traded, trainer battle, Lucky Egg), then × `PARTY_EXP_SHARE_PERCENT` / 100,
  rounded down. So a traded Pokémon or a Lucky Egg holder keeps its bonus on
  the shared experience.
- Experience is capped at the level 100 value, as for any Pokémon.

The largest possible party share (a level 100 Chansey, base experience 255,
for a traded Pokémon with a Lucky Egg) is 3,642 → 5,463 → 8,194 → 4,916; all
intermediate values fit the game's 16- and 24-bit arithmetic.

## Configuration

`PARTY_EXP_SHARE_PERCENT` in `constants/battle_constants.asm` (default 60).
0 turns the party share off. A menu option to change it in game is planned for
Phase 1.9.2.

## Exp. Share

In Generation II the Exp. Share halves the experience of everyone: the
participants get one half (split between them) and the holders the other half
(split between them). That behavior is **unchanged**. Exp. Share holders do
not also get the party share, so nothing stacks.

As a consequence, a non-participant holding an Exp. Share gets less than it
would without it (half of the split amount instead of 60%), and it still
halves the participants' experience. Making the item useful again needs a
change of its original behavior, for example: holders get 100% of the sole
participant amount and participants are no longer halved; or the item boosts
the party share. That decision is left to the project owner and is not part
of this phase.

## Battle presentation

- Participants and Exp. Share holders still get their "gained N EXP. Points!"
  message and the experience bar animation.
- The party share shows one line per opponent, "Your other #MON also gained
  EXP!", instead of one message per Pokémon.
- A Pokémon that levels up from the party share shows the usual "grew to
  level N!" message and stats box, learns its level-up moves (with the usual
  prompt when it already knows four), and evolves after the battle.

The final presentation, with the setting to change the share, is Phase 1.9.2.

## Implementation

| File | Change |
|---|---|
| `constants/battle_constants.asm` | `PARTY_EXP_SHARE_PERCENT` |
| `engine/battle/core.asm` | After the original participant and Exp. Share passes, `GivePartyShareExperience` runs a third pass of `GiveExperiencePoints` in party-share mode (`wGivingExperienceToExpShareHolders` = 2, set to 3 once someone gains experience): no division between recipients, no stat experience, the amount scaled by the percentage, and no per-Pokémon message. The opponent's full base experience is read from its base data, since the Exp. Share pass may have halved it |
| `engine/battle/party_exp_share.asm` | `GetPartyShareRecipients` (own floating ROM section): the party slots that get the share |
| `data/text/battle.asm` | `BattleText_RestOfPartyGainedExp` |

No WRAM, SRAM or HRAM was added: the pass reuses the existing battle
variables. ROM: +118 bytes in the "Battle Core" bank (164 bytes left), 78
bytes in the new "Party Exp Share" section, and one text.

## Validation

`tools/qa/tests/t_party_exp.py` plays real battles in the emulator and compares
the experience of every party slot with values computed independently in
Python from the Generation II rules. All 15 checks pass:

| Case | Result (experience per slot) |
|---|---|
| One Pokémon in the party | 63 = expected |
| Six Pokémon: lead + five passive, one traded, one with a Lucky Egg | 56, 33, 50, 50, 33, 33 = expected |
| Fainted Pokémon, Egg and level 100 Pokémon | 0 each, the others as expected |
| Two participants | 27 each (split), the others 33 |
| Original Exp. Share holder | holder 17 (its share), participant 17 (halved), the other 21; no stacking |
| Traded level 2 Clefairy with a Lucky Egg | 75: two levels at once, learns Encore at level 4 |
| Four known moves, new move at level 8 | the replacement prompt runs, Sing replaces a move |
| Passive Pidgey one point from level 18 | reaches 18 and evolves into Pidgeotto after the battle |
| Level 99 Pokémon one point from level 100 | stops at the level 100 experience (1,000,000) |
| Level 100 Chansey (base 255), traded Lucky Egg holder | 3,642 participant, 4,916 passive, 2,185 normal passive |
| Trainer battle against two Pokémon (Route 6) | trainer bonus and one share per opponent: 3,827, 2,296, 3,443 |

The full regression suite (43 suites) passes, including loading, saving and
reloading battery saves made with v1.8.0.

## Save compatibility

**Fully backward compatible — validated.** No persistent structure, SRAM
offset, identifier or flag changed, and no WRAM symbol moved or was added.
Existing Pokémon keep their experience; the party share only applies to
battles fought with the new ROM.

## Known limitations

- The Exp. Share makes a non-participant gain less than without it (see
  above); its behavior is unchanged pending a decision.
- The share always applies; the in-game setting is Phase 1.9.2.
- Teams now level up faster than the experience model of Phase 1.8.4 assumed
  (it split the experience evenly over the team). Reviewing the progression
  with the party share is Phase 1.9.3.
- The party share message needs one button press per defeated opponent.
