# Shiny generation system

Phase 1.8 of this fork (requested as "Phase 1.6 — Enhanced Shiny Generation
System"; renumbered because Phase 1.6 is the Mew event in the
[roadmap](single_player_changes.md#roadmap)).

This is a gameplay enhancement of this fork, not a fix of an original bug.
It makes shiny Pokémon much more common, without changing how the game
decides that a Pokémon is shiny.


## Rates

| Acquisition | Shiny chance | Constant |
|---|---:|---|
| Wild Pokémon (grass, caves, water, fishing, Headbutt, Rock Smash, Bug-Catching Contest, swarms) and non-legendary static encounters | 10% | `SHINY_RATE_WILD` |
| Johto starters from Professor Elm | 14% | `SHINY_RATE_STARTER` |
| Static legendary encounters | 14% | `SHINY_RATE_LEGENDARY` |
| Roaming legendaries (Raikou, Entei) | 14% | `SHINY_RATE_LEGENDARY` |
| Pokémon and Eggs given by NPCs | 14% | `SHINY_RATE_GIFT` |
| Day-Care Eggs | 14% | `SHINY_RATE_BREEDING` |
| Odd Egg | 14% (its own table, unchanged) | — |
| Red Gyarados (`BATTLETYPE_FORCESHINY`) | 100% | — |

These are the final chances. They replace the original 1 in 8,192; they are
not a bonus added to it.


## How Generation II decides shininess

Nothing changed here. A Pokémon is shiny when its DVs are Defense 10,
Speed 10, Special 10, and Attack 2, 3, 6, 7, 10, 11, 14 or 15
(`CheckShininess` in [engine/gfx/color.asm](../engine/gfx/color.asm)). There
is no shiny flag: the palette, the battle sparkle, the stats screen star and
the printer all read the DVs. HP DV, gender, Hidden Power, Unown letter and
stats are still derived from the same DVs.

So the fork does not "make a Pokémon shiny" afterwards: when a Pokémon is
generated, it first decides whether it will be shiny, then picks DVs from
the shiny set or from the non-shiny set.


## Implementation

### Configuration

[constants/shiny_constants.asm](../constants/shiny_constants.asm) holds every
rate, counted out of `SHINY_RATE_RANGE` (250): 25 is 10%, 35 is 14%. To
change a rate, change its value (0 = never, 250 = always).

### Routines

[engine/pokemon/shiny.asm](../engine/pokemon/shiny.asm), in its own floating
ROM section "Shiny Generation" (about 140 bytes):

| Routine | Use |
|---|---|
| `RollShinyChance` | Input `b` = rate. Returns carry with probability rate / 250. |
| `GenerateDVsWithShinyRate` | One roll, then `GenerateShinyDVs` or `GenerateNonShinyDVs`. Output `bc` = DVs. |
| `GenerateShinyDVs` | Attack picked uniformly among the 8 shiny values, Defense/Speed/Special 10. |
| `GenerateNonShinyDVs` | Uniform random DVs, drawn again if they are shiny. |
| `RegenerateDVsKeepShininess` | New DVs of the same kind, for filters that reject DVs (Magikarp length). |
| `CheckShinyDVsBC` | Same test as `CheckShininess`, on `bc`. |
| `GenerateWildDVs`, `GenerateRoamingDVs`, `GenerateGiftDVs` | Pick the rate for the context, then call `GenerateDVsWithShinyRate`. |
| `GetWildShinyRate`, `GetGiftShinyRate` | Rate for a species in that context. |

[data/pokemon/legendary_shiny_species.asm](../data/pokemon/legendary_shiny_species.asm)
lists the species that use the legendary rate in wild battles.

### Exact probabilities

`RollShinyChance` reads a random byte and draws again while it is 250 or
more. The 250 accepted values are equally likely, so the chance is exactly
25/250 = 10% or 35/250 = 14%, with no 10.16% or 14.06% approximation. On
average a roll needs 256/250 ≈ 1.02 draws.

Non-shiny DVs are drawn from the 65,528 non-shiny combinations (out of
65,536) by drawing again when the result is shiny, so a natural shiny cannot
add to the configured chance and the non-shiny distribution is otherwise the
original uniform one.

The roll reads `hRandomAdd` rather than the value `Random` returns
(`hRandomSub`). The game's generator adds and subtracts the hardware divider
from these two bytes, so consecutive results depend on each other. Code that
runs just before the roll often accepts only some `hRandomSub` values (the
Day-Care step counter draws until it gets 150 or more), which skewed a roll
on `hRandomSub` to about 17.5% for Day-Care Eggs in testing. `hRandomAdd` is
not constrained by those checks. The game's random number generator itself
was not changed.

### One decision per Pokémon

| Path | File | What happens |
|---|---|---|
| Wild battle | `LoadEnemyMon`, [engine/battle/core.asm](../engine/battle/core.asm) | `.GenerateDVs` calls `GenerateWildDVs` once. |
| Magikarp length filters | same | Rejected DVs are replaced by `RegenerateDVsKeepShininess`, so the filters keep the rate. |
| Unown letter filter | same | Rejected DVs go back to `.GenerateDVs` (a new roll), as before; see limitations. |
| Red Gyarados | same | `BATTLETYPE_FORCESHINY` keeps its fixed shiny DVs and never rolls. |
| Roaming legendaries | same | DVs are generated with `GenerateRoamingDVs` on the first encounter and stored in the RoamMon struct. |
| Trainer Pokémon | same | Unchanged: DVs come from the trainer class. |
| Gift, party has room | `TryAddMonToParty`, [engine/pokemon/move_mon.asm](../engine/pokemon/move_mon.asm) | With no battle running, calls `GenerateGiftDVs`. |
| Gift, party full | `GivePoke` → `LoadEnemyMon` | Outside battle `LoadEnemyMon` now calls `GenerateGiftDVs`; it used to take leftover trainer DVs. |
| In-game trades | [engine/events/npc_trade.asm](../engine/events/npc_trade.asm) | Unchanged: the traded Pokémon's fixed DVs overwrite the generated ones. |
| Day-Care Egg | `DayCare_InitBreeding`, [engine/events/daycare.asm](../engine/events/daycare.asm) | One roll; see below. |
| Odd Egg | [engine/events/odd_egg.asm](../engine/events/odd_egg.asm) | Unchanged. |

A wild Pokémon never goes through the gift path, and a gift never goes
through the wild path, so there is no double roll. A wild Bulbasaur uses 10%,
and a starter-species gift would use the gift or starter rate.

### Acquisition paths

| Pokémon | Path | Rate |
|---|---|---:|
| Chikorita, Cyndaquil, Totodile (Elm) | `givepoke` | 14% (starter) |
| Eevee (Bill), Tyrogue (Kiyo), Dratini (Dragon Shrine), Shuckle (Mania), Spearow (Kenya), Kabuto/Omanyte (Cinnabar scientist), Game Corner prizes (Abra, Cubone, Wobbuffet, Pikachu, Porygon, Larvitar) | `givepoke`, `special GiveShuckle` | 14% (gift) |
| Togepi Egg (Violet City) | `giveegg` | 14% (gift) |
| Articuno, Zapdos, Moltres, Mewtwo, Mew, Suicune, Lugia, Ho-Oh, Celebi | `loadwildmon` | 14% (legendary) |
| Raikou, Entei | roaming | 14% (legendary) |
| Sudowoodo, Snorlax, Lapras, Electrode/Voltorb/Koffing/Geodude (Rocket base), Dude's Rattata | `loadwildmon` | 10% (wild) |
| Red Gyarados | `BATTLETYPE_FORCESHINY` | 100% |
| Every wild encounter table, fishing, Headbutt, Rock Smash, Contest, swarms | random encounter | 10% (wild) |
| Day-Care Eggs | `DayCare_InitBreeding` | 14% (breeding) |
| Odd Egg | `_GiveOddEgg` | 14% (fixed table) |
| In-game trades | `npc_trade` | unchanged (fixed DVs) |

### Static legendaries

The legendary scripts were not changed. Each encounter generates new DVs, as
in the original game, so a legendary that was fought and not caught (run
away or knocked out; this fork keeps them available) gets a new 14% roll on
the next encounter. Resetting before an encounter also gives a new roll.
There are no shiny locks.

### Roaming legendaries

Raikou and Entei keep their DVs in the RoamMon structs, which are saved with
the game. The original game generates them the first time a beast is met
(when its stored HP is 0) and keeps them while the HP is not 0.

Phase 1.7 of this fork keeps a knocked-out beast roaming by storing HP 0,
which made the next encounter generate new DVs: a shiny Raikou could come
back non-shiny. This phase stores the beast's full HP instead (it fits in
the one-byte HP field), so the DVs and the shininess stay the same for every
encounter until it is caught, also after saving. The beast still comes back
at full HP.

Beasts already met in an existing save keep their DVs. A beast that was
knocked out with an earlier build has HP 0 stored, so it gets its DVs (with
the 14% roll) at the next encounter, as it already would have.

### Day-Care Eggs

The original game generates the Egg (species, moves and DVs) when the two
Pokémon are left at the Day-Care, and again after each Egg is collected, and
stores it in the saved game. Defense and the low three bits of Special come
from a parent (the Ditto, or the parent of the opposite gender from the
mother); Attack, Speed and the high bit of Special are random.

The shiny roll is made there, once per Egg:

- **Shiny Egg (14%):** the Egg gets shiny DVs. This replaces the inherited
  Defense and Special for that Egg only: with inheritance they could not be
  10 unless the parent's were.
- **Non-shiny Egg (86%):** the original inheritance runs unchanged. If its
  random part happens to make the Egg shiny (only possible with a parent
  that has Defense 10 and Special 2 or 10), it runs again, so a shiny parent
  does not add to the 14%.

The Egg's DVs never change after that: collecting, storing, saving and
hatching copy them. Eggs already in the Day-Care, the party or a box keep
their DVs.

### Odd Egg

The Odd Egg table in [data/events/odd_eggs.asm](../data/events/odd_eggs.asm)
is unchanged: each species has a normal entry with fixed DVs and a shiny
entry, and the shiny entries add up to 14 of 100. The Odd Egg is built from
that table and never goes through the gift or breeding roll.


## Limitations kept from Generation II

- Only 8 of the 65,536 DV combinations are shiny, all with Defense, Speed
  and Special 10, so shiny Pokémon have fixed stats for those DVs.
- Gender comes from the Attack DV: species with a female ratio of 1/8 or
  less are never female when shiny, and a few gender ratios give shiny
  Pokémon only one gender.
- Hidden Power of a shiny Pokémon is always Grass or Dragon type, with a
  fixed power range.
- Shiny Unown can only be some letters. The Unown letter filter in
  `LoadEnemyMon` draws new DVs, and a new shiny roll, when the letter is not
  unlocked yet, so the shiny chance of wild Unown is 10% among the Unown that
  can appear, only while the unlocked letters include shiny ones.
- The HP DV is derived from the other DVs.


## Save compatibility

**Fully backward compatible — validated.**

- No WRAM or SRAM symbol moved (16,118 compared with the previous build). No
  flag, identifier or save field was added.
- Existing Pokémon, Eggs, Day-Care parents and roaming beasts keep their DVs:
  nothing regenerates DVs that already exist.
- Tested: a save made with the previous build (shiny and non-shiny party
  Pokémon, Day-Care with a stored Egg, an initialized Raikou, a knocked-out
  Entei) loads in the new ROM with identical DVs, Egg, HP and Day-Care data,
  and stays identical after saving and loading again.

## ROM and memory

- ROM: one new floating section, "Shiny Generation" (about 140 bytes), and a
  few bytes in `LoadEnemyMon`, `TryAddMonToParty` and `DayCare_InitBreeding`.
  No bank overflowed.
- WRAM, SRAM, HRAM: none added.


## Validation

### Method

The tests run the real ROM in the PyBoy emulator. The Pokémon is generated
by the game's own routine, and its DVs are read from RAM and checked with
the same rule as `CheckShininess`:

- From a wild battle state, a small routine placed in WRAM calls the
  generating routine (`LoadEnemyMon`, `TryAddMonToParty`,
  `DayCare_InitBreeding`, `_GiveOddEgg`) once per sample, with the battle
  type, species and Day-Care parents set for the context.
- Before each sample, `hRandomAdd` and `hRandomSub` are set from Python's
  `random.Random(seed)` and the call starts after a random delay of up to
  one full cycle of the hardware divider `rDIV`, so the samples cover the
  game's random number generator states. The seed is the last argument of
  the test script (1–19 per context, 99 for the previous build).
- The same contexts were also sampled on the previous build, to show the
  original rates.

The probability routine was also checked exhaustively: of the 256 byte
values, 250 are accepted, 25 of them give a shiny result at the wild rate and
35 at the 14% rates; each shiny Attack DV comes from exactly 32 of the 256
bytes; and 8 of the 65,536 DV pairs are rejected as shiny by the non-shiny
generator.

### Results

95% intervals are Wilson score intervals; z is the distance from the target
in standard errors.

| Context | Target | Sample | Shiny | Observed | 95% interval | z | Previous build |
|---|---:|---:|---:|---:|---|---:|---:|
| Wild Pidgey (grass) | 10% | 100,000 | 9,863 | 9.863% | 9.680–10.049% | −1.44 | 0.011% |
| Wild Bulbasaur (a starter species in the wild) | 10% | 100,000 | 10,102 | 10.102% | 9.917–10.290% | +1.08 | — |
| Fishing Magikarp (length filters) | 10% | 100,000 | 10,138 | 10.138% | 9.952–10.327% | +1.45 | — |
| Headbutt Aipom | 10% | 100,000 | 10,117 | 10.117% | 9.932–10.305% | +1.23 | — |
| Bug-Catching Contest Scyther | 10% | 100,000 | 9,979 | 9.979% | 9.795–10.166% | −0.22 | — |
| Static Snorlax (non-legendary) | 10% | 100,000 | 10,133 | 10.133% | 9.947–10.322% | +1.40 | — |
| Suicune (static legendary) | 14% | 100,000 | 14,080 | 14.080% | 13.866–14.297% | +0.73 | — |
| Ho-Oh | 14% | 100,000 | 13,971 | 13.971% | 13.758–14.187% | −0.26 | — |
| Mewtwo | 14% | 100,000 | 14,218 | 14.218% | 14.003–14.436% | +1.99 | — |
| Celebi | 14% | 100,000 | 14,044 | 14.044% | 13.830–14.261% | +0.40 | — |
| Raikou, first encounter (roaming) | 14% | 100,000 | 14,102 | 14.102% | 13.888–14.319% | +0.93 | 0.003% |
| Chikorita (starter) | 14% | 100,000 | 13,903 | 13.903% | 13.690–14.119% | −0.88 | — |
| Eevee gift, party has room | 14% | 100,000 | 14,097 | 14.097% | 13.883–14.314% | +0.88 | 0.010% |
| Eevee gift, party full (sent to the box) | 14% | 100,000 | 13,872 | 13.872% | 13.659–14.088% | −1.17 | — |
| Day-Care Egg, Ditto + Pidgey | 14% | 100,000 | 13,891 | 13.891% | 13.678–14.107% | −0.99 | 0.000% |
| Day-Care Egg, shiny Ditto + Pidgey | 14% | 100,000 | 14,081 | 14.081% | 13.867–14.298% | +0.74 | 1.874% |
| Day-Care Egg, shiny father + Pidgey mother | 14% | 100,000 | 13,905 | 13.905% | 13.692–14.121% | −0.87 | — |
| Odd Egg | 14% | 100,000 | 13,992 | 13.992% | 13.778–14.208% | −0.07 | 14.044% |
| Red Gyarados | 100% | 10,000 | 10,000 | 100% | 99.96–100% | — | — |

All 18 rate contexts are within their 95% interval except Mewtwo, which is
at its edge (z = +1.99); with 18 independent tests, about one is expected
outside. The shiny-parent rows show that a shiny parent no longer changes
the Egg's chance: it gave 1.874% before, against 0% for normal parents.
Shiny Attack DVs are spread evenly over the 8 shiny values (for example
1,220–1,305 each for wild Bulbasaur).

An earlier version of the roll used the byte returned by `Random`; with the
random start delay it gave 17.5% for Day-Care Eggs and 13.5% for Suicune.
This is why the roll reads `hRandomAdd` (see "Exact probabilities").

### Other checks

| Check | Result |
|---|---|
| Roaming persistence | A shiny Raikou kept DVs `EA AA` in battle, after being knocked out (HP stored as its max, 122), after saving and reloading, and at the next encounter. The previous build stored HP 0 and gave it new DVs (`67 FA`, not shiny) at the next encounter. |
| Save from the previous build | Party DVs (shiny and not), Day-Care parents, the stored Egg, both roaming beasts (initialized and knocked out) identical after loading in the new ROM, saving and loading again. |
| Hatching and Egg collection | Code review: `DayCare_GiveEgg` and the hatching code copy the DVs; nothing rewrites them. |
| Regression | Every earlier test suite of the fork run on the final build (see [UPSTREAM_BUG_AUDIT.md](UPSTREAM_BUG_AUDIT.md), phase 1.5.7). |

### Not validated in play

Shiny palettes, sparkle animation and the stats screen star were not changed
and were not looked at in a battle with a generated shiny Pokémon. Evolution,
PC storage and the Day-Care copy DVs as before and were not retested with a
shiny Pokémon. Rock Smash and swarms use the same `LoadEnemyMon` path as the
sampled contexts and were not sampled separately.


## Adding new content

| New content | What to do |
|---|---|
| Legendary or Mythical encounter (`loadwildmon`) | Add the species to `LegendaryShinySpecies`. |
| Guaranteed shiny encounter | Use `BATTLETYPE_FORCESHINY`, like the Red Gyarados. |
| Starter or gift Pokémon | `givepoke` / `giveegg` already use the gift rate. For another starter rate, extend `GetGiftShinyRate`. |
| Quest reward Pokémon | Same as a gift. |
| New wild encounter method | Generate the Pokémon with `LoadEnemyMon` in a wild battle: it uses the wild rate. |
| New special Egg with fixed DVs | Build it like the Odd Egg; do not also call the gift or breeding roll. |
| New rate | Add a `SHINY_RATE_*` constant and pass it in `b` to `GenerateDVsWithShinyRate`. |
