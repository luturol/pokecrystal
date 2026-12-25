# Party-wide experience (Phases 1.9.1–1.9.3)

Every Pokémon in the party earns experience from each victory, not only the
ones that fought, and the Exp. Share gives its holder full experience. This is
a gameplay change of this fork, meant to reduce grinding; the Pokémon that
fight keep the Generation II rules.

## Rules

When an opponent faints:

1. **Participants** (the Pokémon sent out against it that have not fainted)
   get their normal experience, as in the original game: split between the
   participants, with the trade, trainer battle and Lucky Egg bonuses, and with
   stat experience. A participant holding an Exp. Share gets nothing more.
2. **Exp. Share holders** that did not take part get **100%** of what they
   would get as the only participant, whatever the Party EXP setting, even OFF.
3. **Every other party Pokémon** gets the **Party EXP** share of what it would
   get as the only participant: OFF, 25%, **50%** (default since Phase 1.11.13), 60% or 100%.

Rules 2 and 3 apply to conscious Pokémon that are not Eggs and are below level
100, give no stat experience, and come in addition to the participants'
experience, which they never reduce. Every Pokémon gets one reward only:
participant, holder or passive. Fainted Pokémon, Eggs, Pokémon in the PC and
level 100 Pokémon get nothing. There is no experience in link battles or the
Battle Tower, as before.

Example, one participant, an opponent worth 1,000 experience, Party EXP 60%:

| Party member | Experience |
|---|---:|
| Participant | 1,000 |
| Exp. Share holder (not fighting) | 1,000 |
| Each of the four others | 600 |
| Total | 4,400 |

## Calculation order and rounding

For each opponent, with its base experience B and level L:

- Participant (n participants): `floor(B / n)` × L / 7, rounded down; then
  × 1.5 for a traded Pokémon, × 1.5 in a trainer battle, × 1.5 with a Lucky
  Egg, in that order, each step rounded down (`x + floor(x / 2)`). This is the
  original calculation.
- Holder and passive share: the same calculation with n = 1 and the
  recipient's own bonuses, then × the share (100 for a holder, else the
  setting) / 100, rounded down. A traded Pokémon or a Lucky Egg holder keeps its
  bonus on the shared experience.
- Experience is capped at the level 100 value, as for any Pokémon.

The largest possible share (a level 100 Chansey, base experience 255, for a
traded Pokémon with a Lucky Egg at 100%) is 8,194; all intermediate values fit
the game's 16- and 24-bit arithmetic.

## Party EXP setting

**OPTION** menu, line **PARTY EXP**, under FRAME: ←/→ cycle through OFF,
×0.25, ×0.5, ×0.6 and ×1. The values are shown as multipliers because the
game's font has no "%" sign.

The setting is stored in `wPartyExpShareOption`, a byte of the options block
that was unused (`ds 2` after `wOptions2`) and is saved in `sOptions` with the
other options. Value 0 is the default, so saves made before the setting (where
the byte is 0) get it without any migration. It meant 60% in Phase 1.9.2,
25% from Phase 1.9.3 to 1.11.12, and means 50% since Phase 1.11.13 (see
[BALANCE.md](BALANCE.md#phase-11113-kanto-and-the-endgame)). The other values
keep their meaning: 1 OFF, 2 25%, 3 50%, 4 100%, 5 60%. The menu now writes 2
for 25% and 0 for 50%, and any unused value counts as 50%.

**Saves at 25%:** from Phase 1.9.3 to 1.11.12 the menu stored 25% as the default,
0, so a player who chose 25% on purpose looks the same as one who never opened
the menu. Both move to 50%; 25% can be chosen again. The SRAM layout and every
offset are unchanged.

To make room, the menu moved up one row (the top row was empty); the seven
original options kept their two-line layout, PARTY EXP takes one line under
FRAME, and CANCEL stays on the last line. Since Phase 1.10.1 FRAME takes one
line too, and TYPE TAGS is under PARTY EXP.

## Exp. Share

Phase 1.9.2 redesigned the held item. In Generation II it halved the
experience of everyone (participants got one half, holders the other), so with
the party share it would have made its holder gain less than without it. Now:

- a holder that did not fight gets 100% of its own reward, as described above;
- participants are no longer halved;
- holders do not also get the passive share, and a holder that fought gets its
  participant experience only;
- several holders each get their own reward;
- it works with Party EXP OFF.

Its description reads "Full EXP. without battling. (HOLD)". The victory music
still uses the wild-battle theme when an Exp. Share is held, as before.

## Battle presentation

- Participants get their "gained N EXP. Points!" message and the experience bar
  animation.
- Holders and passive Pokémon share one line per opponent, "Your other #MON
  also gained EXP!", shown only when at least one of them gained experience.
- A Pokémon that levels up from a share shows "grew to level N!" and its stats
  box, learns its level-up moves (with the usual prompt when it knows four), and
  evolves after the battle.

## Implementation

| File | Change |
|---|---|
| `constants/battle_constants.asm` | `PARTY_EXP_*` option values, `EXP_SHARE_HOLDER_PERCENT` (100) |
| `ram/wram.asm` | `wPartyExpShareOption` in the unused byte of the options block |
| `engine/battle/core.asm` | After the participant pass, `GivePartyShareExperience` runs a second pass of `GiveExperiencePoints` in party-share mode (`wGivingExperienceToExpShareHolders` = 2, then 3 once someone gains experience): no division between recipients, no stat experience, the amount scaled by the recipient's share, and no per-Pokémon message. The opponent's full base experience is read from its base data. The original Exp. Share halving and pass were removed |
| `engine/battle/party_exp_share.asm` | `GetPartyShareRecipients`, `GetPartyShareRateForCurMon`, `GetPartyExpSharePercent` (own floating section). Results are returned in `b`, since `farcall` does not keep `a` |
| `engine/menus/options_menu.asm` | `Options_PartyExp`, the new layout and cursor rows |
| `data/text/battle.asm`, `data/items/descriptions.asm` | The party line and the Exp. Share description |

Memory: no new WRAM, SRAM or HRAM; the option uses one reserved byte. ROM:
"Battle Core" 220 bytes free (56 more than after Phase 1.9.1), "Party Exp
Share" 142 bytes, the options menu bank (0x39) 1,277 bytes free.

## Validation

`tools/qa/tests/t_party_exp.py` plays real battles in the emulator and compares
the experience of every party slot, the stat experience and the party message
with values computed independently in Python. All 29 checks pass.

| Case | Result (experience per slot) |
|---|---|
| Every setting, with two holders, a traded and a Lucky Egg Pokémon (Totodile 6, lead 56) | OFF 56, 56, 0, 0, 56, 0 · 25% 56, 56, 21, 21, 56, 14 · 50% 56, 56, 42, 42, 56, 28 · 60% 56, 56, 50, 50, 56, 33 · 100% 56, 56, 84, 84, 56, 56 |
| Participating holder | participant experience only |
| Two participants (one a holder), holder in the back | split between the participants, 100% for the holder |
| OFF without holders | nothing shared, no party message |
| OFF with a fainted holder and a holder Egg | nothing for them, 100% for the healthy holder |
| One Pokémon; fainted, Egg and level 100 Pokémon | as expected, nothing for the last three |
| Traded level 2 Clefairy with a Lucky Egg | two levels at once, learns Encore |
| Four known moves, new move at level 8 | replacement prompt, Sing replaces a move |
| Pidgey one point from level 18 | evolves into Pidgeotto after the battle |
| Level 99 one point from level 100 | stops at the level 100 experience |
| Level 100 Chansey | 3,642 participant, 4,916 traded Lucky Egg at 60% |
| Trainer battle against two Pokémon | trainer bonus and one share per opponent |
| Stat experience | participants only, never holders or passive Pokémon |
| Options menu | layout and alignment, default ×0.5, value 3 from older saves shown and used as 50%, ←/→ cycle, cursor wraps from CANCEL |
| Persistence | the setting survives saving and restarting |

`t_saves` checks that saves made with v1.8.0 and with Phase 1.9.1 load with
the default setting, and the full regression suite (43 suites) passes.

## Save compatibility

**Fully backward compatible — validated.** No persistent structure, SRAM
offset, identifier or flag changed and no WRAM symbol moved; the setting lives
in a byte that was already saved and was 0. Existing Pokémon keep their
experience.

## Known limitations

- The share messages need one button press per defeated opponent.
- At 60% or 100%, teams end up well above the Kanto curve and the Elite Four
  rematch; the 25% default keeps the intended curve. See
  [BALANCE.md](BALANCE.md#phase-193-progression-with-the-party-share).
- The values are shown as multipliers (×0.6) because the font has no "%".
