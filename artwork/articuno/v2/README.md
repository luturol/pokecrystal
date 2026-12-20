# Articuno V2 — standalone pixel refinement

`articuno.png` is V2. The original `../articuno.png` and all original V1
artifacts are unchanged. `../v1/articuno.png` is an explicit byte-identical
V1 snapshot, checked by SHA-256. Nothing is integrated into the ROM.

V2 was drawn directly using the pixel stencils in `build.py`, without image
generation, automatic downscaling, antialiasing or palette interpolation.
The torso is seven pixels wide instead of five, the face and wing masses
are fuller, and the feet/tail root join the body. Feather notches retain
solid connections. The three crest tips and long ribbon tail are preserved.
Only the wings change between frames.

| Visible pixels | Frame 1 | Frame 2 |
|---|---:|---:|
| Original Ho-Oh | 146 | 151 |
| Articuno V1 | 114 | 98 |
| Articuno V2 | 143 | 141 |

Pixel counts help compare density, but are not a substitute for visual review.

## Dimension check

Exactly 16×32, with two vertically stacked 16×16 frames: wings raised first,
then lowered. This is a native raster asset, not an enlarged source image.

## Palette check

Matches Ho-Oh's 2-bit grayscale PNG: 0, 85, 170 and 255. No alpha or `tRNS`.
White maps to Game Boy sprite transparency index 0 through `--colors dmg`.
The actual blue object palette would be selected during future integration.

## Frame alignment check

Every head, body and tail pixel is identical at the same coordinate in both
frames. All changes are restricted to the wing regions. Both silhouettes
are fully 4-connected, with no isolated pieces. Wing vertical positions
are checked to ensure the first pose is raised relative to the second.

## Comparison files

- `comparison_native.png`: Ho-Oh, V1 and V2 at actual 1× raster resolution.
  Each sprite sheet occupies 16×32 image pixels; labels and margins surround it.
- `comparison_16x.png`: the same order, both frames enlarged exactly 16×
  with nearest-neighbor sampling.
- `comparison_animated.gif`: the three animations together, 200 ms per frame
  for review only; this does not configure the game's animation speed.

The PNG comparisons are programmatically checked against their source pixels.
An image viewer may scale the whole preview; use 100% zoom for native review.

## Reproduction and conversion

```sh
python3 artwork/articuno/v2/build.py
```

Requires Pillow, make and RGBDS. The script uses V1's serialization/decoding
helpers without invoking V1's build routine. Only V2 files are regenerated.
It invokes `make artwork/articuno/v2/articuno.2bpp`, never a ROM target.
The converter produces 128 bytes and an independent decoder confirms an exact
pixel round-trip. Results and protected-file hashes are in `validation.json`.

## ROM and save compatibility

No ROM, map, engine, persistent identifier, symbol or existing V1 file was
modified. No commit was created. Pre-existing artifact, reference, ROM and
symbol hashes were checked before and after the work.

Save compatibility: **expected to be compatible — validation pending** for
future integration. This delivery is standalone art; it makes no ROM or save
change. No in-emulator or battery-save compatibility claim is made. The full
regression suite was not run because its normal workflow builds ROMs.
