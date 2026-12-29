# Green, version 2 — approved

Used as `gfx/trainers/green.png` and `gfx/sprites/green.png`. Asked for by the project owner after comparing version 1
with the game's own characters ([comparison](../comparison/battle.png)).

- `green_battle.png`: **based on the game's own picture of Whitney**
  (`gfx/trainers/whitney.png`), with green clothes and brown hair.
  `battle_grid.txt` is its pixel grid.
- `green_walk.png`: a new walking sprite, with a green dress.
- `preview.png`, `walk.gif`: for review only.

**Two palettes.** A picture has two colors besides black and white, and a sprite has
one besides skin and black. Here the upper part (16 rows of the picture, 8 of the
sprite) is meant for a brown palette and the rest for a green one, so the PNG files
alone show green hair. The engine does it only for her: `_CGB_BattleColors` for
the picture and `InitSprites` for the sprite.
