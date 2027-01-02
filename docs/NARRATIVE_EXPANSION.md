# ROM 2.0 — Narrative expansion plan

**Status: phases 2.0, the audit, 2.1, the infrastructure, 2.2, Silver's existing
battles, 2.3, his new encounters, 2.4,
the abandoned Pokémon, 2.5, Blue and Red, 2.6, Green, 2.7,
the investigation, 2.8, the laboratory and the headquarters, 2.9, Giovanni, 2.10, New Island, 2.11, its arena, and 2.12, Silver's last battle, and 2.14, the Trine Isles, are done. The results of the first two are in
[NARRATIVE_AUDIT.md](NARRATIVE_AUDIT.md), and the story in
[STORY_BIBLE.md](STORY_BIBLE.md) (spoilers). Nothing else in this document is
implemented.** It is the backlog of phases 2.0 to 2.14 of the
[roadmap](single_player_changes.md#planned-rom-20--narrative-expansion). Each
phase starts only when the project owner approves it.

The goal is a richer Generation II adventure: character development, recurring
encounters, connected quests and a real Kanto storyline, with the original
game's identity, graphics, mechanics and story kept.

Contents:
[How to read this plan](#how-to-read-this-plan) ·
[Approved direction](#approved-product-direction) ·
[Phases and order](#phases-and-order) ·
[Technical baseline](#technical-baseline) ·
[Crystal Map Studio](#crystal-map-studio-workflow) ·
[Rules for every phase](#rules-for-every-phase) ·
[Phase backlog](#phase-backlog) ·
[Open decisions](#open-design-decisions) ·
[Risks](#technical-risks)


## How to read this plan

| Label | Meaning |
|---|---|
| **Approved** | Product direction given by the project owner. Changing it needs their decision |
| **Provisional** | A proposal: phase numbers, places, levels, triggers, flags, mechanisms. Expected to change after Phase 2.0 |
| **Open** | A decision only the project owner can make, numbered D1, D2… in [Open design decisions](#open-design-decisions) |

Inside each phase, *Objective* and *Functional requirements* are approved
unless marked otherwise. Everything else is provisional.


## Approved product direction

### Characters

- **Silver:** all existing battles rebalanced; recognizable team and starter
  variants kept; new battles and non-combat encounters in Johto and Kanto; an
  arc from arrogance and obsession with strength to respect, friendship and
  responsibility; dialogue that remembers earlier results; adaptive teams
  explored; an advanced rematch after 16 badges; Golbat's evolution into
  Crobat as a story milestone; ties to Giovanni and Team Rocket.
- **The abandoned Pokémon:** Silver rejects a Pokémon he considers weak and
  offers it to the player, inspired by Paul and Chimchar. He reacts to it
  later and in the end acknowledges its potential. The game should recognize
  that individual Pokémon, evolved or not, rather than its species.
- **Green:** a recurring, independent and experienced trainer in Kanto,
  inspired by Let's Go Pikachu and Eevee, sometimes an ally, investigating
  Team Rocket and Mewtwo. Original Generation II sprites. Reference team:
  Clefable, Kangaskhan, Victreebel, Ninetales, Gengar, Blastoise.
- **Blue and Red:** Blue appears more often and talks about the first
  generation. Red's reputation is built by other people; he stays silent and
  mysterious, and the Mt. Silver encounter stays iconic.
- **Giovanni:** returns as a major antagonist, with his motives after his
  defeat, his part in Mewtwo's creation, several encounters and battles, and
  a confrontation between father and son.

### Storylines

- **Team Rocket in Kanto:** a multi-stage campaign after the Elite Four with
  missing scientists, stolen equipment, laboratories and hidden headquarters.
- **New Island:** inspired by the first Pokémon movie, with its surroundings,
  fortress, laboratory and arena; Mewtwo's origin and independence; Armored
  Mewtwo and clone Pokémon as visual variants; clone teams; a final
  encounter with a chance to capture Mewtwo; no legendary lost for good.
  Building it in Crystal is [not decided](#long-term-concepts-movie-inspired-expansions).

### Limits

- Generation II mechanics and look. No Mega Evolution and no modern mechanics
  that are not needed.
- Battery saves keep working, and new content is reachable from them where
  technically possible.
- No permanently missable Pokémon and no progression locks.
- Existing story progression and finished features stay.
- Difficulty comes from strategy, not from required grinding.

### Long-term concepts: movie-inspired expansions

Recorded from the project owner's list. These are **ideas, not planned work**.
The owner is considering larger geographical and movie-inspired expansions in a
separate Pokémon Emerald project instead of Crystal. No engine has been
approved for any of them.

| Movie | Concept |
|---|---|
| 1. Mewtwo Strikes Back | New Island, Armored Mewtwo, laboratories and clone Pokémon |
| 2. Pokémon 2000 | Shamouti Islands, the elemental islands, the legendary birds, Lawrence III and Lugia |
| 3. Pokémon 3 | Greenfield, the Crystal Palace, Unown puzzles and a manifestation of Entei |
| 4. Pokémon 4Ever | Arborville, time travel, the Iron Masked Marauder, Celebi and Suicune |

New Island also has phases in this plan, 2.10 and 2.11. They stay in the
backlog, but as a major geographical expansion they are **subject to technical
feasibility and product approval**. The rest of the 2.x story must be complete
without them. The new places of phases 2.7 and 2.8 are smaller, but their number of
maps also depends on the findings of 2.0.


## Phases and order

**The Johto difficulty overhaul (1.11, [JOHTO_DIFFICULTY.md](JOHTO_DIFFICULTY.md))
came first**, and is done. New battles needed a stable difficulty curve, so these
phases waited for Phase 1.11.13. Only 2.0 (audit) and 2.5 (dialogue) do not depend on it. The
rebalancing of Silver's existing battles moved from 2.2 to 1.11.

Phase numbers follow the existing roadmap, which ends at 1.10.2. No existing
number changes. Numbers from 2.1 on are provisional.

| Order | Phase | Scope | Needs |
|---:|---|---|---|
| 1 | [2.0](#phase-20--narrative-infrastructure-audit) | Narrative infrastructure audit | 1.10.x committed |
| 2 | [2.1](#phase-21--targeted-infrastructure-and-asset-pilot) | Targeted infrastructure and asset pilot | 2.0 |
| 3 | [2.2](#phase-22--silver-existing-battles) | Silver: existing battles, results remembered | 1.11.13, 2.0; 2.1 if it adds a helper |
| 4 | [2.3](#phase-23--silver-new-encounters) | Silver: new encounters in Johto and early Kanto | 2.2 |
| 5 | [2.4](#phase-24--silver-the-abandoned-pokémon) | Silver: the abandoned Pokémon | 2.1, 2.3 |
| 6 | [2.5](#phase-25--blue-and-red-expanded-lore) | Blue and Red: expanded lore | 2.0 |
| 7 | [2.6](#phase-26--green-the-mysterious-trainer) | Green: introduction | 2.1, 2.5 |
| 8 | [2.7](#phase-27--team-rocket-i-the-investigation) | Team Rocket I: the investigation | 2.6 |
| 9 | [2.8](#phase-28--team-rocket-ii-laboratories-and-headquarters) | Team Rocket II: laboratories and headquarters | 2.7 |
| 10 | [2.9](#phase-29--giovanni-the-rocket-legacy) | Giovanni, and his confrontation with Silver | 2.3, 2.8 |
| 11 | [2.10](#phase-210--new-island-i-the-island) | New Island I: the island and its story (needs product approval) | 2.9 |
| 12 | [2.11](#phase-211--new-island-ii-clones-and-mewtwo) | New Island II: clones and Mewtwo (needs product approval) | 2.1, 2.10 |
| 13 | [2.12](#phase-212--silver-endgame-rematch) | Silver: endgame rematch and epilogue | 2.4, 2.9 |
| 14 | [2.14](#phase-214--the-trine-isles) | The Trine Isles: Meridian, the three birds and the song of the sea | 2.1 |
| 15 | [2.13](#phase-213--integration-and-release) | Integration, balance and release | all |

```
2.0 ─► 2.1 ─► 2.2 ─► 2.3 ─► 2.4 ───────────────────────┐
        │             └──────────────┐                 ▼
        └─► 2.5 ─► 2.6 ─► 2.7 ─► 2.8 ─► 2.9 ─► 2.12 ─► 2.13
                                         └─► 2.10 ─► 2.11 ─┘
```

Why this order: Silver's phases use existing maps, sprites and trainer
classes, so they prove the flag, dialogue and save approach at low risk. New
art and maps start with one character (Green), then grow. New Island comes
late because it needs the most maps and the only possible graphics engine
change. Each phase can be released on its own and leaves no unfinished quest
visible.


## Technical baseline

Measured again on 1.12.0 by Phase 2.0. Details, prototypes and the budget of each
phase are in [NARRATIVE_AUDIT.md](NARRATIVE_AUDIT.md).

### Capacity

| Resource | Now | Consequence |
|---|---|---|
| ROM | 434,823 bytes free in 127 banks of a 2 MB ROM; four banks are empty and 18 have more than 8 KB free | Enough in total, but scattered. New text, scripts and pictures go in their own sections. 2 MB is the limit of the MBC3 cartridge type; growing it is not planned |
| Map headers | Bank `$25` ("Maps" and "Events") has 6,414 bytes free, and a header takes 9 | Only 6 more maps fit before Phase 2.1 moved the map attributes to another bank. Now there is room for about 700 (gap G1) |
| Trainer parties | 13,994 bytes free in two banks of their own | A party of six with items and moves takes about 50 bytes. Three starter variants multiply Silver's |
| Pokémon and trainer pictures | Banks of "Pics 1"–"17" are full. Free: about 5.5 KB in each of the banks of "Pics 18" and "19", 10 KB in "20", 2.4 to 2.7 KB in each of "21" to "23" | Enough for some new pictures; the clone list must be budgeted |
| Event flags | 2,048 declared, 690 unnamed: blocks of 6, 339, 167, 116 and 22, and small gaps | Enough. Existing flags never move. [Ranges are reserved](NARRATIVE_AUDIT.md#flags-reserved-for-each-phase) for each phase, checked in every release since 1.8.0 |
| Saved bytes with no name | Runs of 13, 49 and 100 bytes in the saved player data | Room for counters or scene variables without moving anything. They are 0 in the saves of every release since 1.8.0 |
| Work RAM | 52 bytes free in WRAM0, 11 in WRAMX bank 1 | Prefer flags and existing scratch bytes. No symbol may move |
| Key items | 22 in the game for 25 slots | At most 3 new key items, unless they can be given back. Quest progress should use flags |
| Landmarks | 96 of the 126 values usable in caught data | Pokémon store where they were caught: new landmarks must be appended, never inserted |
| Overworld sprites | IDs up to `$66`; Pokémon start at `$80` | 25 new character sprites at most |
| Tilesets | 36 | New ones are appended |

The limits in
[UPSTREAM_BUG_AUDIT.md](UPSTREAM_BUG_AUDIT.md#engine-limits-for-new-content)
also apply: 5 nested script calls, 15 `object_event`s per map, 23 outdoor
sprites per map group, 32 sprite graphics loaded at once and 256 metatiles per
tileset.

### What already exists

| Need | Existing system | Gap? |
|---|---|---|
| Conditional dialogue and branches | `checkevent`, `checkflag`, `readvar`, `yesorno`, `ifequal`, scene scripts, map callbacks | No |
| Quest progress | Event flags; scene variables for maps that have one | No for flags. A new scene variable needs a saved byte; flags with callbacks avoid it |
| Characters that come and go | `appear`, `disappear`, object event flags, `variablesprite` | No |
| Choosing a team | `loadtrainer` after any check, as Silver's starter variants and the Elite Four rematch do | No: adaptive teams are more parties and more checks |
| Losing without a blackout | `BATTLETYPE_CANLOSE`, used by Silver's first battle | No |
| Remembering a lost battle | Not recorded: after a loss the script stops and the battle is repeated | No engine change needed: see [below](#remembering-results) |
| Recognizing a gifted Pokémon | Shuckie and Kenya have a fixed trainer ID and name | **G2:** a small new `special`, see [below](#recognizing-the-gifted-pokémon) |
| Knowing which Pokémon knocked out another | Not recorded | **G3:** a small hook in the battle code |
| Several looks for one species in one ROM | Only Unown, by letter | **G4:** engine extension, see [below](#visual-variants) |
| New trainer classes | Tables with one entry per class, 67 now | No engine gap; edited by hand |
| New place on the Town Map | The Pokégear map assumes the order of landmarks | **G5:** only if New Island gets its own landmark |

Gaps G1 to G5 are the only infrastructure proposed. Phase 2.0 confirmed all five,
each with a working prototype: all are small.

### Remembering results

*Provisional.* Set a "met here" flag just before the battle and the existing
kind of "beaten" flag after it. A blackout keeps event flags, so finding
"met" set and "beaten" clear on the next try means the player lost here
before. A third flag records it. If the player resets instead, the flag is
gone together with the loss.

- `BATTLETYPE_CANLOSE` also gives the result directly, but heals the party
  and lets the story go on after a loss. Use it only where that is wanted (D3).
- Existing saves say that Silver was beaten, never how often he won. Their
  earlier results are **unknown**, and unknown must have neutral dialogue.

### Recognizing the gifted Pokémon

*Phase 2.0 recommends option A and tried it (D5).*

| Option | Survives evolution, PC, Day-Care | Cost |
|---|---|---|
| **A. Fixed trainer ID and trainer name** (recommended) | Yes: both are saved with every Pokémon, in the party, the boxes and the Day-Care | It counts as a traded Pokémon: 1.5× experience, may disobey above the badge level, and the Name Rater refuses it. Fits the story: it was Silver's |
| B. The player's own ID plus a special caught location | Yes, but every use of caught data would have to be checked | Affects the Poké Seer and any other reader of caught data |
| C. The unused byte of the party structure | **No:** the PC does not store it | Rejected |
| D. A fixed set of DVs | Yes | Another Pokémon can match, and the fork's shiny odds for gifts would not apply. Rejected |
| E. Species only | No | Any other member of the species would match. Rejected |

Cases to handle with option A:

- **`givepoke` cannot be used as it is.** Its version with a trainer name
  always writes Kenya's ID (01001), and **a random ID if the party is full** and the
  Pokémon goes to the PC. Use a dedicated `special`, as Shuckie does, and ask
  for a free party slot first.
- **Silver's name is chosen by the player.** Either copy `wRivalName` or use a
  fixed name. The ID must differ from Shuckie's (00518) and Kenya's (01001).
  Another Pokémon with the same ID is possible, so check the name as well.
- In the PC or the Day-Care, released, traded away: neutral dialogue, and the
  quest can still end.
- Its Eggs belong to the player and are not the gifted Pokémon.
- Declined, or no room: the offer stays open, or returns later.
- Fainted, or brought but not used in battle: "brought" and "fought" are
  different checks.

**Knocking out Silver's Pokémon with it.** Check the active Pokémon when an
enemy faints (`UpdateBattleStateAndExperienceAfterEnemyFaint`, which also covers
both falling together), only in Silver's battles, and set an
event flag at once. That needs no new RAM. To define: poison, recoil,
Perish Song, Destiny Bond and Explosion, and whether the flag counts if the
battle is lost.

### Visual variants

*Provisional (D9).* Armored Mewtwo and the clones must not replace the normal
pictures. Two levels:

1. **Another palette** for the same picture, chosen for one battle. Cheap.
2. **Another picture**, by extending how Unown chooses its own
   (`GetFrontpicPointer`). Each needs room in a "Pics" section and has the
   same size as the original.

Recommended: only the enemy side of scripted battles has variants, selected by
a byte that is not saved and is always cleared when the battle ends. Trainers'
Pokémon cannot be caught, and Mewtwo is caught without the armor, so nothing
about looks would be saved. A clone the player can own needs a saved mark: out
of scope unless D9 says otherwise. Check Transform, Substitute, Minimize, the
entrance animation, shininess, the Pokédex and the type tags (Phase 1.10.1).


## Crystal Map Studio workflow

Crystal Map Studio is the preferred tool for the visual
content of this expansion. It is a separate project, and **no editor feature is
implemented here**. It is at CMS 2.10; CMS 3.0 is next.

### Steps for each asset

1. Commit or back up the ROM project (the project owner commits).
2. Create the asset in the editor's **library**, or as a copy of an existing
   tileset or character. Original assets are not overwritten.
3. Check it in the editor, save to the project and review `git diff`.
4. Write scripts, dialogue, parties and flags by hand.
5. Build with `make crystal`. The linker is the final check of bank space.
6. Look at it in the emulator: every direction, frame and time of day, and
   the entrance animation. Take a screenshot.
7. Run the regression suite.

### What it covers

| Content | Status |
|---|---|
| Maps, resizing, connections, warps, collisions | Supported |
| Characters, signs and triggers on maps | Supported; their scripts are written by hand |
| Tilesets, metatiles, palettes | Supported, including new tilesets |
| Tile animations | Frames supported; timing is code |
| Overworld character sprites | Supported, with the outdoor sprite lists |
| Trainer battle pictures | Supported, for existing classes |
| Pokémon pictures, palettes, entrance animations | Supported |
| Looks of a Pokémon | Several can be stored, **one is in the game** |

### Cross-project dependencies

Candidates for the Crystal Map Studio backlog. They have not been added there.
Phase 2.0 [confirmed all seven](NARRATIVE_AUDIT.md#crystal-map-studio).

| ID | Missing in the editor | Needed by | Until then | Blocks? |
|---|---|---|---|---|
| X1 | Runtime visual variants: several looks in one ROM (its Milestone 3, not scheduled) | 2.11 | Draw the looks in the editor, connect them by hand in the ROM (G4) | No |
| X2 | Creating a trainer class | 2.6, 2.9 | Add the class by hand, then give it its picture in the editor | No |
| X3 | Checking free space in the map header bank and other banks before saving | 2.7, 2.8, 2.10 | Read `pokecrystal.map`; free the bank first (G1) | No |
| X4 | Checking how many different sprites fit indoors | 2.8, 2.10 | Count by hand and look in the emulator | No |
| X5 | Special poses and scene animations for characters, beyond walking, standing and still | 2.9, 2.11 | Extra still sprites and `variablesprite` | No |
| X6 | Placing "free" library pictures in the game | 2.10, only if a full-screen picture is wanted | Connect by hand | No |
| X7 | Adding landmarks and editing the Town Map; confirmed: only the landmarks of existing maps can be chosen | 2.10 | By hand (G5) | No |

Scripts, dialogue, wild encounters and trainer parties are source text in this
repository and are not requested from the editor.


## Rules for every phase

These apply to every phase below and are not repeated there.

### Requirements

- Dialogue uses `<PLAYER>` and `<RIVAL>`: **the player chooses Silver's name**.
  This includes what Giovanni and Green call him.
- New text fits the text box and matches the original's tone.
- New moves in parties are legal in Generation II, as in Phase 1.8.1.
- New battles follow the curve in [BALANCE.md](BALANCE.md), as revised by 1.11: about level 68 on
  arrival in Kanto, 71–89 for the gym aces, 82–91 for the Elite Four rematch
  and 91–95 for Red. Silver is at 73 at Mt. Moon and 86 at the Indigo Plateau. New trainers add experience, so the curve is computed
  again.
- Defects are diagnosed to the root cause before they are fixed.

### QA

1. A new suite in `tools/qa/tests`, checked on the build before and after.
2. The full suite, `python3 tools/qa/run.py`, with its RAM layout check.
3. End-to-end play of each new quest in the emulator, with every branch:
   accept, decline, win, lose, full party and full Bag, leaving and
   returning, and saving and reloading in the middle.
4. Screenshots of every new map, sprite and picture.

### Save compatibility

- Expected class for every phase: **expected to be compatible — validation
  pending**. It becomes "fully backward compatible — validated" only after
  a battery save from the previous release loads, saves and reloads.
- Test saves (copies) at least: before the Elite Four, just after it, in
  Kanto with some badges, with 16 badges, after Red, and with Mewtwo and Mew
  caught.
- New flags start cleared. Each phase says what that means for a save that is
  already past that point.
- If a phase needs another save format, stop and ask, as `CLAUDE.md` says.


## Phase backlog

### Phase 2.0 — Narrative infrastructure audit

**Done.** Results: [NARRATIVE_AUDIT.md](NARRATIVE_AUDIT.md) and
[STORY_BIBLE.md](STORY_BIBLE.md).

- **Objective:** know what the engine can do and what it costs before any
  content is built. An audit: no gameplay change.
- **Functional requirements:** a decision for each of: conditional dialogue
  and branches; quest progress and flags; adaptive parties and results;
  the gifted Pokémon; new maps, tilesets, characters, trainer pictures and
  animations; visual variants; ROM and RAM; saves; Crystal Map Studio.
- **Encounters and quests:** none. Writes a story bible: timeline, what each
  character knows and when, and each quest's states.
- **Technical requirements:** measure the [baseline](#technical-baseline)
  again; confirm or drop G1 to G5; reserve flag ranges per phase; budget maps,
  sprites, pictures and text; check that candidate flags and saved bytes are
  0 in saves from every release since 1.8.0. Experiments stay out of the
  release code.
- **Assets:** a list per phase, with sizes.
- **Crystal Map Studio:** open the project, save one trial change in a copy,
  build and run it; confirm X1 to X7.
- **Dependencies:** phases 1.10.x committed.
- **Acceptance:** each topic is marked "exists", "needs a small helper" or
  "not feasible", with source references; budgets with numbers; D2, D5 and
  D9 have a recommendation.
- **QA:** the regression suite passes with no change.
- **Saves:** not affected.
- **Open:** D2; gives the first input for D1.

### Phase 2.1 — Targeted infrastructure and asset pilot

**Done.** Results: [NARRATIVE_AUDIT.md](NARRATIVE_AUDIT.md#what-phase-21-built).

- **Objective:** close only the gaps that 2.0 confirmed, and prove the route
  from Crystal Map Studio to the emulator. Skipped, or cut, if 2.0 finds less.
- **Functional requirements:** nothing new for the player.
- **Encounters and quests:** none.
- **Technical requirements** (each only if confirmed): G1, free space for map
  headers; G2, give and recognize the gifted Pokémon; G3, record knockouts.
  G4 waits for 2.11, but its feasibility test is here because it can change
  the New Island design.
- **Assets:** one trial character, one trial tileset copy and one small map,
  kept out of the release.
- **Crystal Map Studio:** the full [workflow](#steps-for-each-asset) once.
- **Dependencies:** 2.0.
- **Acceptance:** each helper has its own test; the number of new maps that
  fit covers the budget; the original ROM behavior is unchanged.
- **QA:** direct calls to the helpers (`callharness.py`); every way in and out
  of the PC and Day-Care for G2; the full suite.
- **Saves:** no symbol moves. No migration expected.
- **Open:** D5.

### Phase 2.2 — Silver: existing battles

**Done.** What was built, and what differs from the plan below:

- **He gloats when he wins.** The original game has words for it, but shows them
  only in Cherrygrove City: everywhere else the player blacks out at once. Now he
  comes back to the screen and says them (`RivalWonBattle`). Other trainers do not.
- Each battle has another greeting after a loss there, and a remark if he is
  beaten after winning. In Azalea Town he remembers Cherrygrove City, and in the
  Burned Tower any earlier win. His tone goes from contempt in Johto to teasing in
  Kanto.
- An older save has no history: it gets the normal greeting.
- **Crobat is said aloud** the first time at the Indigo Plateau.
- **Teams (D4).** Only the weekly battle at the Indigo Plateau changes: each time
  he is beaten, the next team swaps Magneton for Umbreon or back, at the same
  levels. A lost battle is retried against the same team. Mt. Moon keeps its
  team, so that a retry can be prepared.
- D3: a loss blacks out as before; only Cherrygrove City goes on.
- Both teams were fought 40 times by five teams at level 86, with TMs and no
  items: 30 won against each of them.
- Flags 261 to 276. Suites: `t_rival_*`.

- **Objective:** make Silver a rival worth remembering, and start his change
  in the battles that already exist. Their teams are rebalanced before, in
  phases 1.11.3 to 1.11.13.
- **Functional requirements:**
  - Keep the rebalanced teams recognizable: Gastly's and Zubat's lines,
    Magnemite's, Sneasel, Kadabra's, and the starter that beats the player's.
  - Dialogue that differs after an earlier loss.
  - Golbat becomes Crobat as a visible moment. Today it happens unseen:
    Golbat at Mt. Moon, Crobat at Indigo Plateau.
- **Encounters** (levels since 1.11):

  | Place | Ace | Provisional role |
  |---|---:|---|
  | Cherrygrove City | 5 | Contempt. The player can lose and go on |
  | Azalea Town | 21 | Strength is all that counts |
  | Burned Tower | 32 | First doubt after losing again |
  | Goldenrod Underground | 58 | Hates Team Rocket and what it stands for |
  | Victory Road | 67 | Asks why he loses; Lance's words remain |
  | Mt. Moon | 73 | First respect |
  | Indigo Plateau, Monday and Wednesday | 86 | Training partner. Crobat |

- **Technical requirements:** results as in
  [Remembering results](#remembering-results). Adaptive teams, if approved
  (D4), change items, moves or one member, never levels beyond the curve.
  Budget: 7 battles × 3 starters, times the number of variants. The lower
  DVs of `RIVAL2` (P2-AI-010b, deferred in 1.5.5) were raised to those of `RIVAL1` in 1.11.13.
- **Assets:** none new.
- **Crystal Map Studio:** none.
- **Dependencies:** 1.11.13, 2.0.
- **Acceptance:** each battle has a dialogue for a first try, an earlier loss
  and an unknown history; any adaptive party loads as written with legal
  moves; the results of 1.11 hold.
- **QA:** every battle with the three starters, won and lost, in the
  emulator; blackout and retry; the weekly rematch.
- **Saves:** battles already won stay won. A save after Mt. Moon sees the new
  dialogue at Indigo Plateau.
- **Open:** D3, D4.

### Phase 2.3 — Silver: new encounters

**Done.** Six new encounters. In all of them he is somewhere and the player
chooses to talk to him, so none can block the way. Outside its part of the
story, each place is as before.

| Place | When | What happens |
|---|---|---|
| Moomoo Farm's barn | After Olivine City, until the Radio Tower is cleared | He does not see why anybody feeds a sick Miltank. When it is healed, he leaves |
| Mt. Mortar, first floor | From Jasmine's badge until the Rocket hideout is cleared | He trains his team without rest. **Battle**, ace 52 |
| Mahogany's Pokémon Center | After the hideout, until the Radio Tower is cleared | He waits for his team to recover, refuses help, and asks a question |
| Underground Path | After Mt. Moon | He stands between a former Rocket and a Growlithe |
| Celadon's Pokémon Center | After Mt. Moon | He hears about Giovanni, and leaves |
| Fighting Dojo, Saffron City | After Mt. Moon, with four badges of Kanto | His team asked for another battle. **Battle**, ace 79 |

- The scenes of Kanto wait for Mt. Moon, where he says that they have not met for
  a while. The Underground Path also needs the Power Plant, as before.
- The battles can be refused, retried after a loss, and are fought once. In the
  Dojo he has Golbat or Crobat, as at the Indigo Plateau.
- 40 battles against each, with five teams and TMs: 35 won in Mt. Mortar at levels
  50 and 52 (his team is worn out, and the story says so), 25 in the Dojo at 77 and
  78.
- Each battle gives about one level to a single Pokémon. The tables of the
  difficulty model do not count them, since they are optional.
- Flags 291 to 307. Suites: `t_rival_mt_mortar`, `t_rival_dojo`, `t_rival_scene_*`.

- **Objective:** show the change between the battles, not only in them.
- **Functional requirements:** at least two scenes without a battle and one
  new battle in Johto, and the same in early Kanto (provisional numbers).
  Existing scenes at New Bark Town, Sprout Tower, Olivine City, the Rocket
  Base and Dragon's Den stay.
- **Encounters (provisional):** he watches a trainer care for a weak Pokémon;
  he refuses help, later asks a question; he defends a Pokémon from Rocket
  remnants; in Kanto he hears his father's name and leaves. Dragon's Den
  shows him training with patience.
- **Technical requirements:** callbacks and flags instead of new scene
  variables. Check the outdoor sprite list of each town. No scene may block
  the way.
- **Assets:** existing maps and sprite. At most one new emote or pose.
- **Crystal Map Studio:** character and trigger placement; X5 for a pose.
- **Dependencies:** 2.2.
- **Acceptance:** the main story can be finished without any optional scene;
  scenes in the wrong order never contradict each other.
- **QA:** each scene with and without the earlier ones; Johto played from
  Azalea to the Elite Four without a lock.
- **Saves:** Johto scenes already passed do not run late with old dialogue.
  Kanto scenes work without them.
- **Open:** D4.

### Phase 2.4 — Silver: the abandoned Pokémon

**Done.** It is a **Teddiursa** (D6).

- **Offered in Ilex Forest** at level 14, after his battle in Azalea Town and until
  the Burned Tower (D7). It can be refused; he stays and asks again. A full party
  changes nothing.
- **Offered again in Pewter City's Pokémon Center** at level 60, after Mt. Moon, to
  anybody who does not have it: those who refused, and saves that were already
  past Ilex Forest.
- A nickname can be given at once, and only then: the Name Rater refuses it.
- **What he says.** Before a battle, once each: that it will freeze; that it has
  become an Ursaring; where it is, if it is not in the party. After losing, once
  each: that it did not freeze, or that it beat his ace.
- **The end** is at the Indigo Plateau, any week, when it is in the party and has
  ever knocked out one of his: he admits that it was afraid of him. If it has not,
  he asks to see it fight. Afterwards he greets it.
- Stored, released or traded: he asks once, and nothing else changes.
- Flags 321 to 333, and `SPRITE_TEDDIURSA`. The shared scripts are in
  `engine/events/rivals_mon_scripts.asm`. Suites: `t_teddiursa_*`, `t_rivals_mon*`.

- **Objective:** the heart of Silver's arc: the Pokémon he threw away proves
  him wrong.
- **Functional requirements:** dialogue for accepting, declining, bringing it
  along, using it against him, knocking out one of his Pokémon, evolving it
  when possible, beating his ace with it, and his final acknowledgement.
  It is the original gifted Pokémon that counts, in any evolved form.
- **Quest (provisional):** offered → (declined → offered again) → owned →
  brought → fought → knocked out one → beat the ace → acknowledged. Steps can
  be skipped; the best one reached decides the dialogue. The last step stays
  possible at the repeatable Indigo Plateau battle and in 2.12.

  | Candidate | For | Against |
  |---|---|---|
  | Teddiursa | Looks harmless, evolves into a strong Ursaring, one simple step | Already wild in Dark Cave |
  | Smeargle | The most "useless" to Silver | Does not evolve; Sketch makes balance unpredictable |
  | Larvitar | The greatest potential | Hardly "weak"; Tyranitar can dominate; evolves late |
  | Tyrogue | Rejected for its stats, which decide how it evolves | Kiyo already gives one; three results to write for |
  | Togepi | A baby that needs friendship, the theme of the story | The story already gives a Togepi Egg; weak against his ace |

  Recommendation: **Teddiursa** (D6).
- **Technical requirements:** G2 and G3, with the
  [cases listed above](#recognizing-the-gifted-pokémon).
- **Assets:** none required. Optional small sprite; Pokémon icons work as
  overworld sprites, always in the red palette.
- **Crystal Map Studio:** placement only.
- **Dependencies:** 2.1 and 2.3.
- **Acceptance:** another Pokémon of the species never triggers the dialogue;
  the original does after evolution, a nickname given at the gift (if the
  design allows one), the PC, the Day-Care and a save; no state is a dead end.
- **QA:** the matrix of species, evolved forms, trainer ID and name, party
  and PC; every way of knocking out; full party; declining twice.
- **Saves:** the offer needs a second place for saves past the first one, in
  Kanto. No new saved structure.
- **Open:** D5, D6, D7.

### Phase 2.5 — Blue and Red: expanded lore

**Done.** Text and flags only. Red, his battle and Mt. Silver are as before.

- **Blue after his badge:** on Route 22, where he battled Red twice, and in Red's
  room, where a game has been on pause for three years. Each is seen once. His gym
  always has him, and before the badge nothing about him changes.
- **After Red is beaten**, Blue, Prof. Oak and Red's mother know it. Nobody can say
  why Red is there.
- **Memories of Red, each told once:** Brock, Misty, Lt. Surge and Blaine after
  their badges, Mr. Fuji, the receptionist of Silph Co., Prof. Oak and a former
  Rocket. Daisy and Red's mother talk about Blue.
- **The way into Phase 2.7:** after the Machine Part, the former Rocket of Celadon's
  Game Corner says that somebody offered him his old job.
- An older save that has beaten Red is recognized: Red is gone from Mt. Silver
  until the next Hall of Fame. If the player has been there again since, the
  game cannot know, until Red is beaten again.
- Flags 351 to 370. The texts are in `engine/events/kanto_memories.asm`. Suites:
  `t_memories_*`.

- **Objective:** make Kanto remember what happened three years ago.
- **Functional requirements:** Blue in more places, before and after his
  battle; people who tell what Red did, each from their own view. Red never
  speaks, and his battle and Mt. Silver do not change.
- **Encounters (provisional):** Blue at Cinnabar (existing), Pallet Town,
  Viridian Gym and once with the player during 2.7. Red in the words of his
  mother, Prof. Oak, Gym Leaders, former Rockets and Blue. The account at
  Celadon and Saffron leads into Team Rocket's story.
- **Technical requirements:** text and flags only. Blue's move from Cinnabar
  to his gym must keep working; scenes never hide him while his badge is
  still needed.
- **Assets:** existing sprites. Outdoor sprite lists may need one place.
- **Crystal Map Studio:** character placement, outdoor lists.
- **Dependencies:** 2.0. Independent of Silver's phases.
- **Acceptance:** the Earth Badge can always be won; Red's scene is identical.
- **QA:** Blue's states before and after Cinnabar, his battle, and 16 badges.
- **Saves:** works at any point of Kanto, with lines for saves that have
  already beaten Blue or Red.
- **Open:** none.

### Phase 2.6 — Green: the mysterious trainer

**Done.** She appears as "GIRL" and, in battle, as "TRAINER ???": nobody says her
name yet (D8).

- **Silph Co., first floor,** from any save in Kanto: she comes down from the
  offices and leaves. Then the guard finds a drawer open, of the Cinnabar
  laboratory, and asks if the player saw anybody.
- **The roof of Celadon Mansion,** with five badges of Kanto: she watches the Game
  Corner. She knows what the player told the guard. **Battle**, which can be
  refused and tried again; afterwards she gives the first clue for 2.7.
- **Her team** is the reference team, with Generation II moves: ace 83, or 88 with
  16 badges. Five teams won 27 of 40 battles against each, with TMs.
- When she wins, she comes back to the screen to say something, as the rival does.
- Blue recognizes her from the player's words, and does not say her name.
- `GREEN` is trainer class 68, the last one, and `SPRITE_GREEN` is `$67`. A picture
  was moved out of "Pics 3" to make room for her picture's pointer; there is room
  for more classes now.
- **Her look** (second version, asked for by the project owner): the picture is based
  on the game's own picture of Whitney, with green clothes and brown hair; the
  walking sprite is new. She is the only character with two palettes, brown above
  and green below: see [artwork/green](../artwork/green/v2/README.md).
- Flags 381 to 388. Suites: `t_green_*`.

- **Objective:** a third view of Kanto's past, and the player's way into the
  Rocket story.
- **Functional requirements:** first meeting, a second meeting and a battle;
  independent, playful, experienced; clearly after something. Not a
  love interest or a helper who solves things.
- **Encounters (provisional):** seen leaving a place that has just been
  searched; tests the player in battle; shares the first clue. Returns in 2.7
  to 2.11 as rival investigator and occasional ally (dialogue and events; the
  engine has no double battles).
- **Technical requirements:** one trainer class with name, picture, palette,
  DVs, AI, music and party; one overworld sprite. Reference team with
  Generation II moves and no Mega Evolution. Growing versions follow the
  curve; the last one sits near the Elite Four rematch.
- **Assets:** walking sprite (16×96), battle picture (56×56, two colors
  besides black and white). Drawn for this project, not copied from Let's Go.
- **Crystal Map Studio:** character and trainer picture; X2.
- **Dependencies:** 2.1 for the asset route, 2.5 for the shared past.
- **Acceptance:** recognizable at game size in every direction; battle
  picture and palette correct; losing to her does not block anything.
- **QA:** sprite on every map group where she appears; battle won and lost.
- **Saves:** the first meeting is available from any Kanto save.
- **Open:** D8.

### Phase 2.7 — Team Rocket I: the investigation

**Done.** After the battle with Green and the Machine Part, she waits on the roof of
Celadon Mansion and asks for help. Three clues, in any order:

| Clue | Where | What happens |
|---|---|---|
| Power | Power Plant | The generator loses power at night. The night engineer (battle) admits that a cable goes south, into the sea |
| People | The house of a scientist's wife, Lavender Town | His letters are not his. The mail carrier (battle) brings the same to eleven families; the paper is full of volcanic ash |
| Equipment | Silph Co. | The guard lets the player go up to the storeroom: a grunt and an executive (battles). Six glass tanks, big enough for a person, left by boat |

- **Green repeats** what is known and what is missing, every time.
- **The end:** she understands that it is Cinnabar Island, under the burned
  laboratory, and says her name. If the player has met Blue there, he comes too.
  She leaves to look for the door, so the story can rest here until 2.8.
- **New map:** `SILPH_CO_2F`, number 16 of Saffron's group. That number is final once
  released.
- **Battles:** engineer 81, mail carrier 81, grunt 81, executive ace 85. Five teams
  won 36 of 40 battles against the executive at levels 82 and 87, and all 30 against
  the others.
- Flags 411 to 423. The longer scripts are in `maps/rocket_investigation.asm`.
  Suites: `t_rockets_*`, with the six orders played from start to end.

- **Objective:** a reason to explore Kanto beyond its badges.
- **Functional requirements:** missing scientists, stolen equipment,
  suspicious people in several towns, and clues that connect.
- **Starting point in the game:** the executive disbands Team Rocket at the
  Radio Tower and says Giovanni is on "solo training"; a grunt steals the
  Machine Part; people in Celadon and Saffron remember the old hideout and
  Silph Co. The new story continues these and contradicts none.
- **Quest (provisional):** first clue from Green → three investigations in any
  order (power, people, equipment) → they point to a hidden laboratory (2.8).
  Candidates: Power Plant, Silph Co., Cinnabar, Lavender. Grunts, scientists
  and one executive as battles.
- **Technical requirements:** one flag per clue and a count by checks, so
  order does not matter. Opens after the Elite Four and the Machine Part.
  Someone repeats what is known and what to do next.
- **Assets:** existing Rocket and scientist sprites; one or two small interiors.
- **Crystal Map Studio:** maps, events; X3.
- **Dependencies:** 2.6.
- **Acceptance:** all six orders work; the player can always find the next
  step; badges and the Machine Part quest are not affected.
- **QA:** each order, each clue left halfway, and the S.S. Aqua and Magnet
  Train routes.
- **Saves:** starts in any save past the Machine Part, also with 16 badges.
- **Open:** D10.

### Phase 2.8 — Team Rocket II: laboratories and headquarters

**Done.** Two places, five maps, after the investigation of 2.7.

- **The laboratory under Cinnabar Island** (`CINNABAR_LAB_B1F`, `B2F`). Green waits by
  a cave in the cliff. Six tanks hold copies of Pokémon made from the old Mewtwo
  research; one is empty and says "150-B. No armor for it yet". Dr. Voss, beaten,
  opens the room of three scientists, among them the husband of Lavender Town. At
  home, his wife gives a PP Up.
- **The headquarters under the Game Corner of Celadon City** (`CELADON_HIDEOUT_B1F` to
  `B3F`). The switch is behind the poster that always said "There's nothing!". Two
  switches move three doors. The executive of Silph Co. stops the player on the
  second floor, and on the third is the one who disbanded Team Rocket in the Radio
  Tower.
- **The end:** a voice on a speaker. Giovanni is back, and was never there. Green
  leaves to tell Blue "and somebody else". The story rests here until 2.9.
- **Safe to leave:** every stair works both ways and an Escape Rope works in all
  five. The doors return to their first state when the player goes back to the
  Game Corner. `t_headquarters_maps` tries every state of the doors from every place
  that can be reached: there is always a way out, and the way down always needs
  both switches.
- **Battles:** grunts and scientists 81 to 84, Dr. Voss ace 86, the executives 87 and
  89. Five teams won 17 of 20 against Dr. Voss and 25 of 30 against each executive,
  at levels 84 and 87, starting with full health.
- **Existing tilesets.** The Game Corner's got one more block, stairs, with four tiles
  copied from another tileset.
- Map numbers 14 and 15 of Cinnabar's group and 27 to 29 of Celadon's are final once
  released. Flags 461 to 489. Suites: `t_headquarters_*`.

- **Objective:** find what Team Rocket is rebuilding, and for whom.
- **Functional requirements:** a secret laboratory and an underground
  headquarters, with exploration, environmental storytelling, optional rooms
  and stronger Rocket trainers.
- **Quest (provisional):** laboratory → rescued scientist and Mewtwo's
  research → headquarters → last executive → Giovanni is back (2.9).
- **Technical requirements:** about 4 to 8 maps, which needs G1. Every puzzle
  can be reset by leaving. A way out from every room.
- **Assets:** one laboratory tileset and one headquarters tileset, as copies
  of existing ones where possible; machines, tanks, documents; optional
  animated tiles; a scientist or executive variant if needed.
- **Crystal Map Studio:** maps, tilesets, collisions, warps, animated tiles;
  X3, X4.
- **Dependencies:** 2.7, G1.
- **Acceptance:** every warp works in both directions; a reachability check
  like the one in `tools/kanto_caves` passes; no soft lock.
- **QA:** the reachability check, battles, blackout, Dig and Escape Rope
  inside, saving in each map.
- **Saves:** saving inside a new map and loading it with the next release must
  work, so new map numbers are final once released.
- **Open:** D10.

### Phase 2.9 — Giovanni: the Rocket legacy

**Done.** In battle he is "BOSS GIOVANNI", with the music of Kanto's Gym Leaders.

1. **Green, in the Game Corner**, once the headquarters are empty: somebody saw a man in
   a dark suit at Tohjo Falls, with a radio.
2. **Tohjo Falls**, the island in the upper pool. No battle. He heard Johto's Radio Tower
   call him and did not answer. He lists what he lost (a company, a gym, one Pokémon)
   and leaves out his son. He offers a job, and remembers the answer. He names the place: his office.
3. **His office** (`CELADON_HIDEOUT_B3F`). He paid for Mewtwo. Silver arrives, asks what
   he lost that day, hears the same list, and says that he is his father. He does not
   take the battle, since it would be about Giovanni again; he heals the player's team.
   If the Teddiursa is in the party, one more exchange, with two versions: before and
   after Silver admitted that he was wrong.
4. **Battle:** Persian, Dugtrio, Nidoqueen, Marowak, Nidoking and Rhydon, ace 94, with
   two Full Restores. Five teams won 25 of 40 at level 87 and 30 of 40 at level 90, with
   full health and no items. A loss can be retried: a short greeting, and Silver heals
   the team each time. He has words when he wins.
5. **After it:** "They kept looking at you. You never looked back." Silver will tell
   Prof. Elm himself that he stole his first Pokémon, and look after the copies.
   Giovanni leaves a Master Ball that he had bought for Mewtwo, and no apology (D11).
6. **Traces:** Elm's aide, Dr. Hale, Blue, Green's last words, and the photograph gone
   from the desk.

- **If Mt. Moon has not happened**, Silver has his own lines here and sends the player
  there, where he greets with other words. After this scene he is no longer in Celadon's
  Pokémon Center.
- `GIOVANNI` is trainer class 69 and `SPRITE_GIOVANNI` is `$68`. His picture and sprite
  are redrawn from Red and Blue's (`artwork/giovanni`). A picture has two colors besides
  black and white; the red R is a third, with the technique of Green's hair
  (`_CGB_BattleColors`). On the map his suit is black.
- The end depends on New Island only in one thing: nobody says what the ring on the map
  of his office is.
- Flags 541 to 553. Scenes and texts are in `maps/giovanni.asm`. Suites: `t_giovanni_*`.

- **Objective:** the main antagonist of Kanto, and the end of Silver's
  conflict with his father.
- **Functional requirements:** at least two encounters; his motives after his
  defeat; what he did to create Mewtwo; a hard battle; the confrontation with
  Silver, in which **Silver chooses responsibility by himself**.
- **Encounters (provisional):** a voice or a figure in 2.8; the meeting at the
  headquarters with Silver, and the battle; a last scene after New Island in
  which he accepts, or refuses, what he lost.
- **Technical requirements:** a trainer class and overworld sprite (there are
  none in Crystal). Ground-based team of six at Generation II rules. That he
  is Silver's father is not said in Crystal; his lines and Silver's reveal it.
  Silver's lines depend on his path and on the abandoned Pokémon.
- **Assets:** walking sprite, battle picture; his office.
- **Crystal Map Studio:** character, picture, office; X2, X5.
- **Dependencies:** 2.3, 2.8. Uses 2.4 if done, and works without it.
- **Acceptance:** the scene makes sense with every history of Silver,
  including unknown; a loss can be retried; the story is clear without
  optional documents.
- **QA:** scene matrix of Silver's results and the gifted Pokémon's states;
  battle won and lost.
- **Saves:** if Silver's Mt. Moon battle has not happened, Silver's scene
  waits or has its own version.
- **Open:** D11.

### Phase 2.10 — New Island I: the island

**Done.** Approved by the project owner (D1). Five maps in the Fast Ship's group, 13 to 17.

1. **Vermilion City's port.** After Giovanni, a ferryman and his Lapras have a letter for
   the player: no name, and a ring in the open sea. Green's last words point to him.
   The crossing is free and can be repeated, both ways.
2. **`NEW_ISLAND`:** a rock with a fortress, always at night, under a storm that does not
   move.
3. **`NEW_ISLAND_1F`:** the hall. Three strong trainers got letters, too. The great door at
   the end has no handle and does not open: it is the door of 2.11.
4. **`NEW_ISLAND_B1F`:** the laboratory. Four notes, by somebody who signs "F.": the first
   word of 150 was "WHY", the man who paid answered "TO WIN", and one night F. turned
   the lock off and went home to a town with a tower. The way down asks for that first
   word. The answer can be tried again at no cost.
5. **`NEW_ISLAND_B2F`:** six open tanks and an empty suit of armor. **Dr. Mercer**, ace 93,
   until a voice in his head tells him, politely, that he may go.
6. **`NEW_ISLAND_2F`:** a gallery over the arena, which opens then. Something tall, in
   armor, speaks once: it is the second one, it was taught not to ask, and it will
   open the door when it knows what to say. The storm stops.
7. **Mr. Fuji** tells the rest: "I opened one door. I thought that one was enough."

- **The end is complete without 2.11:** the island is quiet, the trainers go home, and the
  door has a reason to be shut.
- **D12, settled:** the one on the island is **another**, 150-B, the one that the label in
  Cinnabar's laboratory named in 2.8. The Mewtwo of Cerulean Cave and Mew's quest are not
  touched, in any save.
- **Battles:** trainers 86 to 88. Five teams won 28 of 40 against Dr. Mercer at levels 87 and
  90, with full health and no items. Naomi, Elias, Nolan and Ivor cannot be avoided.
- **Existing tilesets and sprites**, with the big Lapras of the decorations.
- `LANDMARK_NEW_ISLAND` is `$60`, after the S.S. Aqua. `RegionCheck` and the cursor of the
  Town Map and of the Pokégear know it. The cursor cannot come back to it, since it is
  not in the list of Kanto.
- Flags 833 to 849. Suites: `t_new_island_*`. The ferry's scenes are in
  `maps/new_island.asm`.

- **Objective:** a place worth the journey, which tells Mewtwo's origin.
- **Functional requirements:** the sea around it, the island, the fortress,
  the laboratory and the arena. Mewtwo's independence from Giovanni.
- **Quest (provisional):** invitation or coordinates from 2.9 → crossing →
  fortress and laboratory with its records → the arena stays closed until
  2.11. In a release without 2.11, the ending of this phase must be complete.
- **Continuity:** the Cinnabar journal (Mew's quest) already tells that Mew
  gave birth to Mewtwo. New Island adds to it. Mew's quest needs Mewtwo to be
  caught in Cerulean Cave and must keep working.
- **Technical requirements:** about 5 to 8 maps, G1. The crossing must be
  repeatable. If it has its own landmark, append it after the S.S. Aqua and
  adapt the Pokégear (G5); otherwise reuse one. A Fly point is not planned.
- **Assets:** fortress and laboratory tilesets, sea and storm, cloning tanks;
  optional animated tiles.
- **Crystal Map Studio:** maps, tilesets, connections; X3, X4, X6, X7.
- **Dependencies:** 2.9.
- **Acceptance:** the island can be entered and left at any time; saving there
  is safe; the map and radio of the Pokégear work.
- **QA:** reachability, Fly, Dig, Escape Rope and Teleport, Surf at the edges,
  day and night, caught location of a Pokémon caught there.
- **Saves:** new landmark and map numbers are final once released.
- **Open:** D1, D12.

### Phase 2.11 — New Island II: clones and Mewtwo

**Done.** One more map, `NEW_ISLAND_ARENA`, number 18 of the Fast Ship's group.

1. **The door opens** once Mr. Fuji has told his part. The ferryman remembers him, and brings
   a second letter: "COME". Silver waits at the door and heals the team; Green watches from
   the gallery.
2. **The six copies**, led by 150-B (`MEWTWO_COPIES`, trainer class 70): Pikachu,
   Wigglytuff, Ninetales, Venusaur, Blastoise and Charizard, 91 to 93. They could leave
   and stayed.
3. **Armored Mewtwo**, level 100. No ball holds it and nobody can run. Then the armor
   breaks, and it asks its question: "If I'm not strong… who stays?"
4. **Mewtwo without the armor**, level 85, as itself. It can be caught; if it is knocked out
   or the player runs, it waits.
5. **After that first battle it sends the copies into the world.** Silver wanted to take them
   home. Giovanni came as far as the door, and asked if it had said anything about him.

**Armored Mewtwo's base stats**, set by the project owner after Pokémon GO's:

| | HP | Attack | Defense | Sp. Atk | Sp. Def | Speed | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mewtwo | 106 | 110 | 90 | 154 | 90 | 130 | 680 |
| Armored Mewtwo | 106 | 75 | 150 | 100 | 150 | 99 | 680 |

It is pure Psychic, with Psychic, Thunderbolt, Ice Beam and Recover. The stats are loaded before
the game calculates those of the enemy, so they count in every turn.

**Forms** (`engine/pokemon/forms.asm`; this settles G4 and D9). They are not species, so the
Pokédex still has 251.

- Armored Mewtwo is the MEWTWO of a `BATTLETYPE_ARMORED` battle. Nothing else reads its data.
- An enemy is a copy against `MEWTWO_COPIES` or in a `BATTLETYPE_COPY` battle.
- **A copy of the player is known by the place where it was caught**, `LANDMARK_COPY` (`$7d`),
  a value that no Pokémon had before. So it stays a copy in the party, the PC and a save, with
  no new saved data. The Poké Seer says "NEW ISLAND".
- The pictures are the species' own frames with marks, front and back, so their animations
  and shiny colors work as they are (`artwork/clones`).
- Not covered: the Hall of Fame, the trade and evolution animations and the printer show the
  normal picture. A copy of Pikachu that evolves looks like any Raichu. Eggs are normal.

**In the wild**, once free: 8% of the encounters in these places, and 10% of them are shiny.

| Copy | Kanto | Johto | Levels |
|---|---|---|---|
| Charizard | Victory Road | Route 45 | 60–63 |
| Blastoise | Route 20, surfing | Lake of Rage, surfing | 60–63 |
| Venusaur | Route 14 | Ilex Forest | 60–63 |
| Pikachu | Route 2 | Route 38 | 55–58 |
| Wigglytuff | Route 3 | National Park | 55–58 |
| Ninetales | Route 7 | Route 37 | 58–61 |

- Five teams won 28 of 40 against the copies at levels 87 and 90, and 37 of 40 against the
  armor, with full health and no items.
- Flags 900 to 910. Suites: `t_arena_*`, `t_copies_*`.

- **Objective:** the climax: Mewtwo decides what it is, apart from Giovanni.
- **Functional requirements:** Armored Mewtwo and clone Pokémon with their
  own looks, only in this event; battles against clone teams led by Mewtwo; a
  hard last encounter and a chance to capture it; parts for Silver, Green,
  Giovanni and Team Rocket.
- **Quest (provisional):** clone battles → Armored Mewtwo, which cannot be
  caught → the armor breaks → the final encounter, catchable → epilogue.
- **Mewtwo already in the game:** Cerulean Cave has one at level 70, and many
  saves have caught it. The options are in D12. In every one, the cave's
  Mewtwo is **not removed** and Mew's quest is kept.
- **Technical requirements:** G4, or palettes only. Clone teams are trainer
  battles, so the clones cannot be caught. A battle against a Pokémon that
  cannot be caught needs its own rule for Poké Balls. The final encounter
  uses the fork's rule: it leaves only when caught, after a knockout or
  fleeing it can be tried again.
- **Assets:** Armored Mewtwo front; clone fronts or palettes (start with the
  three Kanto starters' final forms and up to three more); a Mewtwo overworld
  sprite, for which [a candidate exists](../artwork/mewtwo/v1/mewtwo.png).
- **Crystal Map Studio:** Pokémon looks, palettes and animations; X1, X5.
- **Dependencies:** 2.1 (test of G4), 2.10.
- **Acceptance:** normal Mewtwo and the normal species look the same
  everywhere else; no variant stays after any end of the battle; Mewtwo can
  always be tried again.
- **QA:** every end of the battle (caught, knocked out, fled, lost); pictures
  after Transform, Substitute and switching; Pokédex; type tags; Mew's quest
  before and after.
- **Saves:** tested with Mewtwo caught, not caught, and Mew caught.
- **Open:** D9, D12.

### Phase 2.12 — Silver: endgame rematch

**Done**, in the Pokémon Center of the Indigo Plateau. The place in Ilex Forest was left
out: it needs a player who accepted the Teddiursa.

1. **Where he is:** with 16 badges he stands beside the way to the Elite Four and waits to
   be talked to. His ambush of Mondays and Wednesdays ends. Until he is beaten he is
   there every day; after that he spends Tuesdays and Thursdays in Dragon's Den, with
   new words.
2. **The battle:** Sneasel, Crobat, Gengar, Alakazam and his starter (97), with Magneton
   or Umbreon in turns, levels 93–97, all with items and legal moves, and no items of
   his own to use. Once a day after the first win; a loss can be retried at once. Five
   teams at level 90, with full health and no items, won 9 of 15, against 4 of 5 for
   Giovanni and 2 of 5 for Red: a small sample.
3. **What he says before it** depends on Mt. Moon, on the weekly battle (Crobat) and on
   Giovanni. If the player never went to Mt. Moon, he waited there for days.
4. **The end of his arc:** he waits to get angry, and nothing comes. After Giovanni, he
   has nothing to write in his father's list; before, he tells about the night when he
   left the starter's ball open, and gives nothing away. "You can sit with us. I guess."
5. **Teddiursa:** the scenes of 2.4 play before and after the battle, so he can still
   admit there that he was wrong.
6. **Mt. Moon** closes if it was still open, so that the earlier battle cannot come after
   this one. What it opens (Pewter City, Celadon City, the Underground Path, the
   Fighting Dojo and Dragon's Den) opens all the same.

The original scope follows.

- **Objective:** the last battle between equals, and the end of his arc.
- **Functional requirements:** an advanced, repeatable battle after 16 badges;
  respect and friendship; acknowledgement of the abandoned Pokémon if it is
  still pending.
- **Encounters (provisional):** at the Indigo Plateau, or another place he
  chooses. Decided by the project owner: the strongest team of the game, ace about 97,
  above Giovanni (94) and Red (95), always with legal moves.
- **Technical requirements:** the badge check of Phase 1.8.3; full team with
  items, Crobat, and the starter variant.
- **Assets:** none. Decided: he keeps his present picture, with new dialogue.
- **Crystal Map Studio:** none.
- **Dependencies:** 2.4, 2.9.
- **Acceptance:** 16 badges alone open the battle; dialogue follows the
  storylines finished so far, and does not reveal those that are not.
- **QA:** 15 and 16 badges; the three starters; the matrix of storylines.
- **Saves:** available at once in saves with 16 badges.
- **Open:** D4.

### Phase 2.14 — The Trine Isles

**Done.** Asked for by the project owner, for the middle of the game. It takes its theme from
the second film (three birds out of balance, a guardian of the sea), with an original story,
places, characters, dialogue and artwork.

1. **The hook:** after Jasmine, James, a sailor in Olivine City, battles the player (ace:
   Donphan 46) and offers the boat. The flag of her badge is all he needs, so he is also there
   in older saves.
2. **The isles:** seven outdoor maps of 28×24 blocks joined by the sea, with four tilesets of
   their own. Each isle has an outer map with grass and an inner one with different ground:

   | Isle | Ground inside | Puzzle | Wild Pokémon inside | Agents |
   |---|---|---|---|---|
   | Ember (west) | Lava rock | Ledges that only go down | Fire, Ground and Rock | Marlo (Water), Amos (Electric) |
   | Rime (north) | Ice, and a lake | Sliding on ice, then Surf | Ice; Water in the lake | Cole (Fire), Bram (Steel) |
   | Spark (east) | A plain struck by lightning | Three levers, three shutters | Electric | Otto (Rock), Jorn (Ice) |

3. **The birds** (48) are calmed in battle, not caught: balls do not reach them, and the
   player cannot run. A Poké Doll or a loss leaves them there for another try.
4. **Meridian:** with the three birds calm, the guard leaves the station. Two agents and the
   director, Vesper, are inside; then the player turns off the Tide Engine.
5. **The song:** the stones on the isles give the order of the notes, thunder, fire, ice and
   thunder. Lugia ends the storm and leaves. The keeper of the isles gives a Mystic Water and
   points to Cianwood City and the Whirl Islands, where the Lugia to catch still is.

- **Surf** is needed for Rime Lake and to go from isle to isle, and Jasmine's badge does not
  prove that the player has it.
- **Saves:** new flags 961–991 only. No RAM or SRAM symbol moved.
- **Art:** the agents' and Vesper's pictures and sprites are new, made from Crystal's own
  trainers; Articuno, Zapdos and the bells have new map sprites.
- **Tests:** `t_trine_isles`, nine parts.

### Phase 2.13 — Integration and release

- **Objective:** one story from Cherrygrove to New Island, ready to release.
- **Functional requirements:** no new content. Consistent dialogue, credits
  for artwork, and a player guide without spoilers in the README.
- **Encounters and quests:** all, in the recommended order and in the most
  different one that the game allows.
- **Technical requirements:** new measurement of all capacities; new curve in
  BALANCE.md; trial assets removed. Released flags keep their numbers, even if
  they are no longer used.
- **Assets:** corrections only.
- **Crystal Map Studio:** the project opens with no new problems.
- **Dependencies:** all phases included in the release.
- **Acceptance:** a complete playthrough and an upgraded save finish every
  quest; all 251 Pokémon can still be obtained.
- **QA:** full and slow suites; saves of every earlier release; IPS patch
  checked.
- **Saves:** the final class is stated in the release notes.
- **Open:** D2.


## Open design decisions

| ID | Question | Recommendation | Needed before |
|---|---|---|---|
| D1 | Does New Island belong in Crystal or in a possible Pokémon Emerald project? The other movie concepts are not planned for Crystal | No technical reason against it ([2.0](NARRATIVE_AUDIT.md#input-for-the-open-decisions)). **Approved** by the project owner in 2.10 | 2.10 |
| D2 | One 2.0.0 release at the end, or a release for each storyline? | Several, one per finished story: 2.1–2.4, 2.5–2.6, 2.7–2.9 with 2.12, and New Island if approved. Version numbers decided then | 2.2 release |
| D3 | After losing to Silver: blackout and retry, or go on? | **Decided: today's behavior**, go on only at Cherrygrove. He gloats when he wins | 2.2 |
| D4 | How far do Silver's teams adapt? | **Decided:** items, moves or one member, in Kanto and the endgame only. Never weaker as a punishment or much stronger after player wins | 2.2 |
| D5 | How is the gifted Pokémon recognized, and may it count as traded? | Trainer ID 02002 and the rival's name (option A), tried in 2.0. It counts as traded | 2.1 |
| D6 | Which species? | **Decided: Teddiursa** | 2.4 |
| D7 | When is it offered, and again for later saves? | **Decided:** between Azalea and Goldenrod, in Ilex Forest; again in Kanto, in Pewter City | 2.4 |
| D8 | Green's name in the game, her look, and what she knows about Red and Blue | **Decided:** "GREEN"; she says it at the end of 2.7. Her look was approved in 2.6 | 2.6 |
| D9 | Clones: new pictures or palettes? Can the player own one? | **Settled in 2.11 by the project owner:** the species' own pictures with marks, as in the first film, front and back. Yes: they are freed and can be caught in the wild, shiny too | 2.11 |
| D10 | Where are the laboratory and headquarters, and do they need badges? | **Decided:** no badge beyond those of the battle with Green. Under Cinnabar Island, and under Celadon's Game Corner | 2.7 |
| D11 | What happens to Giovanni? | He leaves without a redemption; Silver does not forgive him yet | 2.9 |
| D12 | Is New Island's Mewtwo the one in Cerulean Cave, or another? | **Settled in 2.10:** always another, 150-B. The cave's Mewtwo and Mew's quest do not change | 2.10 |


## Technical risks

| ID | Risk | Effect | Response |
|---|---|---|---|
| R1 | Only 6 map headers fit in bank `$25` | Rocket and New Island maps do not build | G1 in 2.1, before map work. Tried in 2.0 with 40 maps |
| R2 | Bank space is scattered, and picture banks are nearly full | Build fails late | Budgets in 2.0; own sections; check the map file at every phase |
| R3 | Flags or bytes that look unused are set in some saves | Quests start in a wrong state | Checked in 2.0 for every release since 1.8.0: all 0 |
| R4 | A new landmark in the middle of the list | Pokémon already caught show a wrong place | Append only |
| R5 | Maps or flags renumbered after a release | A save made there breaks | Final once released |
| R6 | The gifted Pokémon is mistaken for another, or lost | Silver's story breaks | Name and ID, neutral dialogue, no dead end |
| R7 | A visual variant leaks into normal battles | Wrong pictures or colors | Clear at every end of battle; tests |
| R8 | Many histories multiply dialogue and tests | Contradictions, late bugs | Few states per quest; "unknown" is neutral; test matrix |
| R9 | More trainers give more experience | The curve of 1.8.4 and 1.9.3 shifts | Compute the model again in each battle phase |
| R10 | New scenes on required paths | Progression locks | Optional scenes never block; end-to-end play |
| R11 | Sprite limits, outdoors and indoors | Characters drawn wrong | Crystal Map Studio's lists outdoors, count indoors |
| R12 | A second Mewtwo conflicts with Mew's quest or existing saves | A quest closes or a legendary is lost | D12 before 2.10; tests with each state |
| R13 | The scope is large | Unfinished story | Phases complete by themselves; stop after any one |
