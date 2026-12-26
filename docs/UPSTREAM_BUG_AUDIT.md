# Upstream bug audit

This document tracks bugs inherited from Pokémon Crystal and the
[pret/pokecrystal](https://github.com/pret/pokecrystal) disassembly, and what
this fork did about each one.

The upstream descriptions live in [bugs_and_glitches.md](bugs_and_glitches.md),
which is kept unchanged as a reference: it describes the **original** behavior.
This file describes **this fork's** behavior. In the code, every fixed bug's
`; BUG:` comment was replaced by `; Fixed in this fork (<id>, see
docs/UPSTREAM_BUG_AUDIT.md)`.

- **Fork base (upstream revision):** pret/pokecrystal `96e5274b5`
  ("Document Buena's midnight radio sign-off glitch (#1275)").
- **Upstream reference consulted:** `docs/bugs_and_glitches.md` at that
  revision (the copy in this repository). Upstream issues and pull requests
  were not reviewed online during phase 1.5.1.

Status values: Pending investigation · Confirmed · Already fixed ·
Implemented — validated · Implemented — validation pending · Not applicable ·
Deferred · Blocked.


## Phase 1.5.1 — P0: engine stability and save integrity

### Summary

| ID | Bug | Applicability | Status | Validation | Remaining risk |
|---|---|---|---|---|---|
| P0-001 | Saves corrupted by mid-save shutoff | Present (by design of the SRAM layout) | Blocked: needs an SRAM layout change | Recovery paths tested | PC box not covered by the backup |
| P0-002 | `ScriptCall` overflows `wScriptStack` | Present | Implemented — validated | Reproduced before, fixed after | Script nesting deeper than 5 silently skips the call |
| P0-003 | `LoadSpriteGFX` does not limit `UsedSprites` | Present | Implemented — validated | Reproduced before, fixed after | None known |
| P0-004 | `ReadObjectEvents` overflows into `wObjectMasks` | Present | Implemented — validated | Reproduced before, fixed after | None known |
| P0-005 | A save keeps the script addresses of the map it was made in | Present | Implemented — validated (Phase 1.12.1) | Reset or freeze before, fixed after | Fixes loading saves of other versions |
| P0-005 | `TryObjectEvent` arbitrary code execution | Present | Implemented — validated | Crash before, safe after | None known |
| P0-006 | `ChooseWildEncounter` does not validate species | Present | Implemented — validated | Glitch battles before, none after | None known |
| P0-007 | Surfing across a map connection does not load the map | Present (Goldenrod City → Route 34) | Implemented — validated | Reproduced before, fixed after | Surf now starts at walking speed |
| P0-008 | `LoadMetatiles` wraps past 128 blocks | Present (latent) | Implemented — validated (no regression) | 16 maps identical; > 128 not exercised | No tileset uses more than 128 yet |
| P0-009a | `ClearWRAM` only clears bank 1 | Present | Implemented — validated | Reproduced before, fixed after | None known |
| P0-009b | `BattleAnimCmd_ClearObjs` clears 6⅔ objects | Present | Implemented — validated | Reproduced before, fixed after | None known |
| P0-009c | Max HP below 4 freezes the game on switch | Present | Implemented — validated | Freeze before, fixed after | None known |
| P0-009d | Dude's tutorial may crash with a full party and box | Present (not reachable in normal play) | Implemented — validation pending | Scenario could not be driven in the test harness | Low |
| P0-009e | Experience underflow at level 1 (Medium-Slow) | Present | Implemented — validated | Reproduced before, fixed after | None known |
| P0-009f | Unused `phonecall` script command may crash | Present but unreachable (no script uses it) | Deferred | — | Fix before using `phonecall` |

**Save compatibility of the phase: fully backward compatible — validated.**
No WRAM, SRAM or HRAM symbol moved (16,118 symbols compared between the
builds before and after). A battery save made with the previous release loads
in the new ROM with party, money and quest flags intact, and still loads after
saving again with the new ROM.

**ROM impact:** +27 bytes (407,684 → 407,657 bytes free). No WRAM or SRAM
change.

**How it was validated:** each fix was tested in the PyBoy emulator on two
ROMs built from the same tree, the release before this phase ("before") and
this phase ("after"), so each bug was first reproduced and then shown fixed.
Tests used RAM setup, direct calls into the routine (CPU registers and a
hooked return address), hooks between two routines, and, for invalid data,
patched copies of the ROM that were never used for anything else.


### P0-001 — Saves corrupted by mid-save shutoff

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#saves-corrupted-by-mid-save-shutoff-are-not-handled).
  Upstream says it has no simple fix and would need redesigning the box save.
- **Files / symbols:** `engine/menus/save.asm` (`_SaveGameData`,
  `TryLoadSaveFile`, `VerifyChecksum`, `VerifyBackupChecksum`).
- **How saving works:** the game writes the primary copy (options, player,
  Pokémon) in SRAM bank 1, then the **current PC box** (`sBox`, not covered by
  any checksum), then the primary checksum, then a backup copy in SRAM bank 0
  (without the box). On load, a bad primary checksum falls back to the
  backup and rewrites the primary from it; if both are bad, the game shows
  "The save file is corrupted".
- **Root cause:** the current box is written between the primary data and its
  checksum, and has no backup. If power is cut after the box is written but
  before the primary checksum, the game loads the previous save from the
  backup while the box already holds the new state. That is the
  duplication/loss upstream describes. The other 13 boxes live in other SRAM
  banks and are written when the player changes box, also without backup.
- **Why it is blocked:** a real fix needs the box covered by the backup. The
  backup region in SRAM bank 0 has about 390 free bytes and a box needs
  about 1,100, so it would mean moving SRAM data, which the project's save
  compatibility policy does not allow without approval. A versioned migration
  (detect the old layout on load and move the data) is possible but needs
  approval.
- **What was validated (copies of saves only):**
  - Normal save and reload: data intact.
  - Primary corrupted (one byte flipped in bank 1): the game loads the backup,
    with the same party, and repairs the primary.
  - Backup corrupted: the game loads the primary.
  - Both corrupted: the game shows the corrupted-file message and does not
    crash.
  - Power cut at every frame around the save (frames 318–335 after the first
    confirmation; SRAM is written between frames 323 and 330): the game always
    loads a consistent save, the previous one up to frame 323 and the new one
    from frame 324. The emulator cannot cut power in the middle of a frame,
    so a half-written primary block is covered by the "primary corrupted" test.
- **Remaining risk:** PC box changes and the 7-frame write window, as above.


### P0-002 — `ScriptCall` can overflow `wScriptStack`

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#scriptcall-can-overflow-wscriptstack-and-crash).
- **Files / symbols:** `engine/overworld/scripting.asm` `ScriptCall`;
  `wScriptStack` (`ds 3 * 5`), `wScriptStackSize`.
- **Root cause:** `ScriptCall` pushed the return position without checking
  the depth, so a sixth nested `scall`, `callstd` or `farscall` wrote past
  `wScriptStack`.
- **Correction:** upstream's: return without calling when 5 entries are
  already on the stack. Same as upstream.
- **Validation:** direct call with the stack full. Before: the depth went to 6
  and the 3 bytes after `wScriptStack` were overwritten. After: depth stays 5,
  those bytes are untouched. With room on the stack, the call still pushes the
  return position and jumps (same in both ROMs). All map script tests of the
  earlier phases still pass.
- **Limit for new content:** at most 5 nested script calls. A deeper call is
  skipped instead of crashing, which would show up as missing behavior.


### P0-003 — `LoadSpriteGFX` does not limit `UsedSprites`

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#loadspritegfx-does-not-limit-the-capacity-of-usedsprites).
- **Files / symbols:** `engine/overworld/overworld.asm` `LoadSpriteGFX`;
  `wUsedSprites` (`SPRITE_GFX_LIST_CAPACITY` = 32 entries).
- **Root cause:** `GetSprite` clobbers `b`, the loop counter, so the loop
  only stopped at a 0 entry.
- **Correction:** save and restore `bc` around `GetSprite`. Same as upstream.
- **Validation:** direct call with all 32 entries used and no terminator.
  Before: it wrote past `wUsedSprites`. After: it stops at 32. Sprites of all
  tested maps still load (screenshots of every phase).


### P0-004 — `ReadObjectEvents` overflows into `wObjectMasks`

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#readobjectevents-overflows-into-wobjectmasks).
- **Files / symbols:** `home/map.asm` `ReadObjectEvents`; `wMapObjects`
  (16 slots, slot 0 is the player), `wObjectMasks`;
  `macros/scripts/maps.asm` `def_object_events`;
  `constants/map_object_constants.asm` `MAX_OBJECT_EVENTS` (new).
- **Root cause:** the routine cleared `NUM_OBJECTS - count` slots after the
  map's objects, but only `NUM_OBJECTS - 1 - count` exist, so one slot past
  the end of `wMapObjects` was written: bytes 1 and 2 of `wObjectMasks`.
  `LoadObjectMasks` rewrites the masks right afterwards during a normal map
  load, which is why it had no visible effect.
- **Correction:** upstream's (`NUM_OBJECTS - 1`, and skip when negative),
  plus a compile-time check: the `def_object_events` assertion inherited from
  upstream allowed 16 `object_event`s, which would overflow; it now allows
  `MAX_OBJECT_EVENTS` = 15. Every map builds (the largest, Goldenrod City,
  has 15).
- **Validation:** hooks on `ReadObjectEvents` and `LoadObjectMasks` with the
  masks pre-filled. Before: `wObjectMasks[1..2]` became `00 FF`. After:
  untouched.
- **Limit for new content:** 15 `object_event`s per map (checked at build
  time).

### P0-005 — A save keeps the script addresses of its map

A battery save holds `wMapObjects`, the people of the current map, and in it the
address of each one's script. Continuing a game reads the map's scripts, warps and
signs again, but not its people (`LoadMapAttributes_SkipObjects`), so that they
stay where they were. In the original game that is safe, because the ROM never
changes. In a fork that updates its ROM, a script can move, and talking to someone,
or being seen by a trainer, **before leaving the map the save was made in** runs
whatever is at the old address.

- **Affected:** every version up to 1.11.0, whenever scripts of that map's bank
  moved between the two. From 1.10.0 to 1.11.0: Routes 26, 30 and 32, Vermilion
  City, Olivine, Pewter and Vermilion Gyms, among others. The game resets or
  freezes; the battery save is not damaged.
- **Fix:** `RefreshMapObjectScripts` (home/map.asm) reads again what never changes
  while playing: palette and type, sight range, script and event flag. Position,
  movement and visibility stay as saved.
- **Missed until now** because `t_saves` left the map before doing anything.
  `t_save_scripts` saves in ten maps with the previous release, loads the save in
  the new ROM and talks to someone at once.

### P0-005 — `TryObjectEvent` arbitrary code execution

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#tryobjectevent-arbitrary-code-execution).
- **Files / symbols:** `engine/overworld/events.asm` `TryObjectEvent`.
- **Root cause:** for an unknown object type, the routine returned with `bc`
  still pushed, so `ret` jumped to that value.
- **Correction:** `pop bc` before checking the result. Same as upstream.
- **Validation:** an NPC's type changed to an invalid value in RAM, then
  talked to. Before: the game crashed. After: nothing happens and the player
  can keep walking. Every NPC, item ball and trainer of the earlier phases'
  tests still works.


### P0-006 — `ChooseWildEncounter` does not validate the species

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#choosewildencounter-doesnt-really-validate-the-wild-pokémon-species).
- **Files / symbols:** `engine/overworld/wildmons.asm` `ChooseWildEncounter`,
  `ValidateTempWildMonSpecies`.
- **Root cause:** the level was passed to the validation instead of the
  species.
- **Correction:** pass the species. Same as upstream.
- **Validation:** a copy of each ROM with species 0 in every Route 32 slot.
  Before: 198 battles against a "species 0" glitch Pokémon in 1,500 steps.
  After: no battle. On the real ROM, encounter species, levels and rates are
  unchanged (all encounter tests of the earlier phases pass).
- **Rule for new content:** wild species must be 1–251.


### P0-007 — Surfing across a map connection does not load the map

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#surfing-directly-across-a-map-connection-does-not-load-the-new-map).
- **Files / symbols:** `engine/events/overworld.asm` `UsedSurfScript`;
  `engine/overworld/player_object.asm` `SurfStartStep`.
- **Root cause:** the first step into the water was a scripted movement,
  which does not check for map connections.
- **Correction:** upstream's: the first step is made with auto input, like a
  normal step. As upstream notes, the player now enters the water at walking
  speed instead of with a slow step.
- **Where it happens in this ROM:** a search over every connection found two
  spots, Goldenrod City (12,35) and (13,35), where the water belongs to
  Route 34.
- **Validation:** Surf from Goldenrod (12,35). Before: the game stayed on the
  Goldenrod map with coordinates past its edge. After: Route 34 loads. Surf
  elsewhere, the Cerulean Cave entrance and the Seafoam current still work.


### P0-008 — `LoadMetatiles` wraps around past 128 blocks

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#loadmetatiles-wraps-around-past-128-blocks).
- **Files / symbols:** `home/map.asm` `LoadMetatiles`.
- **Root cause:** the block index was doubled in 8 bits before widening.
- **Correction:** compute the offset in 16 bits. Same as upstream.
- **Validation:** the screen tilemap of 16 maps (towns, routes, caves,
  Seafoam, Cerulean Cave, Tin Tower, Whirl Islands, Ice Path, interiors) is
  identical byte for byte between the two ROMs. No tileset has more than 128
  metatiles yet (cave: 87, Kanto: 128), so the > 128 case was not exercised.
- **Limit for new content:** up to 256 metatiles per tileset. Collision and
  rendering for blocks 128–255 should be checked when the first such tileset
  is added.


### P0-009a — `ClearWRAM` only clears WRAM bank 1

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#clearwram-only-clears-wram-bank-1).
- **Files / symbols:** `home/init.asm` `ClearWRAM`.
- **Root cause:** inverted loop condition.
- **Correction:** same as upstream. It only runs in `Init` (power-on and soft
  reset), with the screen off. The CPU stack is in WRAM0, not in the banks
  being cleared, and nothing in banks 2–7 (pic animations, Battle Tower, news,
  video, scratch, window stack) needs to survive a reset.
- **Validation:** banks 2–7 filled with `AB`, then a soft reset. Before: the
  values stayed. After: zero. The game boots and loads saves normally.


### P0-009b — `BattleAnimCmd_ClearObjs` only clears 6⅔ objects

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#battleanimcmd_clearobjs-only-clears-the-first-6-objects).
- **Files / symbols:** `engine/battle_anims/anim_commands.asm`.
- **Correction:** clear `NUM_BATTLE_ANIM_STRUCTS * BATTLEANIMSTRUCT_LENGTH`
  bytes. Same as upstream.
- **Validation:** direct call with every animation object filled. Before: 80
  of 240 bytes stayed set. After: all cleared. Battles of every earlier test
  still work.


### P0-009c — Max HP below 4 freezes the game when switching

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#switching-out-or-switching-against-a-pokémon-with-max-hp-below-4-freezes-the-game).
- **Files / symbols:** `engine/battle/core.asm` `SendOutMonText`,
  `WithdrawMonText`.
- **Root cause:** max HP was divided by 4 to fit a byte, giving 0 for max HP
  below 4, and `Divide` loops forever on 0.
- **Correction:** upstream's: multiply by 100 and only shift while the max HP
  does not fit a byte.
- **Validation:** wild battle, enemy max HP set to 3, then a switch. Before:
  the game froze. After: the switch completes and the battle continues.


### P0-009d — The Dude's catching tutorial may crash

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#the-dudes-catching-tutorial-may-crash-if-his-poké-ball-cant-be-used).
- **Files / symbols:** `engine/items/item_effects.asm` `PokeBallEffect`.
- **Correction:** the tutorial's ball skips the "box full" check. Same as
  upstream.
- **Applicability:** only with a full party **and** a full PC box when the
  first tutorial plays, early in the game. The repeatable tutorial on Route 29
  already refuses when the box is full.
- **Validation pending:** the test harness could not drive the tutorial
  dialogue in this scenario. Manual test: give the player 6 Pokémon and a full
  box before the first Route 29 tutorial, then watch the Dude's catch.


### P0-009e — Experience underflow at level 1 (Medium-Slow)

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#experience-underflow-for-level-1-pokémon-with-medium-slow-growth-rate).
- **Files / symbols:** `engine/pokemon/experience.asm` `CalcExpAtLevel`.
- **Correction:** level 1 always means 0 experience. Same as upstream.
- **Validation:** catching a level 1 Mareep (Medium-Slow). Before: 16,777,162
  experience points. After: 0.


### P0-009f — The unused `phonecall` script command may crash

- **Upstream:** [bugs_and_glitches.md](bugs_and_glitches.md#the-unused-phonecall-script-command-may-crash).
- **Applicability:** no script in this ROM uses `phonecall`.
- **Status:** deferred. Apply the upstream fix in `engine/phone/phone.asm`
  before adding the first script that uses it, and test that script.


## Phases 1.5.2–1.5.4 — P1: capture, battle and progression

### Summary

| ID | Subphase | Bug | Applicability | Status | Validation | Save compatibility |
|---|---|---|---|---|---|---|
| P1-CAP-001 | 1.5.2 | Moon Ball does not boost catch rate | Present | Implemented — validated | ×1 → ×4 for Nidorina, Nidorino, Clefairy, Jigglypuff; Pidgey ×1 | Compatible |
| P1-CAP-002 | 1.5.2 | Love Ball boosts the wrong gender | Present | Implemented — validated | Opposite gender ×8, same gender ×1 (was reversed) | Compatible |
| P1-CAP-003 | 1.5.2 | Fast Ball only boosts three Pokémon | Present | Implemented — validated | All 23 flee-list species, including Raikou and Entei | Compatible |
| P1-CAP-004 | 1.5.2 | Heavy Ball uses the wrong weight for three Pokémon | Present | Implemented — validated | Kadabra, Tauros, Sunflora fixed (Sunflora froze the game) | Compatible |
| P1-CAP-005 | 1.5.2 | BRN/PSN/PAR do not affect catch rate | Present | Implemented — validated | +5 for each (SLP/FRZ +10 unchanged) | Compatible |
| P1-CAP-006 | 1.5.2 | Catch rate breaks above 341 max HP | Present | Implemented — validated (goes further than upstream) | 342 froze before; 682–999 now consistent | Compatible |
| P1-CAP-007 | 1.5.2 | Catching a Transformed Pokémon gives a Ditto | Present | Implemented — validated | A transformed Mew is caught as Mew with its own moves | Compatible |
| P1-CAP-008a | 1.5.2 | `HELD_CATCH_CHANCE` has no effect | Not applicable (no item uses it) | Not applicable | — | — |
| P1-CAP-008b | 1.5.2 | Park Ball animation outside the Contest | Present, cosmetic | Implemented in 1.5.6 — validation pending | Code review; the fork never gives Park Balls outside the Contest | Compatible |
| P1-BAT-001 | 1.5.3 | Dragon Scale, not Dragon Fang, boosts Dragon moves | Present | Implemented — validated | Fang ≈ ×1.1, Scale ≈ ×1.0 (was reversed) | Compatible |
| P1-BAT-002 | 1.5.3 | Belly Drum raises Attack with under 50% HP | Present | Implemented — validated | Below half: Attack unchanged (was +2 stages) | Compatible |
| P1-BAT-003 | 1.5.3 | Light Ball / Thick Club stat wraps above 1024 | Present | Implemented — validated | Doubled stat capped at 999 | Compatible |
| P1-BAT-004 | 1.5.3 | Reflect / Light Screen wrap in link battles | Present (link battles) | Implemented — validated | 300 vs 1200 keeps its ratio (Defense became 44 before) | Compatible; link sync, see below |
| P1-BAT-005 | 1.5.3 | Berserk Gene confusion lasts 256 turns | Present | Implemented — validated | 2–5 turns (was 0 = 256, or the previous count) | Compatible |
| P1-BAT-006 | 1.5.3 | Return / Frustration deal no damage at extremes | Present | Implemented — validated | Minimum power 1 at 0–2 and 253–255 | Compatible |
| P1-BAT-007 | 1.5.3 | 100% secondary effects fail 1 time in 256 | Present | Implemented — validated | Forced RNG 255: failed before, works now; 30% unchanged | Compatible |
| P1-BAT-008 | 1.5.3 | PRZ/BRN stat drops missing on switched-in Pokémon | Present | Implemented — validated | Speed ÷4 (PAR), Attack ÷2 (BRN) on switch-in | Compatible |
| P1-BAT-009 | 1.5.3 | King's Rock lets Hyper Beam skip its recharge ([#1270](https://github.com/pret/pokecrystal/issues/1270)) | Present | Implemented — validated | Moving second: recharge cleared 37/400 before, 0 now | Compatible |
| P1-BAT-010 | 1.5.3 | No Spikes damage on manual switches in the Battle Tower ([#1201](https://github.com/pret/pokecrystal/issues/1201)) | Present (per upstream) | Deferred | — | — |
| P1-BAT-011 | 1.5.3 | Spite overwrites Mimic's PP and PP Ups ([#1175](https://github.com/pret/pokecrystal/issues/1175)) | Present | Implemented — validated | Mimic's stored PP byte kept (was overwritten) | Compatible |
| P1-PRO-001 | 1.5.4 | Daisy's grooming may fail | Present (worse than documented) | Implemented — validated | Roll $FF read past the table (+48) before; +3 now | Compatible |
| P1-PRO-002 | 1.5.4 | Day-Care loses experience | Present | Implemented — validated | 5,960 exp kept (was reset to 5,460) | Compatible |
| P1-PRO-003 | 1.5.4 | Evolution-item ABLE/NOT ABLE reads 3 entries; `EVOLVE_STAT` breaks it | Present, latent | Implemented — validated (no regression) | Current data showed no wrong case; fix is preventive | Compatible |
| P1-PRO-004 | 1.5.4 | Clair can give TM24 twice | Present | Implemented — validated | TM scene cancelled when re-entering the den | Compatible |
| P1-PRO-005 | 1.5.4 | Ownership checks ignore the Day-Care | Present | Implemented — validated | Raikou in the Day-Care now counts for the Rainbow Wing | Compatible |
| P1-PRO-006 | 1.5.4 | OT names compared on 5 letters only | Present | Implemented — validated | "RAFAEX" no longer matches "RAFAEL" | Compatible |
| P1-PRO-007 | 1.5.4 | Fan Club speech flag never set with a full bag ([#1194](https://github.com/pret/pokecrystal/issues/1194)) | Present | Implemented — validated | Speech not repeated; Rare Candy given later | Compatible |
| P1-PRO-008 | 1.5.4 | Friendship audit | Audit | Validated, no new defect | All 7 friendship evolutions, Soothe Bell, haircuts, friendship screen | — |

**Save compatibility of the phase: fully backward compatible — validated.** No
WRAM, SRAM or HRAM symbol moved (16,118 symbols compared with the P0 build).
Battery saves made with the release before P0 and with the P0 release load in
the new ROM with party, money and flags intact, and still load after saving
again. No item, move, map or event flag identifier changed.

**Link Cable compatibility:** the battle fixes (P1-BAT-001 to 009 and 011)
change calculations that both Game Boys run during a link battle, so a link
battle against an unmodified Gold, Silver or Crystal can desync. Two copies of
this ROM stay in sync. The project owner chose this trade-off ("fix
everywhere"). Trades and the capture and progression fixes are not affected.

**ROM impact:** +156 bytes (407,657 → 407,501 bytes free). No RAM change.

**Commits:** the seven P1-CAP fixes were already in the working tree when the
P0 commit (`f9fe6bd`) was made, so they are part of that commit; the HP loop of
P1-CAP-006 and phases 1.5.3–1.5.4 are in the following commit.

**How it was validated:** as for P0, each fix was compared on the build before
and after it, in PyBoy. Capture used the catch rate computed by
`PokeBallEffect` (read with a hook at `.skip_hp_calc`), so no random captures
were needed. Battle and progression fixes were called directly with prepared
registers and RAM, with the RNG forced where needed (link-mode random list for
P1-BAT-007, a hook after `Random` for P1-PRO-001). The call harness captures
registers and RAM at the instant the routine returns; the P0 tests that used an
earlier version of the harness were rerun this way with the same conclusions.


### Notes per bug

- **P1-CAP-001** (`MoonBallMultiplier`): read the item of the first evolution
  entry and compare it with `MOON_STONE`. Every Moon Stone evolver has it as
  its first entry, including after this fork's evolution changes.
- **P1-CAP-003** (`FastBallMultiplier`): keep scanning a list on a mismatch.
  Eligible: the `SometimesFleeMons`, `OftenFleeMons` and `AlwaysFleeMons`
  lists, ×4. The Gen 2 rule is kept (no Speed-based check).
- **P1-CAP-004** (`HeavyBall_GetDexEntryBank`): `dec a` before picking the
  Pokédex bank. Before, Sunflora's lookup froze the game in testing.
- **P1-CAP-006** (`PokeBallEffect`): upstream halves once more when 3 × max HP
  still needs two bytes, which only covers max HP up to 681; this fork keeps
  halving in a loop, which covers every value up to 999.
- **P1-CAP-007** (`PokeBallEffect`): skip the Ditto substitution; the original
  species and DVs (saved by Transform) are used. Important for this fork's Mew
  event, since Mew learns Transform.
- **P1-BAT-004** (`TruncateHL_BC`): Crystal already truncated correctly in
  single-player; the fix removes the link-battle exception.
- **P1-BAT-009** (`BattleCommand_HeldFlinch`): no upstream fix exists. King's
  Rock now uses `CheckOpponentWentFirst`, like flinching moves, so it no longer
  clears the target's recharge when the holder moved second.
- **P1-BAT-010**: the only fix is a community patch on the issue, unconfirmed
  upstream, that reorders the turn flow; the Battle Tower could not be tested
  reliably. Deferred.
- **P1-BAT-011** (`BattleCommand_Spite`): no upstream fix exists. When the
  target slot holds a move copied by Mimic (the party or wild data still has
  `MIMIC` there and the Spited move is not Mimic), the PP drop stays in battle
  data only.
- **P1-PRO-003** (`PlacePartyMonEvoStoneCompatibility`): read
  `STRING_BUFFER_LENGTH` bytes (6 entries) and skip the fourth byte of
  `EVOLVE_STAT`.
- **P1-PRO-005** (`CheckOwnMonAnywhere`): upstream marks it as possibly
  intentional. Applied because "owned" is the intended condition for the
  Rainbow Wing, and a beast left in the Day-Care should not block Ho-Oh. The
  party size is reloaded after the two Day-Care checks (the upstream diff
  reuses register `a`, which those calls change).
- **P1-PRO-007**: rewards given by `verbosegiveitem` without a check before
  setting their flag were audited: all 14 are key items or HMs. HMs have their
  own slots and the game has 22 key items for 25 key item slots, so none of
  those rewards can be lost to a full bag. The side quests of this fork check
  the result before setting their flag.

Other battle bugs in [bugs_and_glitches.md](bugs_and_glitches.md) (Metal
Powder, Perish Song and Spikes leaving 0 HP, Substitute and Defense drops,
Pursuit and status, Beat Up and King's Rock, confusion damage boosted by items,
Glacier Badge, AI items) were not part of this phase and remain as in the
original game.


## Phase 1.5.5 — P2: trainer AI

The AI only chooses among the moves and items a trainer already has. These
fixes make the existing rules work as written; no rule was added, no trainer
team, item or level changed, and the AI gets no information the original AI
did not have.

| ID | Bug | Applicability | Status | Validation (before → after) | Save compatibility |
|---|---|---|---|---|---|
| P2-AI-001 | Smart AI does not encourage Sunny Day with Solar Beam, Flame Wheel or Moonlight | Present | Implemented — validated | Sunny Day + Solar Beam: always discouraged (score 23) → encouraged half the time (19/20), like Sunny Day + Flamethrower | Compatible |
| P2-AI-002 | AI does not discourage Nightmare against any status | Present | Implemented — validated | Nightmare against a paralyzed player: not discouraged (20) → discouraged (30); asleep unchanged (20) | Compatible |
| P2-AI-003 | AI does not discourage Future Sight while it is pending | Present | Implemented — validated | Future Sight with 3 turns left: 20 → 30 | Compatible |
| P2-AI-004 | Trainer healing items: base reward read as an item; Full Heal/Full Restore do not cure confusion, Nightmare, or burn/paralysis stat drops | Present (4 bugs) | Implemented — validated | Item loop no longer reaches `wEnemyTrainerBaseReward`; after Full Heal confusion and Nightmare are cleared and Speed goes back from 2 to 10 | Compatible |
| P2-AI-005 | `CheckTypeMatchup` ignores the attacking type the AI passes | Present | Implemented — validated | Fire against Grass while the current move is Normal: neutral (10) → super effective (20) | Compatible |
| P2-AI-006 | Smart AI: Mean Look checks its own poison; Conversion2 discouraged after the first turn | Present (2 bugs) | Implemented — validated | Mean Look encouraged when the enemy is badly poisoned → when the player is; Conversion2 discouraged after the player used Ember against a Grass enemy → encouraged half the time | Compatible |
| P2-AI-007 | Stat modification moves | Audited, no upstream defect | Not applicable | — | — |
| P2-AI-008 | Cautious AI stops checking moves after one roll | Present | Implemented — validated | With two residual moves, the second one is now also checked (pattern 20/21 appears) | Compatible |
| P2-AI-009 | Switching decisions | Present through P2-AI-005 | Implemented — validated | `engine/battle/ai/switch.asm` passes the move or Pokémon type in `a`, which `CheckTypeMatchup` now uses | Compatible |
| P2-AI-010a | Wild Pokémon can always Teleport | Present | Implemented — validated | Level 5 against level 100: fled 40/40 → 31/40 (expected ~76%) | Compatible |
| P2-AI-010b | `RIVAL2` has lower DVs than `RIVAL1` | Present | Implemented — validated (Phase 1.11.13) | 9/8/8/8 → 13/13/13/13, with Silver's Kanto teams rebuilt for the player's level | Compatible |

### Notes

- **P2-AI-004:** the confusion cure moved from `EnemyUsedFullRestore` into
  `AI_HealStatus`, so Full Heal and Full Restore behave the same.
  `AI_HealStatus` calls `CalcEnemyStats`, like the player's Full Heal.
- **P2-AI-005:** `BattleCheckTypeMatchup` now loads the current move's type
  before falling through, so its callers behave as before. `AI_Smart_Encore`
  used `predef CheckTypeMatchup`, which overwrites `a`; it now calls the new
  `AI_CheckEnemyMoveStructVsEnemyTypes`, which loads the type itself.
- **Validation:** each routine (`AI_Basic`, `AI_Smart`, `AI_Cautious`,
  `AI_HealStatus`, `AI_TryItem`, `CheckTypeMatchup`, `BattleCommand_Teleport`)
  was called in the PyBoy emulator from a battle state with prepared RAM, on
  the build before and after the change, 30–60 times where the AI rolls
  random numbers.
- **Link battles:** the AI does not run in link battles. Teleport and
  `CheckTypeMatchup` are not used differently there.
- **Save compatibility: fully backward compatible — validated.** No WRAM or
  SRAM symbol moved (16,118 compared); nothing persistent is read or written
  by these changes.


## Phase 1.5.6 — P2: visual and audio

No graphics or sound was added, and no graphics or audio tool was installed.
Only code, text, palette and metatile data changed.

| ID | Bug | Applicability | Status | Validation (before → after) | Save compatibility |
|---|---|---|---|---|---|
| P2-VIS-001 | Enemy sent in by Baton Pass behind a Substitute (or while minimized) is drawn garbled ([#1177](https://github.com/pret/pokecrystal/issues/1177)) | Present | Implemented — validated | Send-out with Substitute: front sprite animation → cry only; without Substitute unchanged | Compatible |
| P2-VIS-002 | `gfx/sprites/bird.png` does not match `gfx/icons/bird.png` ([#1169](https://github.com/pret/pokecrystal/issues/1169)) | Present, cosmetic | Deferred | Needs new artwork, outside this phase | — |
| P2-VIS-003 | Animation cleanup: Tackle misses part of its hit animation; Beat Up blocked by Protect does not raise the Substitute again | Present (2 bugs); `ClearObjs` was P0-009b | Implemented — validation pending | Code review against the upstream fixes | Compatible |
| P2-VIS-004 | Sprite and battle display: HP bar slow for high HP and off by one for low HP; a hatching Unown shows the wrong letter; battle transitions ignore the enemy's level | Present (4 bugs) | Implemented — transitions validated, others validation pending | Lead level 5 against a wild level 50: normal transition (16) → "stronger" (24); Falkner's first Pokémon level read as 7 | Compatible |
| P2-VIS-005 | Overworld: Ruins of Alph research center roof colors; Slowpoke Well stone corner tile; six NPCs with an inconsistent palette | Present | Implemented — roof validated by screenshot, others by data check | Roof gray → red at night; block $5B uses tile $47 like block $5C | Compatible |
| P2-VIS-006 | Interface and text: five-digit experience printed wrong; "HOF Master!" title unreachable; Buena's sign-off overwrites a line; credits change the move menu scrolling | Present (4 bugs) | Implemented — validation pending | Code review | Compatible |
| P2-VIS-007 | Remaining graphics entries: battle "…" ellipsis and two `port` tiles are drawn wrong in their PNG files | Present, cosmetic | Deferred | Needs PNG edits | — |
| P2-AUD-001 | Kanto trainer battle music plays the lowest notes an octave too high ([#1129](https://github.com/pret/pokecrystal/issues/1129)) | Engine behavior, no audible defect | Not applicable | The issue only asks to document it; the song sounds as it always did in Crystal | — |
| P2-AUD-002 | Team Rocket battle music not used for Executives and Scientists | Present | Implemented — validated | Executive M/F and Scientist: trainer music (42) → Rocket music (49); Grunt and Youngster unchanged | Compatible |
| P2-AUD-003 | Sound effects: slot payout sounds cut each other off; no bump sound on tile $3E; Entei's Pokédex cry distorts Raikou's and Suicune's; `SFX_RUN` cut off when a wild Pokémon flees | Present (4 bugs) | Implemented — validation pending (sound not checked by ear); edge warps validated | Code review; the 1.5.7 regression run caught and fixed a mistake in the $3E fix | Compatible |

### Notes

- **P2-VIS-001:** the community fix in the issue skips the animation inside
  `AnimateMon_CheckIfPokemon`, which also removes the cry and checks the
  side whose turn it is. This fork checks the enemy's own Substitute and
  Minimize in `ShowSetEnemyMonAndSendOutAnimation` and `BattleStartMessage`
  (`CheckEnemyMonHiddenForAnim`) and plays the cry without the animation.
- **P2-VIS-004 (transitions):** `SetTrainerBattleLevel` reads the first
  Pokémon level of the trainer's party (255 in the Battle Tower and link
  battles). It only sets `wCurPartyLevel` before the trainer party is loaded,
  which overwrites it.
- **P2-VIS-005 (NPCs):** only palette changes were applied (Fishers Andre and
  Raymond, Hiker Kenny, Bird Keeper Vance, Pokémaniac Zach, the Fuchsia
  nurse). Sprite swaps (Psychic Rodney, Cooltrainer Nick, Bug Catcher Wayne)
  were not applied: upstream says they may be intentional, and a new sprite
  counts against the sprite limits of its map group.
- **P2-AUD-003 ($3E bump):** the first version of this fix also removed the
  `ld a, [wWalkingDirection]` that the upstream diff keeps, so `.CheckWarp`
  compared the facing direction with 1. That broke edge warps: the Seafoam
  Islands exits to Route 20 and the walk to Celebi's shrine. The 1.5.7
  regression run found it; the line is back and both work.
- **P2-AUD-003 (Entei's cry):** upstream only has a workaround (play the cry
  through `PlayMonCry`); its exact cause is unknown.
- **Save compatibility: fully backward compatible — validated.** No WRAM or
  SRAM symbol moved; nothing persistent changed.


## Phase 1.5.7 — final regression audit

### Regression run

Every scripted test of the fork was run on the final build (phases 1 to 1.8,
P0, P1, P2), 33 suites in the PyBoy emulator:

| Area | Suites | Result |
|---|---|---|
| Species, events and legendaries | Seafoam/Cerulean warps (44), cave events and items (14), Zapdos/Moltres respawn, Mew (8), Ho-Oh (5), Lugia quest (8), Suicune (3), Celebi and Kurt's GS Ball, roaming beasts (2), old-save Zapdos fix | All pass |
| Evolutions, shops, friendship | Item and stone evolutions (26), evolution shop (7), Haircut Brothers (8), Soothe Bell (4), friendship screen | All pass |
| Saves | Old-ROM save upgrade, P0 and pre-P0 saves, corrupted and power-cut saves, Johto legendaries save/reload | All pass |
| P0 | Script stack, sprite list, object masks, invalid object, surf across Route 34, `ClearObjs`, max HP < 4, level 1 experience | All pass |
| P1 | Catch rates and balls, Transform catch, Belly Drum, Berserk Gene, switch-in PRZ/BRN, 100% effects, held items, Day-Care experience, King's Rock and Hyper Beam | All pass |
| P2 | Trainer AI scores (`t_ai`), visual and audio (`t_vis`) | Same results as the 1.5.5 and 1.5.6 validation |
| Phase 1.8 | Shiny rates, roaming persistence, save with existing DVs | All pass (see [SHINY_SYSTEM.md](SHINY_SYSTEM.md)) |

### Regressions found

| Found by | Cause | Fix |
|---|---|---|
| Seafoam Islands 1F exits to Route 20 failed (4 of 44 warps), and the Celebi event in Ilex Forest did not start | P2-AUD-003: a line dropped from `.CheckWarp` | Line restored; 44/44 warps and the Celebi battle pass again |

Two other differences were checked and are not regressions: the Hyper Beam
test counted a Hyper Beam after a missed one (a miss needs no recharge;
the test now leaves misses out, 0 repeats on both builds), and the roaming
test now expects a knocked-out beast to keep its HP (Phase 1.8).

### Consolidated status

| Phase | Implemented — validated | Implemented — validation pending | Not applicable / no defect | Deferred | Blocked |
|---|---:|---:|---:|---:|---:|
| P0 (1.5.1) | 11 | 1 (P0-009d) | 0 | 1 (P0-009f) | 1 (P0-001) |
| P1 (1.5.2–1.5.4) | 24 | 1 (P1-CAP-008b) | 2 (P1-CAP-008a, P1-PRO-008) | 1 (P1-BAT-010) | 0 |
| P2 (1.5.5–1.5.6) | 12 | 4 (P2-VIS-003, P2-VIS-004 partly, P2-VIS-006, P2-AUD-003) | 2 (P2-AI-007, P2-AUD-001) | 3 (P2-AI-010b, P2-VIS-002, P2-VIS-007) | 0 |

"Validation pending" means the change matches the upstream fix and passed
the regression run, but its own effect was not measured in the emulator
(sound by ear, animations frame by frame, the Hall of Fame after 200 entries,
a five-digit experience gain).

**Save compatibility of P2: fully backward compatible — validated.** No
WRAM, SRAM or HRAM symbol moved (16,118 compared with the P1 build). Saves
from before P0, from P0 and from P1 load, save and reload with identical data.

**ROM impact:** P2 +125 bytes, Phase 1.8 +213 bytes (ROMX free space
449,942 → 449,817 → 449,604 bytes, as reported by `rgblink`). No bank
overflowed.


## Engine limits for new content

| Limit | Value | Where it is enforced |
|---|---|---|
| Nested script calls | 5 | `ScriptCall` skips deeper calls (P0-002) |
| `object_event`s per map | 15 | Build-time assertion `MAX_OBJECT_EVENTS` (P0-004) |
| Sprite graphics loaded at once | 32 (`SPRITE_GFX_LIST_CAPACITY`) | `LoadSpriteGFX` (P0-003) |
| Outdoor sprites per map group | 23 (`MAX_OUTDOOR_SPRITES`) | `data/maps/outdoor_sprites.asm`; an NPC whose sprite is not in its group's list is drawn wrong |
| Metatiles per tileset | 256 (128 before P0-008) | `LoadMetatiles` |
| Battle tiles `$c6`–`$cd` and BG palettes 5–6 | Reserved for the type tags | `engine/battle/type_tags.asm`; code that draws over a tag calls `HidePlayerTypeTag` or `HideEnemyTypeTag` first |
| Trainer parties | Two banks, 17.6 KB free (Phase 1.11.2) | `data/trainers/parties.asm`; read only through `FindTrainerParty` and `GetNextTrainerDataByte` |
| Wild species | 1–251 | `ValidateTempWildMonSpecies` (P0-006) |
| Save layout | Fixed | See the save compatibility policy in `CLAUDE.md` |
