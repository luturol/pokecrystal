<img src="docs/images/crystal_banner.webp" alt="Pokémon Crystal Version" width="100%">

# Pokémon Crystal: Complete Dex Edition

**Catch all 251 Pokémon in a single save of Pokémon Crystal: no trades, no
link cable, no second game, and still the Generation II you remember.**

<table>
  <tr>
    <td><img src="docs/images/fork/articuno_seafoam.png" alt="Articuno in Seafoam Islands B4F"></td>
    <td><img src="docs/images/fork/mewtwo_cerulean_cave.png" alt="Mewtwo in Cerulean Cave B1F"></td>
    <td><img src="docs/images/fork/zapdos.png" alt="Battle against Zapdos"></td>
    <td><img src="docs/images/fork/celebi.png" alt="Battle against Celebi"></td>
  </tr>
  <tr>
    <td align="center">Articuno, Seafoam Islands</td>
    <td align="center">Mewtwo, Cerulean Cave</td>
    <td align="center">Zapdos, Power Plant</td>
    <td align="center">Celebi, via the GS Ball</td>
  </tr>
  <tr>
    <td><img src="docs/images/fork/seafoam_entrance.png" alt="Seafoam Islands entrance on Route 20"></td>
    <td><img src="docs/images/fork/cerulean_cave_entrance.png" alt="Cerulean Cave entrance in Cerulean City"></td>
    <td><img src="docs/images/fork/evolution_shop.png" alt="Evolution shop in the Goldenrod Dept. Store"></td>
    <td><img src="docs/images/fork/item_evolution.png" alt="Onix evolving with a Metal Coat"></td>
  </tr>
  <tr>
    <td align="center">Seafoam entrance, Route 20</td>
    <td align="center">Cerulean Cave entrance</td>
    <td align="center">Goldenrod evolution shop</td>
    <td align="center">Metal Coat used from the Bag</td>
  </tr>
</table>

**New in 1.10.0:** colored type tags, in battle and in the Pokédex.

<table>
  <tr>
    <td><img src="docs/images/fork/type_tags_foe.png" alt="Type tag of a wild Ekans"></td>
    <td><img src="docs/images/fork/options_type_tags.png" alt="TYPE TAGS line in the Option menu"></td>
    <td><img src="docs/images/fork/pokedex_types.png" alt="Gyarados in the Pokédex with its Water and Flying tags"></td>
  </tr>
  <tr>
    <td align="center">The enemy's types in battle</td>
    <td align="center">TYPE TAGS in the Option menu</td>
    <td align="center">Types in the Pokédex</td>
  </tr>
</table>

**New in 1.9.0:** more wild Pokémon in Johto, common shinies, a harder Kanto
after the Elite Four, and experience for the whole party.

<table>
  <tr>
    <td><img src="docs/images/fork/wild_pichu.png" alt="Wild Pichu"></td>
    <td><img src="docs/images/fork/wild_larvitar.png" alt="Wild Larvitar"></td>
    <td><img src="docs/images/fork/shiny_houndour.png" alt="Wild shiny Houndour"></td>
    <td><img src="docs/images/fork/lt_surge.png" alt="Lt. Surge's level 54 Electrode"></td>
  </tr>
  <tr>
    <td align="center">Wild Pichu, Route 36</td>
    <td align="center">Wild Larvitar, Dark Cave</td>
    <td align="center">Shiny Houndour (10% of wild Pokémon)</td>
    <td align="center">Lt. Surge, rebalanced Kanto gym</td>
  </tr>
  <tr>
    <td><img src="docs/images/fork/lance_rematch.png" alt="Lance's level 73 Gyarados in the rematch"></td>
    <td><img src="docs/images/fork/options_party_exp.png" alt="PARTY EXP line in the Option menu"></td>
    <td><img src="docs/images/fork/party_exp_message.png" alt="Your other Pokémon also gained EXP"></td>
    <td><img src="docs/images/fork/exp_share_bag.png" alt="New Exp. Share description in the Bag"></td>
  </tr>
  <tr>
    <td align="center">Elite Four rematch, levels 68–77</td>
    <td align="center">PARTY EXP in the Option menu</td>
    <td align="center">Experience for the whole party</td>
    <td align="center">Exp. Share: full EXP without battling</td>
  </tr>
</table>


## Download and play

**Current version: 1.10.0** (see [CHANGELOG.md](CHANGELOG.md)).

Each [release](https://github.com/luturol/pokecrystal/releases) has an IPS
patch. Apply it to your own **Pokémon Crystal (UE) v1.0** ROM, SHA-1
`f4cd194bdee0d04ca4eac29e09b8e4e9d818c133`, with any IPS patcher (on a
phone, a web patcher works), then open the patched ROM in your emulator.

Battery saves (`.sav`) carry over from one version to the next: replace the
ROM and keep the save file with the same name. Emulator save states do not
carry over.

## About this fork

This fork changes Pokémon Crystal so that **all 251 Pokémon can be obtained in
a single save**, without trading, link cables or another game version, while
keeping the look and feel of Generation II.

Because of these changes, `make` no longer produces the original ROMs listed
in [Based on pret/pokecrystal](#based-on-pretpokecrystal): their SHA-1
checksums will not match.

Full details, design notes and known limitations are in
[docs/single_player_changes.md](docs/single_player_changes.md).

### Phase 1: missing species

- **Gold/Silver exclusives in the wild:** Mareep (Route 32), Flaaffy
  (Routes 42, 43), Mankey (Route 42), Vulpix (Routes 36, 37 at night) and
  Girafarig (Route 43).
- **All six starters in the wild:** Bulbasaur (Route 2), Charmander
  (Routes 3, 4), Squirtle (Routes 24, 25, grass and Surf), Chikorita
  (Ilex Forest), Cyndaquil (Union Cave) and Totodile (Route 32).
- **Zapdos** in the Power Plant, after returning the Machine Part, and
  **Moltres** in Silver Cave. Both stay until they are caught.
- **Omanyte and Kabuto** from a scientist on Cinnabar Island.
- **Celebi:** the GS Ball is handed out in the Goldenrod Pokémon Center after
  beating the Elite Four, which unlocks the original Kurt and Ilex Forest
  event. Its trigger was moved one step inside the Pokémon Center, because
  coord events do not fire on the tile where the player enters.

### Phase 1.3: evolutions and the evolution shop

- **Trade evolutions by level:** Kadabra (36), Machoke (40), Graveler (40) and
  Haunter (40).
- **Trade items used from the Bag:** King's Rock (Politoed, Slowking), Metal
  Coat (Steelix, Scizor), Dragon Scale (Kingdra) and Up-Grade (Porygon2).
- Trade evolutions and held-item effects still work as before.
- **Evolution shop** on the 3rd floor of the Goldenrod Dept. Store: the six
  evolution stones and the four trade items, with unlimited stock.

### Phase 1.4: Seafoam Islands and Cerulean Cave

- Both dungeons are rebuilt from Pokémon Red's layouts, drawn with Crystal's
  cave graphics.
- **Seafoam Islands** (5 floors): entrance on Route 20, **Articuno** on B4F.
- **Cerulean Cave** (3 floors): entrance on the Cerulean City cliff, reached
  by Surf, which opens after beating the Elite Four; **Mewtwo** on B1F.
- The maps were generated with [tools/kanto_caves](tools/kanto_caves/README.md),
  which needs a [pret/pokered](https://github.com/pret/pokered) checkout.

### Phase 1.5: friendship

- **Friendship on the stats screen:** the third page shows the value, as
  `FRIEND/ 187/255`, and `CAN EVOLVE` when a friendship evolution is ready.
- **Soothe Bell:** a new held item that makes friendship grow 1.5 times as
  fast, sold in the Goldenrod evolution shop.
- **Haircut Brothers:** both work every day of the week, still one haircut
  per day.
- **Friend Ball:** also sold in the Goldenrod evolution shop.

### Phase 1.5.1: engine stability and save integrity

Twelve bugs inherited from the original game were fixed, among them a crash
when talking to a malformed object, a freeze when switching against a Pokémon
with less than 4 max HP, glitch Pokémon from invalid encounter data, the map
not loading when surfing into Route 34 from Goldenrod, and a level 1 Pokémon
receiving millions of experience points. Saves from earlier versions keep
working. Details, validation and engine limits for new content are in
[docs/UPSTREAM_BUG_AUDIT.md](docs/UPSTREAM_BUG_AUDIT.md).

### Phases 1.5.2 to 1.5.4: capture, battle and progression fixes

Twenty-four more inherited bugs were fixed. The ones you will notice most:

- **Capture:** the Moon, Love, Fast and Heavy Balls work as intended (the
  Fast Ball now covers Raikou and Entei), paralysis, poison and burn now help
  catching, a transformed Mew is caught as a Mew instead of a Ditto, and very
  high HP no longer breaks the catch rate.
- **Battle:** the Dragon Fang (not the Dragon Scale) boosts Dragon moves;
  Belly Drum no longer raises Attack when it fails; Berserk Gene confusion
  lasts 2–5 turns instead of up to 256; King's Rock no longer lets a Hyper
  Beam skip its recharge; Spite no longer erases Mimic's PP Ups.
- **Progression:** Pokémon no longer lose experience in the Day-Care, Daisy's
  grooming always works, Clair cannot give TM24 twice, and a legendary beast
  left in the Day-Care still counts for Ho-Oh.

Link battles against an unmodified Pokémon Crystal can desync, because some
battle calculations changed. Saves from earlier versions keep working.
Details are in [docs/UPSTREAM_BUG_AUDIT.md](docs/UPSTREAM_BUG_AUDIT.md).

### Phases 1.5.5 to 1.5.7: trainer AI, visual and audio fixes

- **Trainer AI:** trainers now judge type matchups correctly when choosing
  moves and switching, stop using Nightmare against Pokémon that are not
  asleep or Future Sight while it is pending, use Sunny Day with Solar Beam,
  and their Full Heal and Full Restore cure everything the player's do.
  Teams, levels and items are unchanged.
- **Wild Teleport:** a much weaker wild Pokémon no longer always escapes.
- **Visual:** an opponent sent in by Baton Pass behind a Substitute is no
  longer drawn garbled, HP bars animate correctly, battle transitions account
  for the opponent's level, a hatching Unown shows its own letter, the Ruins
  of Alph research center has a proper roof at night, and five-digit
  experience gains are printed correctly.
- **Audio:** Team Rocket Executives and Scientists use the Team Rocket battle
  music, and several sound effects no longer cut each other off.

Saves from earlier versions keep working. Details are in
[docs/UPSTREAM_BUG_AUDIT.md](docs/UPSTREAM_BUG_AUDIT.md).

### Phase 1.6: Mew

Neither Generation I nor II has an in-game way to catch Mew: it was only
given out at Nintendo events. The only story about it inside the games is the
journal in Cinnabar's Pokémon Mansion in Red, which says that Mew gave birth
to Mewtwo. This fork adds an event built on that journal:

1. **Catch Mewtwo** in Cerulean Cave.
2. **Talk to the fossil scientist on Cinnabar Island.** He tells the story of
   the mansion's journal and says a pink Pokémon has been seen visiting the
   ruins at night. He tells it only once; if you have not received your
   fossils yet, he still gives them afterwards.
3. **Go back to Cinnabar Island at night** (6 PM to 4 AM). Mew is next to the
   Pokémon Center.
4. **Battle Mew** (level 50). Like the other legendaries, it only leaves once
   caught.

With Mew, **all 251 Pokémon can be caught in a single save**.

While building this event, two bugs from phase 1 were found and fixed:

- **Zapdos never appeared** if you entered the Power Plant before returning
  the Machine Part, which is the normal order. Saves from older builds that
  hit this bug get Zapdos back.
- **The Cinnabar fossil scientist was drawn with the wrong sprite.**

### Phase 1.7: Johto legendaries before the Elite Four

- **Raikou, Entei, Suicune, Ho-Oh and Lugia** can all be caught before the
  Elite Four, all at level 40, and all stay optional.
- **Ho-Oh:** the Rainbow Wing is given on Tin Tower 1F as soon as you own
  Raikou, Entei and Suicune; the Elite Four is no longer needed.
- **Lugia:** a new side quest in Cianwood gives the Silver Wing (see below).
- **No legendary can be lost:** Suicune, Ho-Oh and Lugia stay until caught,
  and Raikou and Entei keep roaming if knocked out.

#### Getting Ho-Oh

1. **Catch Raikou and Entei** (they roam Johto after the Burned Tower) and
   **Suicune** (Tin Tower 1F, after the Radio Tower and the Clear Bell).
2. **Go back to Tin Tower 1F.** A sage gives you the Rainbow Wing, and the
   stairs to the upper floors open.
3. **Climb to the roof** and battle **Ho-Oh** (level 40).

#### Getting Lugia: the Silver Wing side quest

1. **Free the Radio Tower** in Goldenrod.
2. **Talk to the teacher in Cianwood's Lugia speech house.** Her grandfather,
   a sailor, was saved by a great Pokémon of the sea, which left him a Silver
   Wing. He wanted it to go to someone who has seen the old carving deep in
   the Whirl Islands.
3. **Find the carving in the Whirl Islands** (Surf and Whirlpool needed). It
   is on B2F, on the wall right next to the door of Lugia's chamber, and says
   the guardian of the seas only wakes for someone carrying a feather of
   silver from its wing.
4. **Go back to the teacher.** She gives you the Silver Wing.
5. **Return to Lugia's chamber** in the Whirl Islands and battle **Lugia**
   (level 40).

The old man in Pewter City, who gives the Silver Wing in the original game,
recognizes the one from Cianwood and does not give a second one.

### Phase 1.7.1: more wild Pokémon in Johto

Eleven species can now be caught in Johto before the Elite Four: Pikachu
(National Park), Clefairy (Mt. Mortar), Houndour (Route 36, night), Murkrow
(Route 37, night), Slugma and Magmar (Burned Tower), Misdreavus (Burned Tower
basement, night), Grimer (Route 34), Electabuzz (Route 38), Chansey (Route 39,
rare) and Larvitar (Dark Cave, Blackthorn side). Every Pokémon that was on
those maps is still there. Details are in
[docs/single_player_changes.md](docs/single_player_changes.md#phase-171--more-wild-pokémon-in-johto).

### Phase 1.7.2: baby Pokémon in the wild

All eight baby Pokémon can be caught in Johto before the Elite Four: Pichu
(Route 36), Cleffa and Tyrogue (Mt. Mortar), Igglybuff (Route 34), Togepi
(Route 35), Smoochum (Ice Path), Elekid (Route 39) and Magby (Burned Tower
basement). Breeding, the Odd Egg and the gift Eggs still work as before.
Details are in
[docs/single_player_changes.md](docs/single_player_changes.md#phase-172--baby-pokémon-in-the-wild).

### Phase 1.8: shiny Pokémon

Shiny Pokémon are much more common. The game still decides it the original
way (by the Pokémon's DVs), with the same colors and sparkle:

| Pokémon | Shiny chance |
|---|---:|
| Wild Pokémon, including fishing, Headbutt, Rock Smash and the Bug-Catching Contest | 10% |
| Starters, Pokémon and Eggs given by NPCs | 14% |
| Legendaries, including Raikou and Entei | 14% |
| Day-Care Eggs | 14% |
| Odd Egg | 14% (unchanged) |
| Red Gyarados | 100% |

A roaming Raikou or Entei stays shiny (or not) for every encounter until it
is caught. Pokémon and Eggs you already have are not changed. Details are
in [docs/SHINY_SYSTEM.md](docs/SHINY_SYSTEM.md).

### Phase 1.8.1: Kanto trainers after the Elite Four

The trainers on Kanto's routes used to be levels 12–38. They now range from
45 near Vermilion to 63 on Route 3, with evolved Pokémon, better moves, held
items and slightly larger teams, and give about three times as much
experience. Gym Leaders, the Elite Four and Red did not change. Every trainer
is listed in [docs/KANTO_TRAINERS.md](docs/KANTO_TRAINERS.md).

### Phase 1.8.2: Kanto gyms

The eight Kanto Gym Leaders now have six Pokémon of their type, each above
the route trainers you can meet before reaching their gym: aces at 57–61 for
the gyms open on arrival (Phase 1.8.4) and 67–70 for Janine, Brock, Blaine and
Blue. The trainers inside the gyms are 3–7 levels below their leader, with
held items.
Red did not change. Every gym is listed in
[docs/KANTO_GYMS.md](docs/KANTO_GYMS.md).

### Phase 1.8.3: Elite Four rematch

With all 16 badges, the Elite Four and Lance use new teams: six Pokémon each
at levels 68–77, with held items and full movesets, and Kingdra on Lance's
team. The rematch can be repeated, and saves that already have 16 badges get
it automatically. Before 16 badges, the League is unchanged. Teams are listed
in [docs/single_player_changes.md](docs/single_player_changes.md#phase-183--elite-four-rematch).

### Phase 1.8.4: difficulty curve after the Elite Four

The whole Kanto progression was checked with real battles using ordinary
teams. The four gyms open as soon as you arrive in Kanto (Lt. Surge, Misty,
Erika, Sabrina) were too strong for that point and now have aces at levels
57–61; the other gyms, the route trainers, the Elite Four rematch and Red did
not change. The report is in [docs/BALANCE.md](docs/BALANCE.md).

### Phase 1.9.1: party-wide experience

Every Pokémon in your party now gains experience from each victory. The ones
that fought get their normal experience; the others get a share of what they
would have earned alone, 50% by default (fainted Pokémon, Eggs and level 100 Pokémon get
nothing). Level-ups, new moves and evolutions happen as usual.

**Phase 1.9.2:** the share can be changed in the Option menu (PARTY EXP: OFF,
×0.25, ×0.5, ×0.6 or ×1), and the Exp. Share now gives its holder full
experience without fighting.

**Phase 1.11.13:** the default share is ×0.5, the one the trainers of Johto and
Kanto are balanced for (it was ×0.25 since Phase 1.9.3). Details are in
[docs/PARTY_EXP_SHARE.md](docs/PARTY_EXP_SHARE.md).

### Phase 1.10.1: type tags in battle

The battle screen now shows the enemy's types as small colored tags next to
its level. They show the current type, so they change with Transform,
Conversion and Conversion2. In the Option menu, TYPE TAGS can be set to FOE
(only the enemy, the default), BOTH or OFF.

<table>
  <tr>
    <td><img src="docs/images/fork/type_tags_foe.png" alt="Type tag of a wild Ekans"></td>
    <td><img src="docs/images/fork/type_tags.png" alt="Type tags of Sandslash and Gyarados"></td>
    <td><img src="docs/images/fork/options_type_tags.png" alt="TYPE TAGS line in the Option menu"></td>
  </tr>
  <tr>
    <td align="center">FOE, the default</td>
    <td align="center">BOTH</td>
    <td align="center">TYPE TAGS in the Option menu</td>
  </tr>
</table>

### Phase 1.10.2: types in the Pokédex

The Pokédex page of every Pokémon you have caught shows its types, with the
same colored tags. Pokémon you have only seen show none, like their height and
weight.

<img src="docs/images/fork/pokedex_types.png" alt="Gyarados in the Pokédex with its Water and Flying tags" width="240">

### Phase 1.11: difficulty overhaul

Every trainer of Johto and Kanto has a new team, for a player who explores, uses
TMs and changes Pokémon along the way:

- **Gym Leaders** from Whitney on have six Pokémon, with moves from TMs and HMs,
  held items and answers to their weaknesses. The Elite Four has five each.
- **Kanto** starts where Johto ends, and Red is the hardest battle of the game.
- **Silver**, Team Rocket, regular trainers and Pokégear rematches keep up with the
  player, and there is one more rematch tier for 16 badges.
- **Jasmine's gym** has trainers.

No battle needs grinding for a player who fights the trainers on the way, with
Party EXP at its default. The method and the results of thousands of emulator
battles are in [docs/JOHTO_DIFFICULTY.md](docs/JOHTO_DIFFICULTY.md) and
[docs/BALANCE.md](docs/BALANCE.md).

### Phases 1.12.1 and 1.12.2: people who know what you have done

Kanto's Gym Leaders, the Elite Four, Lance and some Johto leaders and trainers
react to your title and to your badges, each for a reason of their own. So do
your mother, Prof. Elm and people in many towns.

### Not done yet

- **Planned: narrative expansion (ROM 2.0).** Silver's story, Green, Team
  Rocket's return to Kanto, Giovanni and New Island. Nothing is implemented
  yet; see [docs/NARRATIVE_EXPANSION.md](docs/NARRATIVE_EXPANSION.md)
  (contains spoilers).
- Zapdos, Articuno, Mewtwo and Mew use generic overworld sprites (bird,
  monster and fairy), since Crystal has no sprites for them.
- Candidate two-frame overworld sprites have been prepared for
  [Articuno](artwork/articuno/v4/articuno.png),
  [Mewtwo](artwork/mewtwo/v1/mewtwo.png),
  [Zapdos](artwork/zapdos/v1/zapdos.png) and
  [Mew](artwork/mew/v1/mew.png). Their 16×32 images were converted to the
  game's 2bpp format without pixel loss; they have **not been integrated or
  tested in-game**.

### Building and testing

- Builds with RGBDS 1.0.4 (see [INSTALL.md](INSTALL.md)) using `make`.
- [tools/qa](tools/qa/README.md): the emulator regression suite. One
  command, `python3 tools/qa/run.py`, plays through every feature and fix
  in PyBoy and checks that saves from the previous release still work.
  It needs PyBoy, installed once in a virtual environment:

  ```bash
  python3 -m venv tools/qa/.venv && tools/qa/.venv/bin/pip install pyboy pillow
  ```
- [tools/release](tools/release/make_release.py): builds the IPS patch and
  checksums of a release, for the version in [VERSION](VERSION).


## Based on pret/pokecrystal

[![Build Status][ci-badge]][ci]

This fork is built on [pret/pokecrystal](https://github.com/pret/pokecrystal),
a disassembly of Pokémon Crystal.

Unmodified, the disassembly builds the following ROMs:

- Pokemon - Crystal Version (UE) (V1.0) [C][!].gbc `sha1: f4cd194bdee0d04ca4eac29e09b8e4e9d818c133`
- Pokemon - Crystal Version (UE) (V1.1) [C][!].gbc `sha1: f2f52230b536214ef7c9924f483392993e226cfb`
- Pokemon - Crystal Version (A) [C][!].gbc `sha1: a0fc810f1d4e124434f7be2c989ab5b5892ddf36`
- CRYSTAL_ps3_010328d.bin `sha1: c60d57a24bbe8ecf7cba54ab3f90669f97bd330d`
- CRYSTAL_ps3_us_revise_010710d.bin `sha1: 391ae86b1d5a26db712ffe6c28bbf2a1f804c3c4`
- CGBBYTE1.784.patch `sha1: a25517f60ca0e887d39ec698aa56a0040532a4b3`

To set up the repository, see [INSTALL.md](INSTALL.md).


## See also

- [**FAQ**](FAQ.md)
- [**Documentation**][docs]
- [**Wiki**][wiki] (includes [tutorials][tutorials])
- [**Symbols**][symbols]
- [**Tools**][tools]

You can find us on [Discord (pret, #pokecrystal)](https://discord.gg/d5dubZ3).

For other pret projects, see [pret.github.io](https://pret.github.io/).

[docs]: https://pret.github.io/pokecrystal/
[wiki]: https://github.com/pret/pokecrystal/wiki
[tutorials]: https://github.com/pret/pokecrystal/wiki/Tutorials
[symbols]: https://github.com/pret/pokecrystal/tree/symbols
[tools]: https://github.com/pret/gb-asm-tools
[ci]: https://github.com/pret/pokecrystal/actions
[ci-badge]: https://github.com/pret/pokecrystal/actions/workflows/main.yml/badge.svg
