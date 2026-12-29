# Giovanni, version 2 — number 4 approved

The project owner approved number 4 (`giovanni_battle_4.png`
and `giovanni_walk_1_and_2.png` in the red palette). Used as `gfx/trainers/giovanni.png` and
`gfx/sprites/giovanni.png`. Three dark suits with a red R, on the pose and face of Red
and Blue's Giovanni; FireRed and LeafGreen's (charcoal suit, open white shirt, red R on
a light patch) and HeartGold and SoulSilver's were looked at as references, and nothing
was copied from them. Each uses only the colors that the game gives to every trainer:
white, black and two more.

| | Two colors | What it costs |
| --- | --- | --- |
| 1. black suit | skin, red | the folds are thin white lines |
| 2. charcoal suit | charcoal, red | no color is left for the skin: a white face with charcoal shadows |
| 3. black uniform | skin, red | less of the boss in a suit, nearer to a grunt |

- `giovanni_battle_N.png`, `battle_grid_N.txt`: the pictures.
- `giovanni_walk_*.png`: the walking sprites, for the red palette. Nobody on the map can
  have charcoal and skin, so 1 and 2 share a black suit.
- `emulator.png`: the three in the emulator, in a trial copy of the game.
- `giovanni_battle_4.png`, `emulator_charcoal.png`: a fourth one, with charcoal, skin and
  a red R together. The two tiles of the R have a palette of their own, in the slot that
  Green's hair uses, so `_CGB_BattleColors` has to know him. It was first tried
  in a copy. In the file alone the R has the color of the skin.
