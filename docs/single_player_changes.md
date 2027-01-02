# Single-player changes (fork roadmap)

This fork changes Pokémon Crystal so the whole Pokédex can be completed in one
single-player save, without trading, linking or another game version, while
keeping the original Generation II feel.


## Roadmap

| Phase | Scope | Status |
|---|---|---|
| 1 | Missing species in the wild, legendary and gift events, GS Ball | Done |
| 1.3 | Single-player evolutions and the Goldenrod evolution shop | Done |
| 1.4 | Seafoam Islands and Cerulean Cave from Red, with Articuno and Mewtwo | Done |
| 1.5 | Friendship: visible value, evolution notice, Soothe Bell, daily haircuts, Friend Ball | Done |
| 1.6 | Mew event on Cinnabar Island; all 251 Pokémon obtainable | Done |
| 1.7 | All five Johto legendaries before the Elite Four; Silver Wing side quest in Cianwood | Done |
| 1.7.1 | Eleven more species in Johto's wild before the Elite Four | Done |
| 1.7.2 | The eight baby Pokémon in Johto's wild before the Elite Four | Done |
| 1.5.1 | P0: engine stability and save integrity (inherited bugs, see [UPSTREAM_BUG_AUDIT.md](UPSTREAM_BUG_AUDIT.md)) | Done; save shutoff fix blocked pending approval |
| 1.5.2 | P1: capture and Poké Ball fixes | Done |
| 1.5.3 | P1: battle engine and held item fixes | Done; Battle Tower Spikes deferred |
| 1.5.4 | P1: evolution, friendship and progression fixes | Done |
| 1.5.5 | P2: trainer AI fixes | Done; RIVAL2 DVs changed in 1.11.13 |
| 1.5.6 | P2: visual and audio fixes | Done; bird sprite and two PNG fixes deferred |
| 1.5.7 | P2: final regression audit | Done |
| 1.8 | Shiny Pokémon: 10% wild, 14% starters, gifts, legendaries and Eggs ([SHINY_SYSTEM.md](SHINY_SYSTEM.md)) | Done |
| 1.8.1 | Kanto route trainers rebalanced for after the Elite Four ([KANTO_TRAINERS.md](KANTO_TRAINERS.md)) | Done |
| 1.8.2 | Kanto gyms rebalanced above the route trainers ([KANTO_GYMS.md](KANTO_GYMS.md)) | Done |
| 1.8.3 | Elite Four rematch teams after all 16 badges | Done |
| 1.8.4 | Post-Elite Four difficulty curve validated; early Kanto gyms lowered ([BALANCE.md](BALANCE.md)) | Done |
| 1.9.1 | Party-wide experience: non-participants get 60% ([PARTY_EXP_SHARE.md](PARTY_EXP_SHARE.md)) | Done |
| 1.9.2 | Party EXP option (OFF/25/50/60/100%) and redesigned Exp. Share (100% to its holder) | Done |
| 1.9.3 | Progression with the party share analyzed and regression tested; Party EXP default 25% ([BALANCE.md](BALANCE.md)) | Done |
| 1.10.1 | Type tags in the battle HUD, with an option (FOE, BOTH, OFF) | Done |
| 1.10.2 | Types on the Pokédex page of caught Pokémon | Done |

### 1.11 — Johto difficulty overhaul

Released as 1.11.0. Phase 1.11.1
measured the [baseline](BALANCE.md#phase-1111-johto-progression-baseline)
without changing the game. Each region
covers its trainers, gym, Team Rocket and Silver's existing battle. Findings,
targets and decisions are in [JOHTO_DIFFICULTY.md](JOHTO_DIFFICULTY.md).

| Phase | Scope | Status |
|---|---|---|
| 1.11.1 | Johto progression baseline (no gameplay change) | Done |
| 1.11.2 | Trainer data capacity and AI audit | Done |
| 1.11.3 | New Bark Town to Violet City: Falkner, 3 Pokémon ([teams](JOHTO_TRAINERS.md)) | Done |
| 1.11.4 | Route 32 to Azalea Town: Bugsy, 4 | Done |
| 1.11.5 | Ilex Forest to Goldenrod City: Whitney, 6 | Done |
| 1.11.6 | Ecruteak City: Morty, 6 | Done |
| 1.11.7 | Olivine City and Cianwood City: Chuck and Jasmine, 6 each | Done |
| 1.11.7.1 | TM and HM moves for the finished leaders, Silver and notable trainers, calibrated for a player with TMs | Done |
| 1.11.8 | Mahogany Town and the Rocket Base: Pryce, 6 | Done |
| 1.11.9 | Radio Tower to Blackthorn City: Clair, 6 | Done |
| 1.11.10 | Victory Road and the first Elite Four | Done |
| 1.11.11 | Three trainers for Jasmine's gym | Done |
| 1.11.12 | Pokégear rematches, with a tier for 16 badges | Done |
| 1.11.13 | Kanto and endgame revalidation; Party EXP default 50% | Done |
| 1.11.13.1 | Full parties in Kanto again, and Pokémon evolved to match their level in both regions | Done |
| 1.11.14 | Code review, QA of the whole series, campaign validation and release | Done |

### 1.12 — People who know what you have done

Released as 1.12.0, with the fix of P0-005 ([UPSTREAM_BUG_AUDIT.md](UPSTREAM_BUG_AUDIT.md)).
Requested by the project owner on 2026-12-25. Text and scripts: no new map, sprite or
battle, and one new event flag, for the words of the player's mother.

| Phase | Scope | Status |
|---|---|---|
| 1.12.1 | Kanto Gym Leaders, the Elite Four, Lance, five Johto leaders and some trainers react to the League and to the badges | Done |
| 1.12.2 | Mom, Prof. Elm, sixteen townspeople and four trainers of the first towns react to what the player did | Done |

- **Each one has a different reason to react**, so it does not get repetitive:

| Who | Reacts to |
|---|---|
| Lt. Surge, Brock, Sabrina | The player beat Lance |
| Janine | The player beat Koga, her father |
| Blue | He was Champion once |
| Misty | 12 badges or more, with the number |
| Blaine | A quiz: "more than 12 BADGES?". Right or wrong, he goes all out |
| Will, Koga, Bruno, Karen, Lance | A returning Champion; all 16 badges |
| Falkner, Whitney, Chuck, Jasmine, Clair | The player became the Champion |
| Erika, Bugsy, Morty, Pryce | Nothing: their words did not change |

- **Townspeople** (1.12.2) react to a deed rather than to the title when there is
  one, and with the flag the deed already had:

| Reacts to | People |
|---|---|
| The title | New Bark Town, Guide Gent, Violet City, Goldenrod City, Blackthorn City, Indigo Plateau; Mikey, Abe, Carrie and Sage Li; Prof. Elm |
| The Radio Tower, the Rocket Base | Goldenrod City; Ecruteak City and Mahogany Town |
| Amphy's medicine | Olivine City |
| Snorlax and the radio | Lavender Town |
| Brock, Sabrina, Janine beaten | Pewter, Saffron and Fuchsia City |
| All 16 badges | Vermilion City, Pallet Town |

- **Mom** speaks once, the first time the Champion comes home, and then keeps the
  savings as always (`EVENT_MOM_SAW_THE_CHAMPION`). Saves that are already past the
  League hear her too.
- **In Kanto the player is always the Champion**, because the S.S. Aqua ticket
  comes after the League, so those texts need no check.
- Any order of the gyms works: the count comes from `VAR_BADGES`.

### Planned: ROM 2.0 — Narrative expansion

Phases 2.0 to 2.12 and 2.14 are done; the rest is planned. Each phase needs the project owner's approval. The
backlog, technical findings, asset workflow, open decisions and risks are in
[NARRATIVE_EXPANSION.md](NARRATIVE_EXPANSION.md). Numbers from 2.1 on are
provisional; no earlier phase number changes. Phases 2.0 (audit) and 2.5
(dialogue) did not depend on 1.11; the others waited for Phase 1.11.13, now done.

| Phase | Scope | Status |
|---|---|---|
| 2.0 | Narrative infrastructure audit (no gameplay change): [results](NARRATIVE_AUDIT.md), [story bible](STORY_BIBLE.md) | Done |
| 2.1 | Targeted infrastructure and asset pilot, only for gaps found in 2.0: [results](NARRATIVE_AUDIT.md#what-phase-21-built) | Done |
| 2.2 | Silver: results remembered, gloating, dialogue and Crobat in his existing battles | Done |
| 2.3 | Silver: new encounters in Johto and early Kanto | Done |
| 2.4 | Silver: the abandoned Pokémon, a Teddiursa | Done |
| 2.5 | Blue and Red: expanded lore | Done |
| 2.6 | Green: the mysterious trainer | Done |
| 2.7 | Team Rocket I: the investigation | Done |
| 2.8 | Team Rocket II: laboratories and headquarters | Done |
| 2.9 | Giovanni, and his confrontation with Silver | Done |
| 2.10 | New Island I: the island and Mewtwo's origin | Done |
| 2.11 | New Island II: clones, Armored Mewtwo, the final encounter and the copies in the wild | Done |
| 2.12 | Silver: endgame rematch after 16 badges | Done |
| 2.13 | Integration, balance and release | Planned |
| 2.14 | The Trine Isles: a storyline for the middle of the game, with the three birds, Meridian and the song of the sea | Done, before 2.13 |
| — | Movie-inspired expansions (movies 1 to 4) | [Long-term concepts](NARRATIVE_EXPANSION.md#long-term-concepts-movie-inspired-expansions) only; game not decided |

Work deferred from earlier phases stays deferred: the save shutoff fix
(1.5.1), Battle Tower Spikes (1.5.3) and the visual fixes of 1.5.6. The
prepared Mewtwo overworld sprite is used since Phase 2.11.


## Phase 1 — Obtainable species

See the commit "Make every Pokémon obtainable in Crystal" for the full list.
In short: the Gold/Silver exclusives and all starters appear in the wild,
Zapdos (Power Plant) and Moltres (Silver Cave) can be battled until caught,
a scientist on Cinnabar Island gives Omanyte and Kabuto, and the GS Ball is
handed out in the Goldenrod Pokémon Center after beating the Elite Four.


## Phase 1.3 — Evolutions

### Level-based alternatives

| Pokémon | Evolves into | Level |
|---|---|---:|
| Kadabra | Alakazam | 36 |
| Machoke | Machamp | 40 |
| Graveler | Golem | 40 |
| Haunter | Gengar | 40 |

They follow normal level-up evolution rules: the Pokémon evolves at or above the
level after any level-up from battle experience or a Rare Candy (as in the
original game, Pokémon do not evolve in the Day-Care). Pressing B cancels the evolution; it is tried again on the next level-up.
An Everstone prevents it.

### Item-based alternatives

| Pokémon | Evolves into | Item |
|---|---|---|
| Poliwhirl | Politoed | King's Rock |
| Slowpoke | Slowking | King's Rock |
| Onix | Steelix | Metal Coat |
| Scyther | Scizor | Metal Coat |
| Seadra | Kingdra | Dragon Scale |
| Porygon | Porygon2 | Up-Grade |

These four items can now be used from the Bag like evolution stones. The party
menu shows ABLE / NOT ABLE, a successful evolution uses up one item, and using
it on an incompatible Pokémon (or one holding an Everstone) does not consume it.
As with stones, an item evolution cannot be cancelled with B, so the item is
never lost to a cancelled evolution.

The items keep their held effects (King's Rock flinch, Metal Coat Steel boost),
and the original trade evolutions are unchanged:
trading the Pokémon while it holds the item still evolves it. (Since phase
1.5.3, the Dragon-type boost belongs to Dragon Fang, as intended, and Dragon
Scale has no held effect; see P1-BAT-001 in
[UPSTREAM_BUG_AUDIT.md](UPSTREAM_BUG_AUDIT.md).)

Branching evolutions are untouched: Water Stone still evolves Poliwhirl into
Poliwrath, and Slowpoke still evolves into Slowbro at level 37.

### Implementation

- `data/pokemon/evos_attacks.asm`: an `EVOLVE_LEVEL` entry was added after the
  `EVOLVE_TRADE` entry of the four trade-only Pokémon, and an `EVOLVE_ITEM` entry
  was added before the `EVOLVE_TRADE` entry of the six held-item ones. No engine
  change was needed: the evolution loop already checks every entry.
  The item entries are placed early because the party menu's ABLE / NOT ABLE
  check only reads the first three entries (see
  [bugs_and_glitches.md](bugs_and_glitches.md)).
- `engine/items/item_effects.asm`: the four items use `EvoStoneEffect`.
- `data/items/attributes.asm`: the four items can be used from the field menu.


## Phase 1.3 — Goldenrod evolution shop

A second clerk stands behind the counter on the **3rd floor** of the Goldenrod
Dept. Store, next to the original X-item clerk. The shop has no unlock
condition, so it is open from the first visit to Goldenrod City, with unlimited
stock.

| Item | Price |
|---|---:|
| Fire Stone | 2,100 |
| Water Stone | 2,100 |
| Thunderstone | 2,100 |
| Leaf Stone | 2,100 |
| Moon Stone | 3,000 |
| Sun Stone | 3,000 |
| King's Rock | 5,000 |
| Metal Coat | 5,000 |
| Dragon Scale | 5,000 |
| Up-Grade | 5,000 |

Marts use the price in `data/items/attributes.asm`, so these items' base prices
were changed to match. Selling still pays half the price, so buying and selling
can never make money. Other shops and Mom's purchases are unaffected (Mom uses
her own price list).

Files: `constants/mart_constants.asm` (`MART_GOLDENROD_3F_EVOLUTION`),
`data/items/marts.asm`, `maps/GoldenrodDeptStore3F.asm`.


## Phase 1.4 — Seafoam Islands and Cerulean Cave

The two Kanto dungeons that Generation II dropped are back, with the floor
layouts of Pokémon Red (from the pret/pokered disassembly) drawn with
Crystal's cave graphics.

| Dungeon | Floors | Entrance | Legendary |
|---|---|---|---|
| Seafoam Islands | 1F, B1F, B2F, B3F, B4F | Route 20, cave in the left rock mound of the island (needs Surf) | Articuno, level 50, B4F |
| Cerulean Cave | 1F, 2F, B1F | Cerulean City, north-west cliff, reached by surfing through the gap in the trees north of the garden; the entrance only opens after beating the Elite Four | Mewtwo, level 70, B1F |

Like Zapdos and Moltres, Articuno and Mewtwo only disappear once caught.
Cerulean Cave keeps Red's eight item balls, and both dungeons use Red's
wild Pokémon (Red's 10 slots mapped onto Crystal's 7, same for morning,
day and night).

### How the maps were converted

Red and Crystal both use 32x32 blocks (2x2 steps), so every map keeps
Red's size, warps and item positions. Each step of Red's map was turned
into a step type (wall, floor, water, stairs, ladder up/down, exit), and
each type was drawn with one fixed quarter of an existing Crystal cave
metatile: boulder walls, plain floor, water, stairs, ladders and the dark
cave opening. The resulting blocks were added to the cave tileset as new
metatiles ($40-$56); the existing 64 are unchanged.

Red's caves have two floor heights that you cannot step between directly.
Crystal has no such rule, so where the two heights touch, one side became
a wall: the raised side by default, the low side wherever a wall on the
raised side would cut a path. A reachability check over all eight maps,
linked by their warps, confirms that every warp, item and legendary that
can be reached in Red can still be reached.

The converter and the reachability check are in
[tools/kanto_caves](../tools/kanto_caves/README.md).

### Differences from Red

- Seafoam's boulder puzzle and strong currents are gone. Crystal cave
  tiles cannot have currents, and the boulders were only needed to stop
  them. The boulder holes are plain floor.
- The current on B3F that drags a surfing player down to B4F is kept, as a
  one-way coord event. Red's matching B4F-to-B3F warps are not, because
  they sit in water and Crystal warps cannot.
- Seafoam's two exits both lead to the single Route 20 entrance.
- Crystal has no overworld sprites for Articuno or Mewtwo, so they use the
  generic bird (blue) and monster (pink) sprites.
- The "boulders" and "danger" signs on B4F were not carried over.

### Engine and layout changes

- `layout.link`: "Extra Songs 1" (credits, Clair and mobile adapter themes)
  no longer has a fixed bank, to make room for the cave tileset in bank $07.
- `data/maps/attributes.asm`: the eight new maps' attributes are in a new
  section, "Map Attributes 2", because the "Maps" bank is full.
- New maps are appended at the end of the CINNABAR and CERULEAN map groups,
  so no existing map numbers change.


## Phase 1.5 — Friendship

### Friendship on the stats screen

The third (blue) page of the stats screen shows the friendship value under
the OT, as `FRIEND/ 187/255`. When it reaches 220, the value needed to evolve,
and the species evolves by friendship (Pichu, Cleffa, Igglybuff, Togepi,
Golbat, Chansey, Eevee), the page also shows `CAN EVOLVE`. Eevee still needs
day (Espeon) or night (Umbreon) for its next level-up.

The check reads the species' evolution data, so it follows any future change
to `data/pokemon/evos_attacks.asm`.

### Soothe Bell

A new held item, in the unused item slot $88 (`SOOTHE_BELL`), sold for 3,000
in the Goldenrod evolution shop.

- Every friendship **gain** of the holder is raised by half, rounded up:
  +1 becomes +2, +2 becomes +3, +3 becomes +5, +5 becomes +8. This covers
  level-ups, vitamins, haircuts and every other gain handled by
  `ChangeHappiness`. Losses (fainting, bitter medicine) are unchanged.
- Walking: every Pokémon still gains 1 point every other step cycle, and the
  holder gets 1 extra point every fourth cycle, so it gains 1.5 times as
  fast. The cycle counter `wHappinessStepCount` now counts to 4 instead of 2.

Slot $88 was chosen because it is not in the Time Capsule catch-rate table
(`data/items/catch_rate_items.asm`), unlike most other unused slots.

### Haircut Brothers

Both brothers in the Goldenrod Underground are there every day (in the
original, the older one only worked Tuesday, Thursday and Saturday, the
younger one Wednesday, Friday and Sunday, and nobody on Monday). The limit
of one haircut per day, shared by both, is unchanged, and so are the prices
(500 and 300).

### Friend Ball

The Goldenrod evolution shop also sells the Friend Ball. Its base price went
from 150 to 300 (selling now pays 150). Kurt still makes them from Green
Apricorns.


## Phase 1.6 — Mew

Neither Generation I nor II has an in-game way to catch Mew: it was only
given out at Nintendo events. In Red, the only lore about it in the game is
the journal in Cinnabar's Pokémon Mansion ("Mew gave birth. We named the
newborn Mewtwo."). This event builds on that journal.

1. **Catch Mewtwo** in Cerulean Cave.
2. **Talk to the fossil scientist on Cinnabar Island.** He tells the
   mansion journal's story and says a pink Pokémon has been seen visiting
   the ruins at night. He only tells it once; afterwards, his last line
   reminds you about Mew. If you have not received your fossils yet, he
   still gives them.
3. **Go back to Cinnabar Island at night** (6 PM to 4 AM). Mew is next to
   the Pokémon Center.
4. **Battle Mew** (level 50). As with the other legendaries, it only leaves
   once caught.

Mew uses the generic fairy sprite (pink), since Crystal has no overworld
sprite for it.

### Fixes found while doing this

- **Zapdos could never appear.** In Crystal, `disappear` also sets the
  object's event flag. Zapdos's object used `EVENT_FOUGHT_ZAPDOS` as that
  flag, so entering the Power Plant before returning the Machine Part (the
  normal order) hid Zapdos for good. It now has its own visibility flag,
  `EVENT_POWER_PLANT_ZAPDOS`, and records the capture in a new flag,
  `EVENT_CAUGHT_ZAPDOS`, so saves from older builds where the old flag was
  set by mistake get Zapdos back. Moltres, Articuno and Mewtwo were not
  affected: they are only hidden after being caught.
- **Wrong sprite for the Cinnabar fossil scientist.** Outdoor maps only load
  the sprites listed for their map group in `data/maps/outdoor_sprites.asm`,
  and the scientist was not in the CINNABAR group's list. The unused
  teacher and youngster sprites were replaced by the scientist and the fairy
  (Mew).


## Phase 1.7 — Johto legendaries before the Elite Four

All five Johto legendaries can be caught during the main campaign, and all of
them stay optional: nothing in the story needs them.

| Pokémon | Level | Encounter | Available |
|---|---:|---|---|
| Raikou | 40 | Roaming (unchanged) | After the Burned Tower |
| Entei | 40 | Roaming (unchanged) | After the Burned Tower |
| Suicune | 40 | Tin Tower 1F (unchanged story) | After the Radio Tower and the Clear Bell |
| Ho-Oh | 40 (was 60) | Tin Tower roof | After catching Raikou, Entei and Suicune |
| Lugia | 40 (was 60) | Whirl Islands chamber | After the Radio Tower and the Cianwood side quest |

### Ho-Oh and the Rainbow Wing

Crystal's sage on Tin Tower 1F gives the Rainbow Wing once you own Raikou,
Entei and Suicune (`special BeastsCheck`: in the party or the PC, with your
OT). In the original he also needed the Elite Four beaten; that check is gone,
so the beasts alone unlock it. The rest is the original event: the same sage,
the stairs opening with the earthquake, Tin Tower's floors and Ho-Oh on the
roof. The wing is only given once (`EVENT_GOT_RAINBOW_WING`).

### Lugia and the Silver Wing: the Cianwood side quest

Cianwood already has the "Lugia speech house", whose three residents talk
about a sea creature in the Whirl Islands and the Silver Wing. The quest grows
out of it, so it needs no new map, sprite or item:

1. **After the Radio Tower is freed**, the teacher in that house says her
   grandfather, a sailor, was saved by a great Pokémon of the sea, which left
   him a Silver Wing. He wanted it to go to someone who has seen the old
   carving deep in the Whirl Islands.
2. **Find the carving** on Whirl Islands B2F, on the wall right next to the
   door of Lugia's chamber. It says the guardian of the seas only wakes for
   someone carrying a feather of silver from its wing.
3. **Go back to the teacher**: she gives the Silver Wing (once).
4. **Lugia** now appears in its chamber, as in the original.

Why this design: it reuses a house that already tells Lugia's legend, it
sends the player to explore the same dungeon Lugia lives in (so it needs no
item or HM beyond what Lugia needs: Surf and Whirlpool), and it is one short
trip. Before the Radio Tower, the teacher keeps her original line.

The old man in Pewter City, who gives the Silver Wing in the original, now
recognizes a wing from Cianwood and does not give a second one.

### Recovering from a failed encounter

No legendary can be lost by knocking it out or fleeing:

- **Ho-Oh and Lugia** only disappear once caught (same mechanism as Zapdos,
  Moltres, Articuno, Mewtwo and Mew: `special CheckCaughtCelebi`, which is set
  by any wild catch).
- **Suicune**: the Tin Tower 1F battle and the scene with Eusine and the sages
  play as in the original. If Suicune is knocked out instead of caught, it
  stays on 1F (`EVENT_SUICUNE_ESCAPED_TIN_TOWER`) and can be battled again,
  with the same battle type and music, until caught.
- **Raikou and Entei**: in the original, knocking out a roaming beast removed
  it for good. Now only a catch removes it; after a knockout it keeps roaming,
  moves to another route and comes back with full HP
  (`BattleEnd_HandleRoamMons` in `engine/battle/core.asm`). Their roaming,
  levels and battle behavior are otherwise unchanged.

### Files and event flags

- `maps/TinTower1F.asm`: no Elite Four check for the Rainbow Wing; Suicune
  rematch.
- `maps/TinTowerRoof.asm`, `maps/WhirlIslandLugiaChamber.asm`: level 40, only
  leave once caught.
- `maps/CianwoodLugiaSpeechHouse.asm`, `maps/WhirlIslandB2F.asm`: the side
  quest and the carving.
- `maps/PewterCity.asm`: the old man's new line.
- `engine/battle/core.asm`: roaming beasts only removed when caught.
- New flags: `EVENT_SUICUNE_ESCAPED_TIN_TOWER`,
  `EVENT_READ_WHIRL_ISLAND_CARVING`, `EVENT_GOT_SILVER_WING_IN_CIANWOOD`.
  `EVENT_FOUGHT_HO_OH`, `EVENT_FOUGHT_LUGIA` and
  `EVENT_SET_WHEN_FOUGHT_HO_OH` are now only set on a catch.

### Save compatibility

The new flags use unused event flag slots, so older saves load normally.
Saves that already fought Ho-Oh or Lugia without catching them keep the old
"fought" flag, so those legendaries do not come back there. A beast that was
knocked out in an older save is already gone from the roaming data and does
not come back either.

### Validation (PyBoy)

Rainbow Wing only with the three beasts and once, without the Elite Four;
Ho-Oh level 40 stays after fleeing or a knockout and leaves once caught;
the quest is closed before the Radio Tower, opens after it, the carving sets
it and the teacher gives one Silver Wing; the Pewter old man gives no second
wing; Lugia level 40 behaves like Ho-Oh; Suicune's scripted battle, the
Eusine scene, the rematch after a knockout and a catch on the first try;
a knocked-out roaming beast keeps roaming and comes back at full HP, and a
caught one leaves; a save with all five legendaries, the wings and the new
flags, before the Elite Four, survives saving and reloading. All earlier
phases were rerun without regressions.

Not tested end to end: a full playthrough of the Radio Tower, the Clear Bell
and Eusine's earlier scenes (those scripts were not changed), and the Elite
Four and Kanto after this phase.


## Phase 1.7.1 — More wild Pokémon in Johto

Eleven species that were only found in Kanto or Mt. Silver can now be caught
in Johto before the Elite Four, so more varied teams can be built early.
Only `data/wild/johto_grass.asm` changed.

| Pokémon | Map | Time | Chance | Level (morning / day / night) |
|---|---|---|---:|---|
| Pikachu | National Park | all day | 5% | 12 / 14 / 15 |
| Clefairy | Mt. Mortar, entrance from Route 42 (`MOUNT_MORTAR_1F_OUTSIDE`) | all day | 5% | 15 / 16 / 18 |
| Houndour | Route 36 | night | 10% | 14 |
| Murkrow | Route 37 | night | 10% | 16 |
| Slugma | Burned Tower 1F | all day | 10% | 14 / 15 / 16 |
| Magmar | Burned Tower 1F | all day | 5% | 15 / 16 / 17 |
| Misdreavus | Burned Tower B1F | night | 5% | 15 |
| Grimer | Route 34 | all day | 10% | 12 / 13 / 15 |
| Electabuzz | Route 38 | all day | 5% | 16 / 17 / 18 |
| Chansey | Route 39 | all day | 1% | 15 / 16 / 17 |
| Larvitar | Dark Cave, Blackthorn side | all day | 5% | 20 / 22 / 25 |

The chance is per wild encounter on that map. New encounters use the normal
10% shiny rate (Phase 1.8).

### How it fits the encounter tables

A grass or cave table has 7 slots per time of day, with fixed chances of
30, 30, 20, 10, 5, 4 and 1%, chosen from a number between 1 and 100. Each
slot has one species and one level. So:

- **The requested rates are exact:** 10% is slot 4, 5% is slot 5, 1% is
  slot 7.
- **A slot cannot have a level range.** Where a range was asked for, the
  levels go from the lowest in the morning to the highest at night; species
  that only appear at night use a level in the middle of the range.
- **Misdreavus** is on Burned Tower B1F: at night, 1F's only 5% slot is
  Magmar's.

When a new species took the only slot of a species on that map at that time,
the old one moved to a slot that held a duplicate, so every species stays on
the same map at the same time:

| Map | Moved species | Now | Duplicate it replaced |
|---|---|---|---|
| National Park (morning, day) | Caterpie | 4% (was 5%) | Weedle, which keeps 1% |
| Mt. Mortar entrance | Geodude | 4% (was 5%) | Raticate, which keeps 1% |
| Route 36 (night) | Vulpix | 5% (was 10%) | Hoothoot, which keeps 30% |
| Route 37 (night) | Stantler | 4% (was 10%) | Ariados, which keeps 1% |
| Route 34 | Abra | 4% (was 10%) | Ditto, which keeps 1% (and Route 35) |
| Route 38 (morning, day) | Tauros | 4% (was 5%) | Miltank, which keeps 1% |
| Dark Cave, Blackthorn side (morning) | Teddiursa | 4% (was 5%) | Golbat, which keeps 1% |
| Burned Tower 1F | Zubat | 1% (was 10%) | Raticate, which keeps 4% |

Other replaced slots held a species that had another slot on the same map at
the same time (Venonat, Meowth, Tauros on Route 39, Ursaring, Wobbuffet,
Koffing, Rattata).

Snorlax, the Kanto tables, baby Pokémon, trainers and legendaries did not
change.

### Validation

`tools/qa/tests/t_wild_johto.py` (97 checks):

- `ChooseWildEncounter` was called 4,000 times for each changed map and time
  of day. A hook reads the slot the game picked; every slot gave the species
  and level of the table, all 7 slots occurred, and every requested species
  is at the requested rate, level and time (and absent at other times).
- Every species that was on a changed map before is still there at the same
  time of day.
- On each changed map, the player walked in the grass (or on the cave floor)
  until a wild battle started; the Pokémon always came from that map's table
  for the time of day (Slugma and Misdreavus were met this way).
- The same suite fails 52 checks on the v1.8.0 ROM.
- Larvitar and Chansey were added to the shiny sampling: 10%.

The sampler draws slots with frequencies of about 30, 26, 18, 11, 7, 6 and
1.5%. Vanilla maps such as Route 29 give the same numbers, so this comes from
how the test drives the random number generator (or from the engine) and
not from this phase; the table rates above are what the game data defines.

**Save compatibility: fully backward compatible — validated.** Only ROM data
changed; no WRAM or SRAM symbol moved. Saves made with v1.8.0 load, save and
reload with the same data (full QA run).


## Phase 1.7.2 — Baby Pokémon in the wild

The eight Generation II baby Pokémon can be caught in Johto before the
Elite Four, as an alternative to breeding, the Odd Egg and the gift Eggs
(which did not change). Only `data/wild/johto_grass.asm` changed, with the
same method as Phase 1.7.1: one slot per species, displaced species moved to
a duplicate slot.

| Pokémon | Map | Chance | Level (morning / day / night) | Requested |
|---|---|---:|---|---|
| Pichu | Route 36 | 5% | 5 / 6 / 8 | National Park |
| Cleffa | Mt. Mortar 1F, inside (`MOUNT_MORTAR_1F_INSIDE`) | 5% | 5 / 6 / 8 | Mt. Mortar |
| Igglybuff | Route 34 | 5% | 5 / 6 / 8 | Route 34 |
| Togepi | Route 35 | 5% | 5 / 6 / 8 | Route 35 |
| Tyrogue | Mt. Mortar B1F | 5% | 10 / 11 / 12 | Mt. Mortar |
| Smoochum | Ice Path 1F | 5% | 15 / 16 / 18 | Ice Path |
| Elekid | Route 39 | 5% | 10 / 11 / 12 | Route 38 |
| Magby | Burned Tower B1F | 5% (night: 4%) | 10 / 11 / 12 | Burned Tower |

All of them appear at every time of day and use the normal 10% shiny rate.

### Deviations

- **Pichu on Route 36, Elekid on Route 39:** the only 5% slot of National
  Park is Pikachu's and Route 38's is Electabuzz's (Phase 1.7.1). Route 36
  is next to National Park, and Route 39 follows Route 38.
- **Cleffa and Tyrogue on two Mt. Mortar floors:** the entrance's 5% slot is
  Clefairy's. Cleffa is on 1F inside and Tyrogue on B1F, where Kiyo gives
  his Tyrogue.
- **Magby at night is 4%:** Burned Tower B1F's 5% slot is Misdreavus's at
  night (1F's is Magmar's).
- Levels follow the 1.7.1 rule: the lowest of the range in the morning, the
  highest at night.

### Displaced encounters

| Map | Species | Before | Now |
|---|---|---:|---:|
| Route 36 (night) | Vulpix | 5% | 4% |
| Route 36 (night) | Gastly | 5% | 1% |
| Mt. Mortar 1F inside (morning, day) | Zubat | 5% | 4% |
| Mt. Mortar 1F inside (night) | Marill | 5% | 4% |
| Mt. Mortar 1F inside | Golbat | 5% | 1% |
| Mt. Mortar B1F | Geodude | 5% | 4% |
| Mt. Mortar B1F | Raticate | 5% | 1% |
| Route 34 | Jigglypuff | 5% | 4% |
| Route 34 | Abra | 4% | — (Route 35: 10%) |
| Route 35 | Jigglypuff | 5% | — (Route 34: 4%) |
| Route 39 (morning, day) | Miltank | 5% | 4% |
| Route 39 (morning, day) | Tauros | 4% | — (Route 38: 4%) |
| Route 39 (night) | Meowth | 39% | 34% |
| Ice Path 1F | Golbat | 30% | 25% |
| Burned Tower B1F | Koffing | 59% (night: 54%) | 54% (night: 50%) |
| Route 36 (morning, day) | Pidgey | 40% (day: 70%) | 35% (day: 65%) |

Abra, Jigglypuff and Tauros each left one of two neighbouring routes: on
Routes 34, 35 and 39 every slot already held a different species, so a new
species there had to take one of them. Every species of the Johto tables
before this phase is still in a Johto table.

### Validation

- `t_wild_johto` now covers both phases (152 checks): every slot of the 14
  changed maps gives the table's species and level, each baby is at its
  rate, level and times, the displaced species are still on their map, no
  species of the v1.8.0 Johto tables was lost, and a real walk on every
  changed map met a Pokémon of its table.
- In real play, walking in the grass met a Togepi (level 6) on Route 35
  after 4 wild battles and a Smoochum (level 16) in Ice Path 1F after 13.
- Shiny sampling of wild Togepi and Tyrogue: 10.3% and 10.2% (20,000 each).
- Full regression: 39 suites passed, including saves made with v1.8.0.

**Save compatibility: fully backward compatible — validated.** Only ROM data
changed; no WRAM or SRAM symbol moved; saves from v1.8.0 load, save and
reload unchanged.


## Phase 1.8.1 — Kanto trainers after the Elite Four

The regular trainers on Kanto's routes kept their original levels, 12 to 38,
although Kanto is only reached after the Elite Four (around level 50). They
now give a real progression towards the Kanto Gym Leaders and Red.

The full before/after list of every trainer, with Pokémon, levels, moves,
items and experience, is in [KANTO_TRAINERS.md](KANTO_TRAINERS.md).

### Scope

72 trainers on Routes 1–4, 6, 8–15, 17–21, 24 and 25. Not changed: Gym
Leaders and the trainers inside the gyms, the Elite Four, Red, the rival,
Cal in the Trainer House, the S.S. Aqua, and the Kanto-side areas reached
before the Elite Four (Routes 26–27, Tohjo Falls, Victory Road, Indigo
Plateau). Wild Pokémon, trainer classes, AI, DVs, rewards and defeat flags
did not change.

### Progression

| Tier | Routes | Levels | Trainers | Pokémon before → after | Held items |
|---|---|---|---:|---|---|
| Early | 6, 11, 24, 25, 9, 10, 4, 8 | 45–52 | 29 | 55 → 83 | none |
| Intermediate | 12, 13, 14, 15, 18, 17 | 50–57 | 24 | 63 → 86 | type booster on the last Pokémon |
| Advanced | 19, 20, 21, 1, 2, 3 | 55–63 | 19 | 42 → 61 | type booster on the last Pokémon, Gold Berry or MiracleBerry on the others |

The tiers follow how Kanto opens up: the S.S. Aqua lands in Vermilion, so
the routes around Vermilion, Saffron, Cerulean and Lavender come first; the
southern routes need a long walk or the Cycling Road; the sea routes need
Surf, and the west (Routes 1–3) is reached last, from Pallet Town or through
Diglett's Cave. Inside a route, the trainers met later are a little stronger.

### How the parties were built

`tools/kanto_trainers/rebalance.py` builds every party from the game's own
data, so everything is legal in Generation II:

- **Identity:** each trainer keeps its name, class, location and Pokémon,
  evolved as far as a trainer's Pokémon would be at the new level (branching
  evolutions are fixed per trainer). Added Pokémon come from the species that
  trainer class already uses, choosing new types first.
- **Party size:** one more Pokémon, up to 4 (early), 5 (intermediate) or 6
  (advanced). Only Pokéfan Joshua has six, as in the original game (his six
  Pikachu, now Raichu).
- **Moves:** only moves the Pokémon (or its earlier forms) learns by level up
  to its level, or by TM, HM or the Crystal move tutor: the best move of each
  of its own types, coverage moves of new types, and one status move
  (sleep, paralysis, confusion, recovery, stat boosts).
- **Experience:** what one Pokémon earns by beating all 72 trainers grows
  from about 143,000 to 433,000 points (50,723 → 147,492 early, 51,310 →
  160,333 intermediate, 40,729 → 125,169 advanced).

### Engine change

The trainer parties live in the "Enemy Trainers" ROM bank, which had 1.3 KB
free. The AI scoring routines (`engine/battle/ai/scoring.asm`) moved to their
own section, "AI Scoring"; they were only reached through `BANK(AIScoring)`
and farcalls, so nothing else changed. The bank now has 4.1 KB free.

### Known consequences

- Kanto Gym Leaders (levels 33–58 in Crystal: Janine 33–39 up to Blue 54–58)
  and the trainers inside their gyms were not changed, so most route
  trainers became stronger than the gym nearby. Phase 1.8.2 rebalanced the
  gyms.
- Trainer DVs come from the trainer class, as before, so no trainer Pokémon
  is shiny.

### Validation

`tools/qa/tests/t_kanto_trainers.py` (77 checks):

- Only the 72 parties changed; every other party is identical to v1.8.0.
- For each of the 72: levels inside its tier, party size, no Pokémon left
  below its evolution level, every move legal at that level, held items from
  the intermediate tier on.
- `ReadTrainerParty` loads all 72 parties exactly as written (species,
  level, item, moves).
- Real battles against Pokéfan Rex (Route 6, early), Bird Keeper Perry
  (Route 13, intermediate) and Firebreather Otis (Route 3, advanced): the
  expected party appears, the AI uses its moves and items, the battle is
  won, the defeat flag is set and experience is gained.
- Full regression: 40 suites passed, including saves made with v1.8.0.

**Save compatibility: fully backward compatible — validated.** Only ROM data
and code placement changed; no WRAM or SRAM symbol moved; defeat flags are
the same. Trainers already beaten in an existing save stay beaten.


## Phase 1.8.3 — Elite Four rematch

After all 16 badges, the Elite Four and Lance use stronger teams (six
Pokémon each, levels 68–77) every time the League is challenged. Before
that, the League is exactly as before.

### Unlock

Each League room checks the badges when its battle starts:

```
	readvar VAR_BADGES
	ifequal NUM_BADGES, .RematchTeam
	loadtrainer WILL, WILL1      ; original team
	sjump .StartBattle
.RematchTeam:
	loadtrainer WILL, WILL2      ; rematch team
```

The badges are read from the save, so an existing save with 16 badges gets
the rematch teams at its next challenge, without anything to set. The
challenge stays optional and repeatable: the Indigo Plateau Pokémon Center
resets the League as before, and the Hall of Fame, the credits, rewards,
Red, Mt. Silver and the rival are unchanged. Money after each battle grows
with the level of the last Pokémon, as for every trainer.

### Teams

Only moves learned by level up, TM, HM or the Crystal move tutor, checked
against the game data, plus Rock Slide on Steelix, Machamp and Aerodactyl:
it was a Generation I TM, and the original League teams already use it on
Onix, Machamp and Aerodactyl.

#### Will (Psychic)

| Level | Pokémon | Item | Moves |
|---:|---|---|---|
| 68 | Jynx | NeverMeltIce | Lovely Kiss, Ice Beam, Psychic, Dream Eater |
| 69 | Exeggutor | Miracle Seed | Sleep Powder, Giga Drain, Psychic, Sludge Bomb |
| 69 | Slowbro | Mint Berry | Surf, Psychic, Amnesia, Rest |
| 70 | Espeon | Leftovers | Psychic, Shadow Ball, Bite, Morning Sun |
| 71 | Alakazam | TwistedSpoon | Psychic, Fire Punch, ThunderPunch, Recover |
| 72 | Xatu | Leftovers | Psychic, Giga Drain, Confuse Ray, Future Sight |

#### Koga (Poison)

| Level | Pokémon | Item | Moves |
|---:|---|---|---|
| 69 | Ariados | Poison Barb | Sludge Bomb, Psychic, Spider Web, Toxic |
| 70 | Venomoth | SilverPowder | Sludge Bomb, Psychic, Sleep Powder, Giga Drain |
| 70 | Forretress | Leftovers | Spikes, Double Edge, Toxic, Explosion |
| 71 | Weezing | MiracleBerry | Sludge Bomb, Fire Blast, Thunderbolt, Explosion |
| 72 | Muk | Leftovers | Sludge Bomb, Fire Punch, ThunderPunch, Minimize |
| 73 | Crobat | Sharp Beak | Wing Attack, Confuse Ray, Toxic, Mean Look |

#### Bruno (Fighting)

| Level | Pokémon | Item | Moves |
|---:|---|---|---|
| 70 | Hitmontop | Quick Claw | Rolling Kick, Triple Kick, Dig, Detect |
| 71 | Hitmonlee | Black Belt | Hi Jump Kick, Mega Kick, Endure, Reversal |
| 71 | Hitmonchan | Kings Rock | Fire Punch, Ice Punch, ThunderPunch, Mach Punch |
| 72 | Steelix | Soft Sand | Earthquake, Iron Tail, Rock Slide, Sandstorm |
| 73 | Heracross | MiracleBerry | Megahorn, Reversal, Earthquake, Endure |
| 74 | Machamp | Focus Band | Cross Chop, Rock Slide, Earthquake, Fire Punch |

#### Karen (Dark)

| Level | Pokémon | Item | Moves |
|---:|---|---|---|
| 71 | Umbreon | Leftovers | Faint Attack, Confuse Ray, Mean Look, Moonlight |
| 72 | Vileplume | Miracle Seed | Petal Dance, Sludge Bomb, Stun Spore, Moonlight |
| 72 | Murkrow | Sharp Beak | Faint Attack, Shadow Ball, Steel Wing, Mean Look |
| 73 | Tyranitar | Blackglasses | Crunch, Rock Slide, Earthquake, Fire Blast |
| 74 | Gengar | Spell Tag | Shadow Ball, Thunderbolt, Hypnosis, Destiny Bond |
| 75 | Houndoom | Charcoal | Flamethrower, Crunch, SolarBeam, Sunny Day |

#### Lance (Dragon)

| Level | Pokémon | Item | Moves |
|---:|---|---|---|
| 73 | Gyarados | Mystic Water | Hydro Pump, Thunderbolt, Rain Dance, Hyper Beam |
| 74 | Kingdra | Dragon Fang | Surf, DragonBreath, Ice Beam, Rain Dance |
| 74 | Aerodactyl | Kings Rock | Rock Slide, Earthquake, Wing Attack, AncientPower |
| 75 | Charizard | Charcoal | Flamethrower, Earthquake, Wing Attack, DragonBreath |
| 76 | Dragonite | Leftovers | Outrage, Thunderbolt, Ice Beam, Thunder Wave |
| 77 | Dragonite | Dragon Fang | Outrage, Fire Blast, Hyper Beam, Safeguard |

### Changes

- `constants/trainer_constants.asm`: `WILL2`, `KOGA2`, `BRUNO2`, `KAREN2`,
  `LANCE2` after the existing IDs (trainer IDs are not saved).
- `data/trainers/parties.asm`: the five rematch parties, after the original
  ones, which did not change.
- `maps/WillsRoom.asm`, `KogasRoom.asm`, `BrunosRoom.asm`, `KarensRoom.asm`,
  `LancesRoom.asm`: the badge check above.
- ROM: +248 bytes of party data in the "Enemy Trainers" bank (now $3284 of
  $4000 bytes), which still has 3.4 KB
  free for trainer data.

### Validation

`tools/qa/tests/t_elite_four.py` (26 checks):

- The original League teams are identical to v1.8.0; each rematch team has
  six Pokémon in its level range, a held item each and four legal moves;
  Lance's team has Kingdra.
- `ReadTrainerParty` loads all ten League parties as written.
- Three full League challenges in the emulator, from the Indigo Plateau
  Pokémon Center to the Hall of Fame: with 15 badges all five use the
  original team; with 16 badges all five use the rematch team; a second
  challenge with 16 badges uses the rematch teams again. Each challenge adds
  a Hall of Fame entry and the game saves and returns home. The walk between
  room doors is replaced by warps in the test; every battle, room script,
  Lance's scene and the Hall of Fame run for real.
- Full regression: 42 suites passed, including saves made with v1.8.0.

**Save compatibility: fully backward compatible — validated.** No WRAM or
SRAM symbol moved, no event flag was added; trainer IDs only exist in the
ROM.


## Phase 1.8.4 — Difficulty curve after the Elite Four

A check of the whole post-Elite Four progression (Kanto routes, Kanto gyms,
Elite Four rematch, Red) with an experience model and real battles in the
emulator with ordinary teams. The full report, with every number, is in
[BALANCE.md](BALANCE.md).

- **Found:** the four gyms open as soon as the player arrives in Kanto
  (Vermilion, Cerulean, Celadon, Saffron) had aces at 65–67, while a team
  arriving there is around level 51–54. Sabrina won 0 of 6 test battles and
  Lt. Surge and Misty 4 of 6.
- **Changed:** their leaders to aces 57–61 (Lt. Surge 59, Misty 57, Erika 60,
  Sabrina 61) with their 15 gym trainers; now 5–6 of 6 battles are won.
  Everything else was checked and kept: Janine, Brock, Blaine and Blue, the
  route trainers, the Elite Four rematch and Red.
- **Fixed in the tools:** the trainer generators gave different moves on
  equal scores from one run to the next; they are now deterministic, and the
  gym generator can rewrite only some gyms.
- **Kept as a limitation:** the Elite Four rematch is meant as endgame content
  and needs a team around level 65–70.

**Save compatibility: fully backward compatible — validated.** Only trainer
party data changed.


## Phase 1.9.1 — Party-wide experience

Every conscious party Pokémon now gains experience from each victory:
participants exactly as before, and every other Pokémon (not an Egg, below
level 100) 60% of what it would get as the only participant, with its own
trade and Lucky Egg bonuses and no stat experience. One line, "Your other
#MON also gained EXP!", replaces the per-Pokémon messages; level-ups, move
learning and evolutions work as usual. The original Exp. Share is unchanged
and does not stack with the share.

Rules, rounding, implementation and the 15 exact emulator checks are in
[PARTY_EXP_SHARE.md](PARTY_EXP_SHARE.md).

**Save compatibility: fully backward compatible — validated.**


## Phase 1.9.2 — Party EXP setting and Exp. Share

- **Option menu:** a PARTY EXP line chooses the share of the Pokémon that did
  not fight: OFF, ×0.25, ×0.5, ×0.6 (default) or ×1. It is saved in a byte
  of the options that was unused, so older saves get ×0.6.
- **Exp. Share:** its holder now gets 100% of its own reward without
  fighting, whatever the setting, and the participants are no longer halved.
  It does not stack with the party share.

Details and the 27 emulator checks are in [PARTY_EXP_SHARE.md](PARTY_EXP_SHARE.md).

**Save compatibility: fully backward compatible — validated.**


## Phase 1.9.3 — Progression with the party share

- **Analysis:** with the party share, the experience model and real emulator
  battles show that 60% puts teams 7–12 levels above the Kanto Elite Four
  rematch, while 25% follows the trainers' curve and keeps battles
  challenging ([BALANCE.md](BALANCE.md#phase-193-progression-with-the-party-share)).
- **Changed:** the Party EXP default is now ×0.25. Saves that kept the
  default switch to it; values chosen in the menu are kept.
- **Regression:** full and slow suites pass; saves from v1.8.0, 1.9.1 and
  1.9.2 load intact.

**Save compatibility: fully backward compatible — validated.**


## Phase 1.10.1 — Type tags in battle

Each Pokémon's types are shown left of its level: one 24 px tag, or two 16 px
tags with a 4×5 px font. Twelve pixels per tag, the first idea, was too
cramped to read.

| | Enemy | Player |
|---|---|---|
| Tilemap cells | row 1, columns 2–5 | row 8, columns 10–13 |
| Tiles (VRAM bank 1) | `$c6`–`$c9` | `$ca`–`$cd` |
| BG palette | 5 | 6 |
| Types read from | `wEnemyMonType` | `wBattleMonType` |

- **Option:** TYPE TAGS in the Option menu: FOE (only the enemy, the
  default), BOTH or OFF. It is stored in `wTypeTagsOption`, the last unused
  byte of the options block. That byte is 0 in older saves, and 0 is FOE, so
  no migration is needed. FRAME now takes one line of the menu.
- **Code:** [engine/battle/type_tags.asm](../engine/battle/type_tags.asm), in
  its own ROMX section. Artwork: `gfx/battle/type_tags.png`,
  `type_tags_small.png` and `type_tags.pal`. No RAM moved.
- **No wrong tiles:** the attribute and the tile of a cell are written in the
  same HBlank. The tile IDs are used for nothing else in battle and are blank
  in bank 0.
- **Boxes over the HUD** (level-up stats, the list of moves to forget) and
  everything that clears it hide the tag first. `RefreshTypeTags` brings it
  back.
- **Genderless Pokémon** have their level at the same column as the others
  (it was one column to the left).
- **Move menu:** the type and PP box is one column narrower, so it does not
  cover the player's tag. A 3-letter type next to each move was tried and
  dropped: it crowded the screen and repeated the type box.
- **Lost battles:** the grayscale screen hides the tags.

**Limitations:** link and mobile battles share the HUD code but were not
tested. The move menu option for copying an enemy move (Generation I's
Mimic) is never opened by the game; Mimic copies the last move directly.

**Save compatibility: fully backward compatible — validated.**


## Phase 1.10.2 — Types in the Pokédex

The entry page shows the types of a caught Pokémon above its name (row 1,
columns 9–12), on both pages of the description and on the page shown after a
capture. Pokémon that were only seen show none. The TYPE TAGS option does not
apply here.

- **Code:** `DisplayDexEntry` places the tag (`PlaceDexTypeTag`), and the
  Pokédex color layout gives it tiles, palette 2 and attributes
  (`LoadDexTypeTag`), in
  [engine/battle/type_tags.asm](../engine/battle/type_tags.asm).
- **Types** come from the base data, so they match the ones used in battle.
- **Overworld sprites:** the tag's tiles in VRAM bank 1 hold walking frames,
  which the game does not reload when the Pokédex closes, or after a Game
  Corner prize shows its page. They are kept at
  `$9600`–`$963f` (bank 1) while the page can be open, and put back.
- **Printer:** the printed page does not include the types. Only the canceled
  print was tested, since the emulator has no printer.

**Save compatibility: fully backward compatible — validated.** Nothing new is
saved.


## Known limitations

- Because sell prices are half the new base prices, held items found on wild
  Pokémon (e.g. a King's Rock on a wild Slowpoke) now sell for more than before
  (2,500 instead of 50). This is a grind, not a loop, but it is a change.
- Moon Stone had a price of 0 (unsellable); it now sells for 1,500.
- Item evolutions cannot be cancelled, matching how evolution stones behave in
  Generation II.


## Phase 1.8.2 — Kanto gyms

After Phase 1.8.1 the trainers on Kanto's routes (levels 45–63) were
stronger than most Kanto gyms (leaders 33–58). The eight gyms are now the
strongest trainers in Kanto apart from Red, and since the gyms can be taken
in any order every leader sits above every route trainer.

The full before/after list, with Pokémon, levels, moves, items and
experience, is in [KANTO_GYMS.md](KANTO_GYMS.md).

### Leaders

Phase 1.8.4 lowered the four gyms open on arrival in Kanto: Lt. Surge
54–59, Misty 52–57, Erika 55–60, Sabrina 56–61 (see [BALANCE.md](BALANCE.md)).
The table below shows Phase 1.8.2.

| Leader | Type | Before | After |
|---|---|---|---|
| Lt. Surge | Electric | 40–46, 5 Pokémon | 60–65: Electrode, Magneton, Ampharos, Jolteon, Raichu, Electabuzz |
| Misty | Water | 42–47, 4 | 60–65: Golduck, Quagsire, Vaporeon, Lapras, Kingdra, Starmie |
| Erika | Grass | 41–46, 4 | 61–66: Tangela, Jumpluff, Exeggutor, Vileplume, Victreebel, Bellossom |
| Sabrina | Psychic | 46–48, 3 | 62–67: Hypno, Girafarig, Mr. Mime, Slowbro, Espeon, Alakazam |
| Janine | Poison | 33–39, 5 | 62–67: Ariados, Venomoth, Nidoking, Weezing, Muk, Crobat |
| Brock | Rock | 41–44, 5 | 63–68: Omastar, Kabutops, Aerodactyl, Tyranitar, Golem, Rhydon |
| Blaine | Fire | 45–50, 3 | 64–69: Magcargo, Ninetales, Houndoom, Rapidash, Magmar, Arcanine |
| Blue | mixed | 54–58, 6 | 65–70: same six Pokémon |

Every leader has six Pokémon of their type (Blue keeps his mixed team) and
keeps their original Pokémon, evolved where needed. Red (73–81), the Elite
Four and the rival did not change.

### Gym trainers

The 20 trainers inside the gyms sit 3 to 8 levels below their leader (56–64),
keep their Pokémon (evolved), and gain one Pokémon of the gym's type when
they had fewer than four. All of them now hold items: a type booster on the
last Pokémon and Gold Berry or MiracleBerry on the others, as the advanced
route tier.

### How the parties were built

`tools/kanto_gyms/rebalance.py` reuses the legal-moveset, evolution and item
logic of `tools/kanto_trainers/rebalance.py`: every move is learned by level
up, TM, HM or the Crystal tutor at that level. The parties stay in the
"Enemy Trainers" bank (about 3.6 KB still free).

### Validation

`tools/qa/tests/t_kanto_gyms.py` (34 checks):

- Only the 28 gym parties changed against the Phase 1.8.1 data; Red is
  unchanged.
- Leaders: six Pokémon of the gym's type, the ace at the target level and
  above every route trainer; gym trainers 3–10 levels below their leader;
  every move legal, every Pokémon evolved, every Pokémon holding an item.
- `ReadTrainerParty` loads all 28 parties exactly as written.
- Real battles against Camper Jerry and Brock in Pewter Gym: party, win,
  defeat flag and experience.
- `t_kanto_trainers` accepts the gym changes; full regression run on top.

**Save compatibility: fully backward compatible — validated.** Only trainer
party data changed; no WRAM or SRAM symbol moved; defeat flags are the same.
Leaders and gym trainers already beaten in an existing save stay beaten
(Kanto leaders cannot be fought again), so the new teams only matter for the
gyms not yet cleared.
