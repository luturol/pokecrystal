# Single-player changes (fork roadmap)

This fork changes Pokémon Crystal so the whole Pokédex can be completed in one
single-player save, without trading, linking or another game version, while
keeping the original Generation II feel.


## Roadmap

| Phase | Scope | Status |
|---|---|---|
| 1 | Missing species in the wild, legendary and gift events, GS Ball | Done |
| 1.3 | Single-player evolutions and the Goldenrod evolution shop | Done |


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

The items keep their held effects (King's Rock flinch, Metal Coat Steel boost,
Dragon Scale Dragon boost), and the original trade evolutions are unchanged:
trading the Pokémon while it holds the item still evolves it.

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


## Known limitations

- Because sell prices are half the new base prices, held items found on wild
  Pokémon (e.g. a King's Rock on a wild Slowpoke) now sell for more than before
  (2,500 instead of 50). This is a grind, not a loop, but it is a change.
- Moon Stone had a price of 0 (unsellable); it now sells for 1,500.
- Item evolutions cannot be cancelled, matching how evolution stones behave in
  Generation II.
