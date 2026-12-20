"""Localized edits to an exact Ho-Oh copy, not a redraw of V1 or V2.

Run from any directory: python3 artwork/articuno/v3/build.py
Only standalone V3 art is written. No ROM target, commits or source edits.
"""

import hashlib
import json
from pathlib import Path
import runpy
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
ART = OUT.parent
ROOT = ART.parents[1]
HELPERS = runpy.run_path(str(ART / "build.py"), run_name="serialization_helpers")
VALUES = {".": 255, "o": 170, "x": 85, "#": 0}

# Short replacement runs starting at x=5. Unspecified pixels are NOT drawn:
# they remain exactly as in Ho-Oh, including its asymmetrical wing feathers.
# Keep the original front-facing-left eye/beak pattern; add three crest tips.
HEAD = {0: "..#...", 1: "#oxo#.", 2: "oo##oo", 3: "o#xx#o",
        4: "#o#xx", 5: "oo###"}
# Turn the original straight tail rightward, then back left into a ribbon.
TAIL = {11: "#xx#.", 12: ".#ox#", 13: ".#ox#", 14: "#ox#.", 15: "###.."}
# Two highlight edits per frame, following the original chest animation.
CHEST = (((7, 8), (6, 9)), ((7, 7), (6, 8)))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frames(sheet):
    return [sheet.crop((0, 16 * f, 16, 16 * f + 16)) for f in range(2)]


def is_wing(x, y):
    # The complete external feather structure plus the right shoulder.
    return x <= 4 or x >= 11 or (x == 10 and y >= 4)


def main():
    source_path = ROOT / "gfx/icons/ho_oh.png"
    protected = [p for p in ART.rglob("*") if p.is_file() and OUT not in p.parents]
    protected += [source_path]
    protected += [p for pattern in ("*.gbc", "*.sym", "*.sav") for p in ROOT.glob(pattern)]
    before = {str(p.relative_to(ROOT)): digest(p) for p in protected}
    source = Image.open(source_path).convert("L")
    sheet = source.copy()  # The actual starting point; never use V1/V2 art.
    edits = []
    allowed = set()

    def put(frame, x, y, value, region):
        allowed.add((frame, x, y))
        old = source.getpixel((x, y + frame * 16))
        sheet.putpixel((x, y + frame * 16), value)
        if old != value:
            edits.append({"frame": frame + 1, "x": x, "y": y,
                          "before": old, "after": value, "region": region})

    for f in range(2):
        for region, runs in (("head", HEAD), ("tail", TAIL)):
            for y, row in runs.items():
                for dx, char in enumerate(row):
                    put(f, 5 + dx, y, VALUES[char], region)
        for x, y in CHEST[f]:
            put(f, x, y, 170, "chest")

    target_png = OUT / "articuno.png"
    HELPERS["save_2bit_grayscale"](sheet, target_png)
    loaded = Image.open(target_png)
    assert loaded.size == (16, 32) and loaded.mode == "L"
    assert target_png.read_bytes()[24:26] == source_path.read_bytes()[24:26] == b"\x02\x00"
    assert "transparency" not in loaded.info
    assert set(loaded.getdata()) == set(source.getdata()) == {0, 85, 170, 255}
    assert ImageChops.difference(sheet, loaded).getbbox() is None
    pair, original_pair = frames(loaded), frames(source)
    wing_pixels_checked = 0
    for f in range(2):
        for y in range(16):
            for x in range(16):
                if is_wing(x, y) or (f, x, y) not in allowed:
                    assert pair[f].getpixel((x, y)) == original_pair[f].getpixel((x, y))
                if is_wing(x, y):
                    wing_pixels_checked += 1

    # Alignment is fixed for the new head and tail. Preserve the original
    # chest shading/bob and wing animation, rather than imposing symmetry.
    aligned_regions = {"crest_and_face": (5, 0, 11, 4),
                       "beak_and_neck": (5, 4, 10, 6), "ribbon_tail": (5, 11, 10, 16)}
    for box in aligned_regions.values():
        assert ImageChops.difference(pair[0].crop(box), pair[1].crop(box)).getbbox() is None
    for im in pair:
        for p in ((7, 0), (5, 1), (9, 1), (6, 3)):
            assert im.getpixel(p) == 0  # Three crest tips and a dark eye.
        assert im.getpixel((5, 3)) == 170  # Eye contrast / face highlight.
    original_wing_animation = {(x, y) for y in range(16) for x in range(16)
                               if is_wing(x, y) and original_pair[0].getpixel((x, y))
                               != original_pair[1].getpixel((x, y))}
    new_wing_animation = {(x, y) for y in range(16) for x in range(16)
                          if is_wing(x, y) and pair[0].getpixel((x, y)) != pair[1].getpixel((x, y))}
    assert original_wing_animation == new_wing_animation and new_wing_animation

    target = str((OUT / "articuno.2bpp").relative_to(ROOT))
    result = subprocess.run(["make", target], cwd=ROOT, check=True,
                            capture_output=True, text=True)
    assert not result.stderr.strip(), result.stderr
    data = (OUT / "articuno.2bpp").read_bytes()
    assert len(data) == 128
    assert ImageChops.difference(loaded, HELPERS["decode_2bpp"](data, 16, 32)).getbbox() is None

    sources = [("Ho-Oh original", source), ("Articuno V1", Image.open(ART / "articuno.png")),
               ("Articuno V2", Image.open(ART / "v2/articuno.png")), ("Articuno V3", loaded)]
    small, font = ImageFont.load_default(size=14), ImageFont.load_default(size=20)
    native = Image.new("RGB", (512, 112), "#e8e8e8")
    draw = ImageDraw.Draw(native)
    for i, (label, im) in enumerate(sources):
        x = 56 + i * 128
        draw.text((12 + i * 128, 12), label, font=small, fill="black")
        native.paste(im, (x, 40))
        assert ImageChops.difference(native.crop((x, 40, x + 16, 72)).convert("L"), im).getbbox() is None
    draw.text((12, 88), "1x: cada folha ocupa exatamente 16 x 32 pixels.", font=small, fill="black")
    native.save(OUT / "comparison_native.png")

    large = Image.new("RGB", (1152, 664), "#e8e8e8")
    draw = ImageDraw.Draw(large)
    animations = [Image.new("RGB", (1152, 304), "#e8e8e8") for _ in range(2)]
    for i, (label, im) in enumerate(sources):
        x = 16 + i * 288
        draw.text((x, 12), label, font=font, fill="black")
        for f, frame in enumerate(frames(im)):
            enlarged = frame.resize((256, 256), Image.Resampling.NEAREST)
            y = 64 + f * 288
            large.paste(enlarged, (x, y))
            draw.text((x, y - 22), f"Quadro {f + 1}", font=small, fill="black")
            crop = large.crop((x, y, x + 256, y + 256)).convert("L")
            assert all(crop.getpixel((px, py)) == frame.getpixel((px // 16, py // 16))
                       for py in range(256) for px in range(256))
            animations[f].paste(enlarged, (x, 40))
            ImageDraw.Draw(animations[f]).text((x, 12), label, font=font, fill="black")
    draw.text((16, 630), "16x, vizinho mais proximo. Branco = indice transparente no jogo.",
              font=small, fill="black")
    large.save(OUT / "comparison_16x.png")
    animations[0].save(OUT / "comparison_animated.gif", save_all=True,
                       append_images=animations[1:], duration=200, loop=0, optimize=False)

    # Native-coordinate diff, for auditing the localized ROM-hack edits.
    (OUT / "pixel_edits.json").write_text(json.dumps(edits, indent=2) + "\n")
    assert all(digest(ROOT / name) == value for name, value in before.items())
    report = {
        "starting_image": "gfx/icons/ho_oh.png", "starting_image_sha256": digest(source_path),
        "method": "copy Ho-Oh; apply localized pixel edits; no redraw, scaling or mirroring",
        "canvas": [16, 32], "frame_size": [16, 16], "palette": [0, 85, 170, 255],
        "png_bit_depth": 2, "png_color_type": 0, "alpha_or_trns": False,
        "transparency": "white -> 2bpp index 0, same as Ho-Oh",
        "changed_pixels_per_frame": [sum(e["frame"] == f for e in edits) for f in (1, 2)],
        "unchanged_pixels_total": 512 - len(edits),
        "changed_regions": ["head", "chest highlights", "tail"],
        "unaltered_wing_pixels_checked": wing_pixels_checked,
        "wing_animation_identical_to_ho_oh": True,
        "wing_mask": "x <= 4 or x >= 11 or (x == 10 and y >= 4), in each 16x16 frame",
        "new_head_and_tail_alignment_exact": aligned_regions,
        "original_body_shading_animation_preserved_except_two_highlights_per_frame": True,
        "crest_and_eye_landmarks_checked": True,
        "visible_pixels_per_frame": {label: [sum(v != 255 for v in f.getdata()) for f in frames(im)]
                                     for label, im in sources},
        "native_and_16x_previews_pixel_exact": True,
        "pipeline": "make " + target, "2bpp_bytes": 128, "2bpp_roundtrip_pixel_exact": True,
        "previous_versions_and_rom_unchanged": True, "protected_file_sha256": before,
        "save_compatibility": "expected to be compatible — validation pending",
        "scope": "Standalone art; no ROM integration, build, emulator testing or commit.",
    }
    (OUT / "validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(result.stdout)
    print(json.dumps({k: v for k, v in report.items() if k != "protected_file_sha256"}, indent=2))


if __name__ == "__main__":
    main()
