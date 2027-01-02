# ROM 2.0 — Audit of the engine for the story (Phase 2.0)

What the engine can do for the [narrative plan](NARRATIVE_EXPANSION.md), what
is missing and what it costs. **Nothing here changes the game.** Measured on
release 1.12.0 (ROM SHA-1 `d8a9b039…`).

Every "tried" below is a prototype built in a copy of the project, outside
this repository, and played in the emulator. The prototypes were not kept.
[Phase 2.1](#what-phase-21-built) wrote the real G1, G2 and G3, with their own
tests; the numbers of the audit itself are from before it.

Contents:
[Answers](#answers) ·
[Capacity](#capacity) ·
[Gaps G1 to G5](#gaps-g1-to-g5) ·
[Rules found](#rules-found-by-the-audit) ·
[Flags](#flags-reserved-for-each-phase) ·
[Budget](#budget) ·
[Crystal Map Studio](#crystal-map-studio) ·
[Decisions](#input-for-the-open-decisions) ·
[Phase 2.1](#what-phase-21-built)


## Answers

| Topic | Answer | Where |
|---|---|---|
| Conditional dialogue and branches | **Exists** | `checkevent`, `readvar`, `yesorno`, `ifequal` in `engine/overworld/scripting.asm`; Phase 1.12 is built on them |
| Quest progress | **Exists**: event flags | `constants/event_flags.asm`, 690 numbers without a name |
| Adaptive parties | **Exists**: `loadtrainer` after any check | `maps/IndigoPlateauPokecenter1F.asm`, by starter |
| Remembering results | **Exists**: two flags around the battle | [Plan](NARRATIVE_EXPANSION.md#remembering-results). An older save has no history: "unknown" |
| Giving and recognizing one Pokémon | **Needs a small helper** (G2), tried | `engine/events/shuckle.asm` is the model |
| Knowing that it knocked out another | **Needs a small helper** (G3), tried | `engine/battle/core.asm`, `UpdateBattleStateAndExperienceAfterEnemyFaint` |
| New maps | **Needs a small change** (G1), tried with 40 | `data/maps/map_data.asm`, `layout.link` |
| New tilesets | **Exists**: 36 now, appended | `constants/tileset_constants.asm`, `data/tilesets.asm` |
| New characters | **Exists**: 25 numbers left | `constants/sprite_constants.asm`, IDs `$67` to `$7f` |
| New trainer classes and pictures | **Exists**, edited by hand | One entry per class in each table of `data/trainers/` |
| Entrance animations | **Exists** | `gfx/pokemon/*/anim.asm` |
| Another look for a species | **Needs a small helper** (G4), tried | `GetFrontpicPointer`, `GetEnemyFrontpicPalettePointer` |
| A new place on the map | **Needs small fixes** (G5), tried | `engine/pokegear/pokegear.asm` |
| ROM and RAM | **Enough** | [Capacity](#capacity) |
| Saves | **No format change needed** by any phase | [Flags](#flags-reserved-for-each-phase) |
| Double battles, following Pokémon, cutscene video | **Not feasible** in this plan's scope | Not used by any phase |


## Capacity

| Resource | Free | Note |
|---|---|---|
| ROM | 434,823 bytes in 127 banks | Four banks are empty (`$75`, `$76`, `$79`, `$7a`), 18 have more than 8 KB, 36 more than 4 KB |
| ROM0 | 246 bytes | Home code only for what cannot be in a bank |
| Battle core, bank `$0f` | 213 bytes | A hook there should be one `farcall` (6 bytes) |
| Map headers, bank `$25` | 54 bytes, 9 per map | 6 maps today; about 700 after G1 |
| Trainer parties, banks `$11` and `$7c` | 13,994 bytes | About 50 bytes per party of six |
| Pokémon and trainer pictures | 11,354 bytes in "Pics 18" and "19"; 17,897 in the banks of "20" to "23" | Average sizes: front with animation 631 bytes (largest 1,303), back 314, trainer 384 (largest 552) |
| Event flags | 690 | Blocks of 339, 167, 116, 22 and 6, and small gaps. The plan said 654, a counting mistake |
| Saved bytes with no name | 13, 49 and 100 | 49 are next to the scene variables: use those for new scene variables |
| Work RAM | 52 bytes in WRAM0, 11 in WRAMX bank 1 | Unnamed single bytes also exist among the named ones; G4 used one, and no symbol moved |
| Character sprites | 25 | 384 bytes for a walking one |
| Landmarks | 30 | 96 of 126 used |
| Key items | 3 | 22 of 25 used |

**Numbers of unused maps.** Ten unused second floors of Pokémon Centers, the
unused Safari Zone and its gate, and a house in Olivine already have a header.
They could be reused, but G1 is so cheap that new numbers are clearer.

**Outdoor sprites.** Every list has its 23 places filled, but in each group at
least 11 of them have no person on any outdoor map. Before replacing one, search
the scripts too: some appear only through `variablesprite`. `SPRITE_RIVAL` is in
the lists of New Bark, Cherrygrove, Azalea, Silver and Celadon; `SPRITE_ROCKET`
in Goldenrod, Cerulean and Saffron; `SPRITE_BLUE` in Cinnabar, Pallet, Pewter,
Celadon and Viridian. Indoor maps load what their people need.


## Gaps G1 to G5

All five are confirmed, all are small, and none needs a new save format.

### G1 — Room for map headers

**Move the map attributes out of bank `$25`.** The header already stores the
bank of its attributes, and "Map Attributes 2" already lives in bank `$01`.
One `SECTION` line and one line in `layout.link` free 6,360 bytes.

- Tried: attributes in bank `$7b`, 40 more maps at the end of Cinnabar's group,
  the first and the last of them opened in the emulator.
- Cost: no RAM, no code.

### G2 — The gifted Pokémon

**A `special` that gives it, and one that finds it in the party** (option A of
the [plan](NARRATIVE_EXPANSION.md#recognizing-the-gifted-pokémon)): trainer ID
02002 and the rival's name, copied from `wRivalName`.

- Tried: found after the gift and after evolving; the player's own member of the
  species is not found; the same name with another ID is not found; a full party
  refuses the gift and changes nothing.
- Cost: about 160 bytes in any bank, no RAM.
- ID 02002 is not used by any gift or trade (00518, 01001, 37460, 48926, 29189,
  00283, 15616, 26491, 50082).
- Left for 2.1: the PC and the Day-Care. `CheckOwnMonAnywhere` in
  `engine/pokemon/search_owned.asm` already walks through all of them, for the
  player's own ID.

### G3 — Who knocked it out

**One `farcall` at the start of `UpdateBattleStateAndExperienceAfterEnemyFaint`.**
The plan named `HandleEnemyMonFaint`, but an enemy that falls together with the
player's Pokémon takes another path; this routine is on both.

- Tried in real battles: the flag is set when the gifted Pokémon knocks out one
  of Silver's, and not for another Ursaring nor against another trainer.
- Cost: 6 bytes in bank `$0f`, 40 elsewhere, one event flag.
- **It records who was fighting when the enemy fell**, so poison, recoil,
  Perish Song and Destiny Bond count for the Pokémon on the field. Recommended:
  accept that. The flag is set at once, but a lost battle with both sides'
  last Pokémon falling together ends before it.

### G4 — Another look

**One byte says which look the enemy has, and it is cleared with the rest of the
battle.** The picture is chosen in `GetFrontpicPointer`, only while the battle
draws the enemy, and the palette in `GetEnemyFrontpicPalettePointer`.

- Tried with a repainted Mewtwo: other picture and colors in battle; the
  player's own Mewtwo on the stats screen, opened in the same battle, looks
  normal; other species are not affected; the byte is 0 after the battle.
- Cost: about 50 bytes of code, 1 byte of RAM that already existed without a name, 4 bytes
  per palette, about 1 KB for Armored Mewtwo's picture.
- **The artwork has a constraint:** the entrance animation belongs to the
  species, so a new front must give the same tilemap as the original
  (`front.animated.tilemap`). Otherwise the look needs its own animation, or none.
- Tried in 2.1, still as a prototype: the look comes back when a Substitute
  breaks, and Minimize hides it as usual. An enemy that uses Transform shows the
  normal picture of its target and keeps its own palette, as in the original game.

### G5 — A new landmark

**Append it after the S.S. Aqua.** Its name appears, the region is Kanto
without any change, and the player's icon is in the right place.

- One defect seen: the cursor starts on the new place, moving down from it shows
  "FAST SHIP", and it cannot come back. The limits of the cursor need a small fix.
- Needed only if New Island is approved. The Rocket places can use the landmark
  of their town.


## Rules found by the audit

1. **A new person is visible in old saves.** The flag of an `object_event` hides
   the person when it is *set*. A new flag starts clear, and
   `InitializeEventsScript` only runs in a new game. So a character who must not
   be there yet has to be hidden by a map callback that checks the story, never
   by setting the flag at the start of the game.
2. **Nothing may be renumbered.** New maps go at the end of their group, and new
   landmarks, tilesets, sprites and classes at the end of their lists.
3. **A save keeps the person list of its map** (P0-005). People may change
   between releases; since 1.12.0 their scripts are read again from the ROM.
4. **A lost battle stops the script.** What must be remembered is set before the
   battle.
5. **`EVENT_RIVAL_…` does not mean "beaten".** Those flags hide Silver and most
   are set in a new game. Read the scene of the map instead
   ([story bible](STORY_BIBLE.md#silvers-battles-22)).
6. **Tests read WRAM bank 1 by number.** During animations another bank is
   mapped, and flags read without it look set.


## Flags reserved for each phase

Checked in the four earlier public or tagged builds since 1.8.0 (1.8.0, 1.9.0,
1.10.0 and 1.11.0) and in 1.12.0:

- No released event flag has changed its number, and none of the numbers below
  ever had a name.
- In each build, the free flags and the 162 unnamed bytes are 0 in a new game.
- They are also 0 in the 144 copies of the player data (main and backup) of the
  battery saves that the test suites left.

These are test saves. The project owner's own save was not read.

| Numbers | Phase |
|---|---|
| 261–290 | 2.2 Silver, existing battles (261–276 used) |
| 291–320 | 2.3 Silver, new encounters (291–307 used) |
| 321–350 | 2.4 The abandoned Pokémon (321–333 used) |
| 351–380 | 2.5 Blue and Red (351–370 used) |
| 381–410 | 2.6 Green (381–388 used) |
| 411–460 | 2.7 Team Rocket I (411–423 used) |
| 461–540 | 2.8 Team Rocket II (461–489 used) |
| 541–570 | 2.9 Giovanni (541–553 used) |
| 571–585 | 2.12 Silver's last battle (571–573 used) |
| 586–599 | Spare for the phases above |
| 833–899 | 2.10 New Island I (833–849 used) |
| 900–960 | 2.11 New Island II (900–910 used) |
| 961–991 | 2.14 The Trine Isles (all used) |
| 992–999 | Spare |
| 1484–1599, 2026–2047 | Everything outside ROM 2.0, such as fixes |

A range is a reservation, not a promise: unused numbers stay free. New scene
variables come from the run of 49 bytes, only for maps that need one.


## Budget

Estimates, from the size of what exists: the three floors of the Rocket Base
take 9.4 KB of scripts and text, the Radio Tower about 2.5 KB per floor, one of
Silver's battles about 1 KB of text.

| Phase | Maps | Scripts and text | Parties | New art | Art size |
|---|---:|---:|---:|---|---:|
| 2.1 | 0 kept | 1 KB of code | — | Trials only | — |
| 2.2 | 0 | 6 KB | 1 KB | None | — |
| 2.3 | 0 | 6 KB | 0.5 KB | None; one pose at most | 0.4 KB |
| 2.4 | 0 | 6 KB | — | None | — |
| 2.5 | 0 | 5 KB | — | None | — |
| 2.6 | 0–1 | 4 KB | 0.3 KB | Green: walking sprite, battle picture | 1 KB |
| 2.7 | 1–2 | 9 KB | 0.7 KB | None | — |
| 2.8 | 4–8 | 20 KB | 1.5 KB | Laboratory and headquarters tilesets, about 6 KB each if new | 12 KB |
| 2.9 | 1 | 7 KB | 0.5 KB | Giovanni: walking sprite, battle picture | 1 KB |
| 2.12 | 0 | 3 KB | 0.5 KB | None: he keeps his picture | — |
| **Without New Island** | **6–12** | **67 KB** | **5 KB** | **2 characters, 2–3 pictures, 0–2 tilesets** | **15 KB** |
| 2.10 | 5–8 | 18 KB | 0.5 KB | Fortress and laboratory tilesets | 12 KB |
| 2.11 | 0–2 | 10 KB | 1.5 KB | Armored Mewtwo's front; clones by palette, or up to six fronts; Mewtwo's sprite | 1.5–6 KB |
| **With New Island** | **11–22** | **95 KB** | **7 KB** | | **about 33 KB** |

**Everything fits**, with about 290 KB left. The pictures are the
tightest: about 10 KB in the worst case, of 29 KB free. What limits the plan is
the work of drawing, writing and testing, not the cartridge.


## Crystal Map Studio

Version CMS 2.10, run from a copy. Its own check of real projects passes on
1.12.0 (12 of 12).

**Trial.** A script called the same code that the editor uses to open and to
save a project. It added a map with a character and a warp to a copy of the
ROM. Seven files changed, all of them additions; the ROM built after its
dialogue was written by hand, and in the emulator the character talked and the
warp led out. **The screens of the editor were not used**: that, and the first
new character and tileset, are part of the pilot of 2.1.

The editor gives the attributes of a new map a section of their own, so each
new map costs bank `$25` only its 9 bytes.

| ID | Confirmed? | Finding |
|---|---|---|
| X1 Looks at run time | Yes | "Milestone 3", with no date. The looks can be drawn there; G4 connects them |
| X2 Creating a trainer class | Yes | It edits the pictures of existing classes only |
| X3 Bank space before saving | Yes, for maps | It estimates the space of pictures, not of map headers. Not a problem after G1 |
| X4 Sprites that fit indoors | Yes, but minor | Not checked. A map has at most 15 people; count when they are all different |
| X5 Poses beyond walking | Yes | Use still sprites |
| X6 Placing "free" pictures | Yes | By hand. No phase needs one |
| X7 Landmarks and Town Map | Yes | A new map can only choose a landmark that another map uses. By hand |

None of them blocks a phase.


## Input for the open decisions

| ID | Recommendation of this audit |
|---|---|
| **D1** New Island in Crystal? | **There is no technical reason against it**: maps, landmark, looks and space were tried or measured. It would be almost half of all the new maps, and more than half of the artwork. Decide after the Rocket story is played, since that story is complete without it |
| **D2** One release or several? | **Several, one per finished story:** (a) Silver and the abandoned Pokémon, 2.1–2.4; (b) Blue, Red and Green, 2.5–2.6; (c) Team Rocket, Giovanni and Silver's last battle, 2.7–2.9 and 2.12; (d) New Island, if approved. Each release fixes its flag and map numbers for good |
| **D5** How is the gifted Pokémon recognized? | **Option A, trainer ID 02002 and the rival's name.** It works, survives evolution and needs no RAM. It counts as traded: it gains 1.5× experience, the Name Rater refuses it, and it can disobey above the level of the badges. All three fit a Pokémon that was Silver's |
| **D9** Clones: pictures or palettes? | **A new picture for Armored Mewtwo, palettes for the clones, none to own.** Both were tried. Pictures for some clones are possible later in the same way |
| D10 Laboratory and headquarters | A proposal is in the [story bible](STORY_BIBLE.md#places) |


## Checks

- Regression on 1.12.0, unchanged: 67 of 67 passed, with 1.11.0 as the baseline.
- The same regression on the copy with the five prototypes and 40 more maps:
  67 of 67 passed. 16,121 RAM and SRAM symbols compared, none moved.
- Save compatibility: this phase does not change the ROM.


## What Phase 2.1 built

Only what the audit confirmed. Phase 2.4 is the first to use G2 and G3.

| Gap | In the ROM | Test |
|---|---|---|
| G1 | "Map Attributes" is a section of its own, in bank `$7b`. Bank `$25` has 6,414 bytes free, room for 712 headers | `t_map_space`: the headers of all 396 maps lead to their attributes, blocks, scripts and events |
| G2 | `special GiveRivalsMon` and `special FindRivalsMon`, in `engine/events/rivals_mon.asm` | `t_rivals_mon1`: party, open and closed boxes, both places of the Day-Care, full party, a battery save |
| G3 | `RecordRivalsMonKnockout`, called when an enemy faints | `t_rivals_mon2`: whole battles against the rival and others, both falling together, evolution after a battle |

G4 stays a prototype until 2.11, and G5 waits for the decision about New Island.

**How a script uses them:**

```
	loadmem wCurPartyLevel, 14
	setval TEDDIURSA
	special GiveRivalsMon  ; TRUE, or FALSE if the party is full
	special FindRivalsMon  ; RIVALS_MON_NOT_FOUND, _IN_PARTY, _IN_DAYCARE, _IN_PC
```

- `FindRivalsMon` also leaves its present species in `wCurPartySpecies` and, in
  the party, its position in `wCurPartyMon`.
- Released, or traded away, it is "not found": the script needs its own flag to
  know that it was given.
- `EVENT_RIVALS_MON_KNOCKED_ONE_OUT` (321) and `EVENT_RIVALS_MON_BEAT_HIS_ACE`
  (322) are set at once, even if the battle is lost later. The ace is the last
  Pokémon in the rival's list.
- Since Phase 2.4 the level comes from `wCurPartyLevel`, and `special
  NameRivalsMon` asks for a nickname.

**Pilot of the artwork.** This time through the screens of Crystal Map Studio, in
a copy: a character made from another one, with its own palette; a tileset copied
from the laboratory; a small map with both. The editor refused to save until the
character had a script name, then changed or added 20 files. The ROM built once the
dialogue was written, the character turned to the player from the four sides, and
a save made inside the map loaded. The new character and tileset were copies with
other names: **no original art has been drawn yet.** That starts with Green, in 2.6.

**Checks of Phase 2.1.** Regression against 1.12.0: 71 of 71 passed; no RAM or
SRAM symbol moved. Battery saves made with 1.8.0, 1.9.0 and 1.12.0 load, save and
load again. Save compatibility: **fully backward compatible — validated**.
