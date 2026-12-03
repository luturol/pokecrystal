# Kanto caves converter

Converts the Seafoam Islands and Cerulean Cave maps of Pokémon Red
([pret/pokered](https://github.com/pret/pokered)) into Crystal maps drawn with
Crystal's cave tileset. See [docs/single_player_changes.md](../../docs/single_player_changes.md)
(Phase 1.4) for the design.

## Requirements

- Python 3 with [Pillow](https://pypi.org/project/pillow/) (only `render_any.py`
  and the comparison images need it, but `autotile.py` imports it).
- A pokered checkout. By default it is looked for next to this repository
  (`../pokered`); set `POKERED=/path/to/pokered` to use another one.

## Files

| File | Purpose |
|---|---|
| `gen1.py` | Reads Red's maps (`.blk` + cavern blockset) as a grid of steps. |
| `gen2.py` | Reads Crystal's map constants, block files and tileset collision. |
| `autotile.py` | Step classes for Red's maps (wall, floor, water...), the floor-height rule and the renderers. |
| `build2.py` | Turns each step class into a fixed quarter of a Crystal cave metatile. Run it alone to write `cmp_<map>.png` images (Red on the left, Crystal on the right) in the current folder. |
| `reach.py` | Reachability check: every warp, item and legendary reachable in Red must stay reachable in Crystal. It also searches which floor-height edges should be walled on the low side, and prints that list. |
| `flip.py` | The list of edges walled on the low side, as used for the maps in the repository. It is `reach.py`'s output plus the Cerulean Cave 1F entrance edge `((24, 16), (23, 16))`, added by hand so the player can walk straight up from the door. |
| `generate.py` | Writes the new cave metatiles and collision, the 8 `.blk` files and the 8 map scripts. |
| `render_any.py` | `render_any.py <MapName> <tileset> <width> <height>` writes `<MapName>.png` of any map, with step coordinates. |

## Regenerating the maps

From the repository root:

```bash
python3 tools/kanto_caves/reach.py
```

```bash
python3 tools/kanto_caves/generate.py
```

`generate.py` adds metatiles to `data/tilesets/cave_metatiles.bin` and
`data/tilesets/cave_collision.asm` only when an identical one is not already
there, so running it again on the current files changes nothing. It overwrites
`maps/SeafoamIslands*.{asm,blk}` and `maps/CeruleanCave*.{asm,blk}`.

Everything else (map constants, map table, attributes, blocks and script
includes, event flags, wild data, and the Route 20 and Cerulean City
entrances) was edited by hand and is not touched by these scripts.
