# Articuno overworld sprite — standalone candidate

`articuno.png` is a native 16×32 PNG containing two 16×16 frames:
raised wings, then lowered wings. It is not referenced by the ROM.

## Art and references

- Technical reference: `../../gfx/icons/ho_oh.png`.
- Visual reference: `visual_reference.png`, the previously generated Articuno
  sheet, copied here so this work is reproducible.
- `downscaled_draft.png` is the nearest-neighbor reduction and four-tone
  quantization of that visual reference, before manual pixel refinement.
- `build.py` contains the hand-authored final pixel grid and wing stencils.
  206 pixels differ from the automatic draft. Crest, eyes, breast and tail
  were reconstructed for the small grid; only the wings animate.

The previous reference was produced with the built-in image generator using
the Ho-Oh PNG as input, requesting an Articuno adaptation with its three-point
crest, long tail, two vertically stacked wing poses and four grayscale tones.
This candidate was refined directly in pixels with Python/Pillow, as requested;
no new image generation call was used for this refinement.

## Palette and transparency

Like Ho-Oh, this is a **2-bit grayscale PNG**, not an RGBA image. Values are
0, 85, 170 and 255. The PNG itself has no alpha or `tRNS` transparency. The
Makefile's `rgbgfx --colors dmg` maps white to transparent Game Boy sprite
index 0; light gray, dark gray and black become indices 1, 2 and 3. White
is reserved for empty space, including gaps in the silhouette. The game
supplies the final colors through its object palette.

## Reproduce and validate

From the repository root, with Pillow and RGBDS 1.0.4 installed:

```sh
python3 artwork/articuno/build.py
```

This invokes only `make artwork/articuno/articuno.2bpp`, never the ROM target.
The generated 2bpp file is ignored by Git, following the repository convention.

The checks cover exact canvas dimensions, PNG bit depth, grayscale values,
transparency conventions, identical head/body/tail regions, wing-only changes,
connected silhouettes, and conversion through the actual graphics rule.
An independent 2bpp decoder verifies every pixel after conversion: 8 tiles,
128 bytes total. Results are in `validation.json`.

## Previews

- `comparison.png`: both frames next to the original Ho-Oh, enlarged 16×
  with nearest-neighbor sampling.
- `frame_1_16x.png`, `frame_2_16x.png`: individual enlarged frames.
- `articuno_preview.gif`: a two-frame preview, 200 ms per frame. This timing
  is for review only and does not configure the game's animation speed.

## Integration status and save compatibility

The asset format is validated. Map integration, palette selection, sprite
loading and in-emulator appearance remain untested. No maps, constants,
engine code, ROM or symbol files were changed; no commit was created.
ROM and symbol SHA-256 hashes were checked before and after the work.

Save compatibility classification: **expected to be compatible — validation
pending** for any future integration. No ROM change or save migration is part
of this standalone art delivery. The emulator regression runner was not run
because its normal workflow builds ROMs, which this request prohibits.
