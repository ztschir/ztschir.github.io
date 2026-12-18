"""Rebuild the site's images: headshot sizes, social card, and icons.

Run from the repository root:  python3 tools/make_images.py
Needs Pillow (with WebP and AVIF support), fonttools, and brotli:
    pip install pillow fonttools brotli
The social card text is set below. Change it when the title changes.
"""
import io
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

CARD_NAME = ("Zachary", "Tschirhart, PE")
CARD_ROLE = ("Vice President of Technology", "Sustainment, Austin, Texas")
CARD_LICENSE = "Professional Engineer, TX"
CARD_WEB = "tschirh.art"

repo = Path(__file__).resolve().parent.parent
img_dir = repo / "assets" / "img"
img_dir.mkdir(parents=True, exist_ok=True)


def ttf_bytes(weight):
    """B612 ships as WOFF2 for the web. Pillow needs a plain TrueType copy."""
    font = TTFont(repo / "assets" / "fonts" / f"b612-{weight}.woff2")
    font.flavor = None
    buf = io.BytesIO()
    font.save(buf)
    return buf.getvalue()


BOLD_BYTES, REG_BYTES = ttf_bytes(700), ttf_bytes(400)
BOLD = lambda size: ImageFont.truetype(io.BytesIO(BOLD_BYTES), size)
REG = lambda size: ImageFont.truetype(io.BytesIO(REG_BYTES), size)

PAPER = (245, 248, 250)
SHEET = (255, 255, 255)
INK = (21, 41, 75)
INK2 = (62, 83, 114)
RED = (192, 38, 45)

# 1. Headshot: 4:5 crop of the 720x1080 original, then two widths in three formats.
src = Image.open(repo / "images" / "20250114_zach_0024_web.jpg").convert("RGB")
crop = src.crop((0, 30, 720, 930))  # 720 x 900
for w in (720, 360):
    im = crop if w == 720 else crop.resize((w, int(w * 900 / 720)), Image.LANCZOS)
    base = img_dir / f"zach-tschirhart-{w}"
    im.save(f"{base}.jpg", "JPEG", quality=82, progressive=True)
    im.save(f"{base}.webp", "WEBP", quality=80, method=6)
    im.save(f"{base}.avif", "AVIF", quality=60)

# 2. Social card, 1200 x 630, drawn as a title block.
W, H = 1200, 630
card = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(card)
x0, y0, x1, y1 = 40, 40, 1160, 590
d.rectangle((x0, y0, x1, y1), fill=SHEET)
photo_w = 440
ph = crop.resize((photo_w, int(photo_w * 900 / 720)), Image.LANCZOS)  # 440 x 550
card.paste(ph.crop((0, 0, photo_w, y1 - y0)), (x0, y0))
d.line((x0 + photo_w, y0, x0 + photo_w, y1), fill=INK, width=2)
fields_top = 462
d.line((x0 + photo_w, fields_top, x1, fields_top), fill=INK, width=2)
mid = 905
d.line((mid, fields_top, mid, y1), fill=INK, width=2)
d.rectangle((x0, y0, x1, y1), outline=INK, width=4)

name_font = BOLD(74)
role_font = REG(30)
label_font = REG(20)
value_font = REG(27)
tx = x0 + photo_w + 44
d.text((tx, 86), CARD_NAME[0], font=name_font, fill=INK)
d.text((tx, 172), CARD_NAME[1], font=name_font, fill=INK)
d.text((tx, 300), CARD_ROLE[0], font=role_font, fill=INK)
d.text((tx, 344), CARD_ROLE[1], font=role_font, fill=INK)
d.text((tx, fields_top + 22), "License", font=label_font, fill=INK2)
d.text((tx, fields_top + 56), CARD_LICENSE, font=value_font, fill=INK)
d.text((mid + 28, fields_top + 22), "Web", font=label_font, fill=INK2)
d.text((mid + 28, fields_top + 56), CARD_WEB, font=value_font, fill=RED)
card.save(img_dir / "og-card.jpg", "JPEG", quality=86, progressive=True)

# 3. Icons: "ZT" in B612 Bold on an ink square.
def icon(size, frame=False):
    scale = 4
    S = size * scale
    im = Image.new("RGB", (S, S), INK)
    dr = ImageDraw.Draw(im)
    if frame:
        inset = int(S * 0.085)
        dr.rectangle((inset, inset, S - inset, S - inset), outline=PAPER, width=max(2, int(S * 0.018)))
    font = BOLD(int(S * (0.5 if frame else 0.58)))
    box = dr.textbbox((0, 0), "ZT", font=font)
    tw, th = box[2] - box[0], box[3] - box[1]
    dr.text(((S - tw) / 2 - box[0], (S - th) / 2 - box[1]), "ZT", font=font, fill=PAPER)
    return im.resize((size, size), Image.LANCZOS)

icon(180, frame=True).save(repo / "apple-touch-icon.png", optimize=False)
big = icon(256)
big.save(repo / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

# SVG icon with the letters as outlines, so it needs no font.
font = TTFont(io.BytesIO(BOLD_BYTES))
gs = font.getGlyphSet()
cmap = font.getBestCmap()
upm = font["head"].unitsPerEm
cap = font["OS/2"].sCapHeight
names = [cmap[ord(c)] for c in "ZT"]
adv = sum(gs[n].width for n in names)
box = 32
k = 18 / cap  # cap height of 18 px in a 32 px box
x = (box - adv * k) / 2
y_base = (box + cap * k) / 2
paths = []
for n in names:
    pen = SVGPathPen(gs)
    gs[n].draw(TransformPen(pen, (k, 0, 0, -k, x, y_base)))
    paths.append(pen.getCommands())
    x += gs[n].width * k
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
    '<style>rect{fill:#15294b}path{fill:#f5f8fa}'
    '@media (prefers-color-scheme:dark){rect{fill:#e7eff7}path{fill:#0b2545}}</style>'
    '<rect width="32" height="32"/>'
    + "".join(f'<path d="{p}"/>' for p in paths)
    + "</svg>\n"
)
(img_dir / "icon.svg").write_text(svg)
print("done")
