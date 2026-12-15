"""make_recomp_ui_art.py - draw Shadowgreat's own art for recomp-ui's launcher.

    python tools/make_recomp_ui_art.py <path to LatoLatin-Bold.ttf>

recomp-ui's repo ships logos and pictures of other people's products (console
logos, a photo of the NES pad, box art). A NES build of recomp-ui needs three
of them, so tools/package.py puts these files in their place in the zip:

    packaging/recomp-ui-art/common/img/brand_mark.tga     (launcher fallback logo)
    packaging/recomp-ui-art/consoles/nes/img/brand_nes.tga (launcher header logo)
    packaging/recomp-ui-art/consoles/nes/img/pad_nes.tga   (controls page picture)

Same TGA layout as recomp-ui's (32-bit BGRA, uncompressed, top-left origin),
small enough for the pre-commit hook's 512 KiB limit. Everything is drawn here from shapes, plus the Lato font (OFL-1.1).
Needs Pillow. Run it again only to change the art; the .tga files are committed.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "packaging", "recomp-ui-art")
SS = 4                                    # drawn 4x bigger, then scaled down (smooth edges)

BOX = (28, 28, 34, 255)
FRAME = (214, 64, 47, 255)
BARS = (58, 58, 68, 255)
FLAME_OUT = (243, 132, 32, 255)
FLAME_MID = (255, 196, 61, 255)
FLAME_IN = (255, 240, 190, 255)
HANDLE = (110, 70, 36, 255)
GOLD = (242, 184, 75, 255)


def save_tga(img, rel):
    img = img.convert("RGBA")
    w, h = img.size
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    header = bytes([0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, w & 255, w >> 8, h & 255, h >> 8, 32, 40])
    r, g, b, a = img.split()
    body = Image.merge("RGBA", (b, g, r, a)).tobytes()      # BGRA, rows top to bottom
    with open(path, "wb") as f:
        f.write(header + body)
    print("wrote %s (%dx%d)" % (os.path.relpath(path, ROOT), w, h))


def icon(size):
    """The torch in the gate, as in shadowgreat.png, drawn as smooth shapes."""
    s = size * SS
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = s / 256.0
    d.rounded_rectangle([8 * u, 8 * u, 248 * u, 248 * u], radius=30 * u, fill=BOX,
                        outline=FRAME, width=round(7 * u))
    lw = round(6 * u)
    d.arc([40 * u, 30 * u, 216 * u, 170 * u], 180, 360, fill=BARS, width=lw)        # arch
    for x in (40, 216):
        d.line([x * u, 100 * u, x * u, 222 * u], fill=BARS, width=lw)
    for x in (75, 110, 146, 181):
        d.line([x * u, 50 * u if x in (110, 146) else 64 * u, x * u, 222 * u], fill=BARS, width=lw)
    for y in (110, 160, 205):
        d.line([40 * u, y * u, 216 * u, y * u], fill=BARS, width=lw)
    d.polygon([(122 * u, 182 * u), (134 * u, 182 * u), (131 * u, 222 * u), (125 * u, 222 * u)], fill=HANDLE)
    d.rectangle([114 * u, 176 * u, 142 * u, 184 * u], fill=GOLD)
    d.polygon([(128 * u, 58 * u), (160 * u, 128 * u), (148 * u, 172 * u), (108 * u, 172 * u), (96 * u, 128 * u)],
              fill=FLAME_OUT)
    d.polygon([(128 * u, 86 * u), (150 * u, 132 * u), (142 * u, 166 * u), (114 * u, 166 * u), (106 * u, 132 * u)],
              fill=FLAME_MID)
    d.ellipse([118 * u, 136 * u, 138 * u, 166 * u], fill=FLAME_IN)
    return im.resize((size, size), Image.LANCZOS)


def brand_mark():
    w, h = 248, 178                       # recomp-ui's shape at half size; shown at 44x33
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    im.alpha_composite(icon(h), ((w - h) // 2, 0))
    return im


def brand_nes(font_path):
    w, h = 512, 128                       # shown 32 px high, so 128 px wide (limit 130)
    s = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    text = "SHADOWGREAT"
    size = 200 * SS
    while True:
        font = ImageFont.truetype(font_path, size)
        l, t, r, b = d.textbbox((0, 0), text, font=font)
        if r - l <= (w - h - 24) * SS and b - t <= 0.62 * h * SS:
            break
        size -= SS
    x = (h + 24) * SS - l
    y = (h * SS - (b - t)) // 2 - t
    d.text((x, y), text, font=font, fill=GOLD)
    im = s.resize((w, h), Image.LANCZOS)
    im.alpha_composite(icon(h), (0, 0))
    return im


def pad_nes(font_path):
    w, h = 320, 152
    s = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    k = SS
    d.rounded_rectangle([4 * k, 8 * k, 316 * k, 144 * k], radius=16 * k, fill=(46, 46, 56, 255),
                        outline=(84, 84, 98, 255), width=3 * k)
    d.rounded_rectangle([18 * k, 24 * k, 302 * k, 128 * k], radius=10 * k, fill=BOX)
    d.line([30 * k, 34 * k, 290 * k, 34 * k], fill=FRAME, width=3 * k)              # accent stripe
    cx, cy, a, t = 72, 80, 28, 10                                                     # direction pad
    d.rounded_rectangle([(cx - t) * k, (cy - a) * k, (cx + t) * k, (cy + a) * k], radius=3 * k, fill=(96, 96, 110, 255))
    d.rounded_rectangle([(cx - a) * k, (cy - t) * k, (cx + a) * k, (cy + t) * k], radius=3 * k, fill=(96, 96, 110, 255))
    d.ellipse([(cx - 4) * k, (cy - 4) * k, (cx + 4) * k, (cy + 4) * k], fill=(70, 70, 82, 255))
    small = ImageFont.truetype(font_path, 9 * k)
    for x, label in ((132, "SELECT"), (174, "START")):                                # small pill buttons
        d.rounded_rectangle([(x - 15) * k, 86 * k, (x + 15) * k, 96 * k], radius=5 * k, fill=(96, 96, 110, 255))
        d.text((x * k, 76 * k), label, font=small, fill=GOLD, anchor="mm")
    big = ImageFont.truetype(font_path, 12 * k)
    for x, label in ((232, "B"), (274, "A")):                                         # round buttons
        d.ellipse([(x - 16) * k, 72 * k, (x + 16) * k, 104 * k], fill=FLAME_OUT, outline=(150, 70, 20, 255), width=2 * k)
        d.text((x * k, 116 * k), label, font=big, fill=GOLD, anchor="mm")
    return s.resize((w, h), Image.LANCZOS)


def main():
    if len(sys.argv) != 2 or not os.path.isfile(sys.argv[1]):
        sys.exit(__doc__)
    font = sys.argv[1]
    save_tga(brand_mark(), "common/img/brand_mark.tga")
    save_tga(brand_nes(font), "consoles/nes/img/brand_nes.tga")
    save_tga(pad_nes(font), "consoles/nes/img/pad_nes.tga")


if __name__ == "__main__":
    main()
