"""Hand-pixelled V2; preserves every original V1 file and never builds a ROM.

Run: python3 artwork/articuno/v2/build.py
Requires Pillow, make and RGBDS. Resizing is used only to ENLARGE previews.
"""

import hashlib
import json
from pathlib import Path
import runpy
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
V1 = OUT.parent
ROOT = V1.parents[1]
# Reuse serialization/decoding helpers only; V1's main() is never called.
helpers = runpy.run_path(str(V1 / "build.py"), run_name="v1_helpers")
save_png = helpers["save_2bit_grayscale"]
decode_2bpp = helpers["decode_2bpp"]
VALUES = {".": 255, "o": 170, "x": 85, "#": 0}

# Shared, explicitly authored pixels: a seven-pixel-wide chest, fuller face,
# joined feet/tail root, and the same three crest tips and ribbon-tail tip.
CORE = [
    ".......#........",
    ".....#.#.#......",
    ".....#oxo#......",
    "....#oooox#.....",
    "....#oxoxx#.....",
    "....#oooxx#.....",
    "....#oooox#.....",
    "....#oooox#.....",
    "....#oooxx#.....",
    ".....#xxx#......",
    ".....##xx##.....",
    ".......#xox#....",
    ".........#ox#...",
    ".......##ox#....",
    ".....##ox##.....",
    ".....###........",
]

# Fuller four-column wing stencils. Mirror around x=7, without moving CORE.
WINGS = (
    {1: ".##.", 2: "#oo#", 3: "#oxx", 4: "#o#x", 5: ".#xx",
     6: "#o#x", 7: ".#xx", 8: ".#xx", 9: "..##"},
    {4: "...#", 5: ".#ox", 6: "#oox", 7: "#o#x", 8: "#oxx",
     9: "#o#x", 10: "#ox#", 11: "#o#.", 12: ".#.."},
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frames(sheet):
    return [sheet.crop((0, f * 16, 16, f * 16 + 16)) for f in range(2)]


def components4(im):
    remaining = {(x, y) for y in range(16) for x in range(16)
                 if im.getpixel((x, y)) != 255}
    count = 0
    while remaining:
        count += 1
        pending = [remaining.pop()]
        while pending:
            x, y = pending.pop()
            for p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if p in remaining:
                    remaining.remove(p)
                    pending.append(p)
    return count


def main():
    # All pre-existing V1 artifacts, plus the actual technical reference and
    # ROM/symbol/save files, must remain byte-identical throughout this run.
    protected = [p for p in V1.iterdir() if p.is_file()]
    protected += [ROOT / "gfx/icons/ho_oh.png"]
    protected += [p for pattern in ("*.gbc", "*.sym", "*.sav") for p in ROOT.glob(pattern)]
    before = {str(p.relative_to(ROOT)): sha(p) for p in protected}

    snapshot = V1 / "v1/articuno.png"
    snapshot.parent.mkdir(exist_ok=True)
    original = V1 / "articuno.png"
    if snapshot.exists():
        assert snapshot.read_bytes() == original.read_bytes(), "V1 snapshot differs; refusing overwrite"
    else:
        with snapshot.open("xb") as f:
            f.write(original.read_bytes())

    sheet = Image.new("L", (16, 32), 255)
    for f, wing in enumerate(WINGS):
        rows = [list(r) for r in CORE]
        assert len(rows) == 16 and all(len(r) == 16 for r in rows)
        for y, pattern in wing.items():
            assert len(pattern) == 4
            for x, c in enumerate(pattern):
                if c != ".":
                    assert rows[y][x] == rows[y][14 - x] == "."
                    rows[y][x] = rows[y][14 - x] = c
        for y, row in enumerate(rows):
            for x, c in enumerate(row):
                sheet.putpixel((x, y + f * 16), VALUES[c])
    target_png = OUT / "articuno.png"
    save_png(sheet, target_png)
    sheet = Image.open(target_png)
    ho_path = ROOT / "gfx/icons/ho_oh.png"
    assert sheet.size == (16, 32) and sheet.mode == "L"
    assert "transparency" not in sheet.info
    assert target_png.read_bytes()[24:26] == ho_path.read_bytes()[24:26] == b"\x02\x00"
    assert set(sheet.getdata()) == set(Image.open(ho_path).getdata()) == {0, 85, 170, 255}
    pair = frames(sheet)
    # Every common pixel, including all tail pixels, has identical coordinates
    # and shade. Background differences are permitted only in the wing zones.
    for y, row in enumerate(CORE):
        for x, c in enumerate(row):
            if c != ".":
                assert pair[0].getpixel((x, y)) == pair[1].getpixel((x, y)) == VALUES[c]
    changes = [(x, y) for y in range(16) for x in range(16)
               if pair[0].getpixel((x, y)) != pair[1].getpixel((x, y))]
    assert changes and all((x < 4 or x > 10) and 1 <= y <= 12 for x, y in changes)
    for frame in pair:
        assert components4(frame) == 1, "Silhouette must have no isolated pieces"
    wing_y = [sum(y for y, row in wing.items() for c in row if c != ".") /
              sum(c != "." for row in wing.values() for c in row) for wing in WINGS]
    assert wing_y[0] < wing_y[1], "Raised wings must precede lowered wings"

    # Target only the standalone sprite, never any ROM or assembly target.
    target = str((OUT / "articuno.2bpp").relative_to(ROOT))
    result = subprocess.run(["make", target], cwd=ROOT, check=True,
                            capture_output=True, text=True)
    assert not result.stderr.strip(), result.stderr
    data = (OUT / "articuno.2bpp").read_bytes()
    assert len(data) == 128
    assert ImageChops.difference(sheet, decode_2bpp(data, 16, 32)).getbbox() is None

    sources = [("Ho-Oh original", Image.open(ho_path)),
               ("Articuno V1", Image.open(snapshot)), ("Articuno V2", sheet)]
    font = ImageFont.load_default(size=20)
    small = ImageFont.load_default(size=14)
    native = Image.new("RGB", (384, 112), "#e8e8e8")
    draw = ImageDraw.Draw(native)
    native_boxes = []
    for i, (label, src) in enumerate(sources):
        x = 56 + i * 128
        draw.text((12 + i * 128, 12), label, font=small, fill="black")
        native.paste(src, (x, 40))  # EXACT 1x; no resizing
        box = (x, 40, x + 16, 72)
        native_boxes.append(box)
        assert ImageChops.difference(native.crop(box).convert("L"), src).getbbox() is None
    draw.text((12, 88), "1x: cada folha mede 16 x 32 pixels.", font=small, fill="black")
    native.save(OUT / "comparison_native.png")

    large = Image.new("RGB", (912, 664), "#e8e8e8")
    draw = ImageDraw.Draw(large)
    animation = [Image.new("RGB", (912, 304), "#e8e8e8") for _ in range(2)]
    for i, (label, src) in enumerate(sources):
        x = 24 + i * 304
        draw.text((x, 12), label, font=font, fill="black")
        for f, frame in enumerate(frames(src)):
            enlarged = frame.resize((256, 256), Image.Resampling.NEAREST)
            y = 64 + f * 288
            large.paste(enlarged, (x, y))
            draw.text((x, y - 22), f"Quadro {f + 1}", font=small, fill="black")
            # Check the preview pixel-by-pixel: every source pixel -> 16x16 block.
            crop = large.crop((x, y, x + 256, y + 256)).convert("L")
            assert all(crop.getpixel((px, py)) == frame.getpixel((px // 16, py // 16))
                       for py in range(256) for px in range(256))
            animation[f].paste(enlarged, (x, 40))
            ImageDraw.Draw(animation[f]).text((x, 12), label, font=font, fill="black")
    draw.text((24, 630), "16x, vizinho mais proximo. Branco = indice transparente no jogo.",
              font=small, fill="black")
    large.save(OUT / "comparison_16x.png")
    animation[0].save(OUT / "comparison_animated.gif", save_all=True,
                      append_images=animation[1:], duration=200, loop=0, optimize=False)

    assert all(sha(ROOT / p) == digest for p, digest in before.items())
    assert snapshot.read_bytes() == original.read_bytes()
    report = {
        "canvas": [16, 32], "frame_size": [16, 16], "frame_order": ["raised", "lowered"],
        "png_bit_depth": 2, "png_color_type": 0, "alpha_or_trns": False,
        "palette": [0, 85, 170, 255], "transparency": "white maps to 2bpp index 0",
        "head_body_tail_identical_between_frames": True, "only_wings_animate": True,
        "wing_changed_pixels": len(changes), "wing_mean_y": wing_y,
        "silhouette_4_connected": [components4(f) for f in pair],
        "visible_pixels_per_frame": {name: [sum(v != 255 for v in f.getdata()) for f in frames(src)]
                                     for name, src in sources},
        "native_preview_pixel_exact": True, "native_preview_sprite_boxes": native_boxes,
        "16x_preview_pixel_exact": True, "conversion": "make " + target,
        "2bpp_bytes": len(data), "2bpp_roundtrip_pixel_exact": True,
        "manual_pixels_only": True, "automatic_downscaling": False,
        "v1_snapshot_sha256": sha(snapshot), "all_v1_files_unchanged": True,
        "protected_file_sha256": before, "rom_and_symbols_unchanged": True,
        "save_compatibility": "expected to be compatible — validation pending",
        "scope": "Standalone art only; no map integration, ROM build or emulator/save validation.",
    }
    (OUT / "validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(result.stdout)
    print(json.dumps({k: v for k, v in report.items() if k != "protected_file_sha256"}, indent=2))


if __name__ == "__main__":
    main()
