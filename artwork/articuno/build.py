"""Reproduce and validate the standalone Articuno art; never build a ROM.

Run from any directory with Python 3 and Pillow. Requires RGBDS 1.0.4 and make.
The explicit pixel stencils are the manual refinement, not resized output.
"""

import hashlib
import json
from pathlib import Path
import struct
import subprocess
import zlib

from PIL import Image, ImageChops, ImageDraw, ImageFont


OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
VALUES = {".": 255, "o": 170, "x": 85, "#": 0}

# Hand-refined common pixels. White is reserved for the transparent index;
# even the breast highlight is light gray, never white.
CORE = [
    ".......#........",
    ".....#.#.#......",
    ".....#oxo#......",
    ".....#ooo#......",
    ".....#xox#......",
    "......#o#.......",
    ".....#ooo#......",
    ".....#ooo#......",
    ".....#oox#......",
    "......#x#.......",
    ".....#.#x#......",
    "........#ox#....",
    ".........#ox#...",
    ".......##ox#....",
    ".....##ox##.....",
    ".....###........",
]

# Left wing pixels; right wings mirror across x=7. Only these pixels animate.
WINGS = (
    {2: "##...", 3: "#o#..", 4: "#oo#.", 5: ".#ox#",
     6: "#oox#", 7: ".#ox#", 8: "..##."},
    {6: "...##", 7: "..#ox", 8: ".#oox", 9: "#oo#.", 10: "#o#.."},
)


def save_2bit_grayscale(im, path):
    """Match Ho-Oh's PNG color type 0, bit depth 2, and lack of alpha."""
    def chunk(kind, payload):
        return (struct.pack(">I", len(payload)) + kind + payload
                + struct.pack(">I", zlib.crc32(kind + payload)))

    rows = bytearray()
    for y in range(im.height):
        rows.append(0)  # PNG filter: none
        for x in range(0, im.width, 4):
            packed = 0
            for dx in range(4):
                value = im.getpixel((x + dx, y))
                assert value in VALUES.values()
                packed = (packed << 2) | (value // 85)
            rows.append(packed)
    header = struct.pack(">IIBBBBB", im.width, im.height, 2, 0, 0, 0, 0)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
                     + chunk(b"IDAT", zlib.compress(bytes(rows), 9))
                     + chunk(b"IEND", b""))


def decode_2bpp(data, width, height):
    """Decode GB bitplanes independently, in rgbgfx's default tile order."""
    assert len(data) == width * height // 4
    im = Image.new("L", (width, height))
    offset = 0
    for ty in range(0, height, 8):
        for tx in range(0, width, 8):
            for y in range(8):
                lo, hi = data[offset:offset + 2]
                offset += 2
                for x in range(8):
                    bit = 7 - x
                    index = ((lo >> bit) & 1) | (((hi >> bit) & 1) << 1)
                    im.putpixel((tx + x, ty + y), (255, 170, 85, 0)[index])
    return im


def protected_hashes():
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for pattern in ("*.gbc", "*.sym", "*.sav")
            for p in ROOT.glob(pattern)}


def main():
    protected_before = protected_hashes()
    ho_path = ROOT / "gfx/icons/ho_oh.png"
    ho = Image.open(ho_path).convert("L")
    source = Image.open(OUT / "visual_reference.png").convert("L")
    # Keep the literal nearest-neighbor draft to make manual changes auditable.
    draft = source.resize((16, 32), Image.Resampling.NEAREST).point(
        lambda v: min(VALUES.values(), key=lambda n: abs(n - v)))
    save_2bit_grayscale(draft, OUT / "downscaled_draft.png")

    sheet = Image.new("L", (16, 32), 255)
    for frame, wing in enumerate(WINGS):
        rows = [list(row) for row in CORE]
        assert len(rows) == 16 and all(len(row) == 16 for row in rows)
        for y, pattern in wing.items():
            for x, char in enumerate(pattern):
                if char != ".":
                    rows[y][x] = rows[y][14 - x] = char
        for y, row in enumerate(rows):
            for x, char in enumerate(row):
                sheet.putpixel((x, y + 16 * frame), VALUES[char])
    path = OUT / "articuno.png"
    save_2bit_grayscale(sheet, path)
    loaded = Image.open(path)
    assert loaded.size == (16, 32)
    assert loaded.mode == "L" and "transparency" not in loaded.info
    assert path.read_bytes()[24:26] == ho_path.read_bytes()[24:26] == b"\x02\x00"
    assert set(loaded.getdata()) == set(ho.getdata()) == {0, 85, 170, 255}
    frames = [loaded.crop((0, f * 16, 16, f * 16 + 16)) for f in range(2)]

    regions = {"head_and_crest": (5, 0, 10, 6), "body": (5, 6, 10, 11),
               "tail": (5, 11, 13, 16)}
    for box in regions.values():
        assert ImageChops.difference(frames[0].crop(box), frames[1].crop(box)).getbbox() is None
    changed = [(x, y) for y in range(16) for x in range(16)
               if frames[0].getpixel((x, y)) != frames[1].getpixel((x, y))]
    assert changed and all((x < 5 or x > 9) and 2 <= y <= 10 for x, y in changed)
    for frame in frames:
        for point in ((5, 1), (7, 0), (9, 1), (5, 15)):
            assert frame.getpixel(point) == 0
        # No isolated flecks: the complete silhouette is 8-connected.
        remaining = {(x, y) for y in range(16) for x in range(16)
                     if frame.getpixel((x, y)) != 255}
        pending = [remaining.pop()]
        while pending:
            x, y = pending.pop()
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if (x + dx, y + dy) in remaining:
                        remaining.remove((x + dx, y + dy))
                        pending.append((x + dx, y + dy))
        assert not remaining, "Disconnected silhouette"

    # Exercise the actual Makefile rule, explicitly targeting only this asset.
    target = str((OUT / "articuno.2bpp").relative_to(ROOT))
    result = subprocess.run(["make", target], cwd=ROOT, check=True,
                            capture_output=True, text=True)
    print(result.stdout, end="")
    assert not result.stderr.strip(), result.stderr
    data = (OUT / "articuno.2bpp").read_bytes()
    assert len(data) == 128  # 8 tiles, 4 tiles / frame, 16 bytes / tile
    assert ImageChops.difference(loaded, decode_2bpp(data, 16, 32)).getbbox() is None

    font = ImageFont.load_default(size=18)
    small = ImageFont.load_default(size=14)
    preview = Image.new("RGB", (656, 716), "#e8e8e8")
    draw = ImageDraw.Draw(preview)
    draw.text((24, 14), "Ho-Oh original", font=font, fill="black")
    draw.text((352, 14), "Articuno", font=font, fill="black")
    for f in range(2):
        top = 72 + f * 312
        label = "Quadro 1 - asas levantadas" if f == 0 else "Quadro 2 - asas abaixadas"
        draw.text((352, top - 24), label, font=small, fill="black")
        draw.text((24, top - 24), f"Quadro {f + 1}", font=small, fill="black")
        for x, im in ((24, ho.crop((0, f * 16, 16, f * 16 + 16))), (352, frames[f])):
            preview.paste(im.resize((256, 256), Image.Resampling.NEAREST), (x, top))
    draw.text((24, 668), "Ampliacao 16x por vizinho mais proximo. Cada quadro: 16 x 16.",
              font=small, fill="black")
    draw.text((24, 690), "O branco representa o indice transparente no jogo.", font=small, fill="black")
    preview.save(OUT / "comparison.png")
    animation = [f.resize((256, 256), Image.Resampling.NEAREST) for f in frames]
    animation[0].save(OUT / "articuno_preview.gif", save_all=True,
                      append_images=animation[1:], duration=200, loop=0, optimize=False)
    for i, frame in enumerate(frames, 1):
        frame.resize((256, 256), Image.Resampling.NEAREST).save(OUT / f"frame_{i}_16x.png")

    assert protected_hashes() == protected_before, "ROM, symbols or save changed"
    report = {
        "dimensions": [16, 32], "frame_dimensions": [16, 16], "frames": 2,
        "frame_order": ["wings raised", "wings lowered"],
        "png_bit_depth": 2, "png_color_type": "grayscale (0)",
        "grayscale_values": [0, 85, 170, 255], "alpha_channel": False,
        "transparency": "white -> 2bpp index 0, matching Ho-Oh",
        "identical_regions_in_both_frames": regions,
        "changed_pixels_between_frames": len(changed), "changes_only_in_wings": True,
        "silhouettes_8_connected": True,
        "manually_changed_pixels_from_downscaled_draft": sum(
            a != b for a, b in zip(draft.getdata(), sheet.getdata())),
        "pipeline": "make " + target, "pipeline_warnings": [],
        "rgbgfx_version": subprocess.check_output(["rgbgfx", "--version"], text=True).strip(),
        "2bpp_bytes": len(data), "2bpp_tiles": 8, "2bpp_roundtrip_pixel_exact": True,
        "rom_symbols_saves_unchanged": True, "protected_file_sha256": protected_before,
        "save_compatibility": "expected to be compatible — validation pending",
        "scope": "Standalone art; not integrated. No ROM build, save migration or emulator testing.",
        "preview_frame_duration_ms": 200,
        "preview_timing": "For visual review only; does not define in-game timing.",
    }
    (OUT / "validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
