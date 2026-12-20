# Articuno V3 — localized Ho-Oh ROM-hack edit

V3 starts with an actual `Image.copy()` of `gfx/icons/ho_oh.png`. It does not
use V1 or V2 as construction inputs. Those versions are read only for the
comparison images and are protected by SHA-256 checks.

The only edits are short manually authored pixel runs in the head and tail,
plus two chest highlight pixels per frame. No wing is generated, mirrored,
resized or redrawn. The original asymmetrical feather outlines, perspective,
wing shading and animation are retained.

- Frame 1: 21 pixels changed from Ho-Oh.
- Frame 2: 34 pixels changed from Ho-Oh.
- 457 of 512 pixels remain identical to Ho-Oh.
- Three crest tips, a dark eye with a contrasting face highlight, and a
  tail that bends right then returns left replace the original straight tail.

Every modification is listed with frame, coordinates, original shade, new
shade and region in `pixel_edits.json`. The construction uses direct pixel
editing; it does not call an image generator or downscale an illustration.

## Dimensions and palette

`articuno.png` is exactly 16×32, containing two vertically stacked 16×16
frames. It matches the source PNG's grayscale color type and 2-bit depth:
0, 85, 170 and 255. There is no alpha channel or `tRNS`. White becomes
transparent sprite index 0 in the existing `rgbgfx --colors dmg` conversion.

## Animation and alignment

The new crest/face, beak/neck and ribbon-tail regions are identical at the
same coordinates in both frames. The original torso shading animation is
retained except for the four listed highlight edits. Neither frame is moved.

For each frame, all pixels at `x <= 4`, `x >= 11`, and `x == 10, y >= 4`
are checked against Ho-Oh. This preserves the external feather structure
and right shoulder exactly. All other pixels outside the explicit edit
regions are also checked. The animation differences in the protected wing
regions are exactly the same as in the original sprite.

## Comparisons

All comparisons use the order **Ho-Oh, Articuno V1, V2, V3**:

- `comparison_native.png`: each sheet occupies exactly 16×32 pixels,
  without scaling. View at 100% zoom for native resolution.
- `comparison_16x.png`: both frames enlarged 16× with nearest-neighbor
  sampling, without interpolation or additional sprite colors.
- `comparison_animated.gif`: four animations side by side, 200 ms per
  frame for review; this does not define the game's animation timing.

Native and enlarged PNG crops are checked pixel-for-pixel against their
source sheets. The GIF was also checked against all eight source frames.

## Reproduce and validate

```sh
python3 artwork/articuno/v3/build.py
```

Requires Python, Pillow, make and RGBDS. Serialization/decoding helpers are
loaded from the first art script without executing its build routine.
Only `make artwork/articuno/v3/articuno.2bpp` is invoked: this produces eight
tiles / 128 bytes, which are independently decoded and checked against every
source pixel. No ROM target is built. Results are in `validation.json`.

## Preservation and save compatibility

All previous artifacts, the original Ho-Oh, ROM and symbol files retain
their pre-task SHA-256 hashes. Nothing was integrated, overwritten or committed.
No game code, map data, persistent identifiers or save layout was changed.

Save compatibility: **expected to be compatible — validation pending** for
future integration. This is standalone art only; no emulator or battery-save
validation has been performed. The full regression suite was not invoked
because its normal workflow builds ROMs, contrary to this request.
