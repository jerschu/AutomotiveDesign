#!/usr/bin/env python3
"""Build the cover photographs for the three books.

Reads the raw shots in src/, crops each one to the print it becomes, and
turns it into a two-ink duotone (deep navy shadow -> warm paper highlight)
so all three covers share one palette no matter what the raw shots looked
like.  Writes the JPEGs and scenes.tex, the card table cover-art.tex inputs.

    python make-covers.py            # all books

After regenerating, delete each book's main.memo.dir: the cover picture is
cached and would otherwise keep the old files.
"""

import os

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")

# Two-ink palette: navy shadows, cool mid, warm paper highlights.
STOPS = [
    (0.00, (6, 18, 28)),
    (0.30, (27, 62, 80)),
    (0.66, (118, 156, 166)),
    (1.00, (243, 238, 226)),
]

# The pile, shared by all three books: x, y (cm from the page's bottom-left),
# w, h (outer size, white border included), angle in degrees -- listed back to
# front, so a later print covers an earlier one.  The big ones carry the area,
# the small ones sit on top; five bleed off the page edges, and the tallest
# bury under the band while the rest stop short of it so the pile's top edge
# is ragged rather than a rule.  Card 14 sits at the right edge, behind the
# prints in front of it and filling the wedge they would otherwise leave.
GEOMETRY = [
    (-1.37, -2.40, 10.65, 8.82, -7),    # 1  big, bottom-left, bleeds left
    (5.40, 2.43, 10.90, 8.32, +6),      # 2  big, middle
    (11.77, -2.39, 10.71, 9.20, -13),   # 3  big, bottom-right, bleeds right
    (0.50, 3.84, 8.20, 10.52, +18),     # 4  tall, left, buries under the band
    (4.30, 6.48, 10.05, 7.97, -20),     # 5  wide, upper middle, buries
    (15.31, 3.88, 6.49, 5.75, +24),    # 6  right
    (-2.27, 6.23, 6.24, 8.44, -22),    # 7  left edge, bleeds, buries deep
    (9.50, 0.66, 7.59, 5.88, +10),    # 8  middle, over 2 and 3
    (5.60, -2.45, 7.72, 6.00, +14),    # 9  bottom middle, bleeds
    (14.35, 8.85, 6.61, 6.60, -27),    # 10 top right, bleeds
    (11.34, 7.48, 7.10, 7.00, +26),    # 11 upper middle, over 5 and 6
    (-0.20, 9.85, 5.10, 4.70, -9),     # 12 small, on the band foot at left
    (8.55, 3.55, 4.65, 5.15, +17),     # 13 small, middle of the pile
    (19.05, 5.70, 5.60, 6.40, -12),    # 14 right edge, bleeds, closes the gap
]

# Per book, one (source, crop) per geometry row, back to front.  Crops are
# fractions of the source (l, t, r, b).  Each source is used at most three
# times, always at clearly different crops, and no crop repeats the framing
# of the hero photograph above the band.
CARDS = {
    "mech": [
        ("mech-gearbox.jpg", (0.02, 0.04, 0.98, 0.98)),
        ("mech-hero.jpg", (0.02, 0.06, 0.60, 0.92)),
        ("mech-lathe.jpg", (0.02, 0.02, 0.98, 0.98)),
        ("mech-detail.jpg", (0.02, 0.02, 0.98, 0.98)),
        ("mech-truss.jpg", (0.02, 0.04, 0.98, 0.96)),
        ("mech-gearbox.jpg", (0.30, 0.16, 0.92, 0.86)),
        ("mech-lathe.jpg", (0.30, 0.24, 0.80, 0.92)),
        ("mech-gearbox.jpg", (0.56, 0.40, 0.98, 0.94)),
        ("mech-detail.jpg", (0.22, 0.06, 0.72, 0.66)),
        ("mech-truss.jpg", (0.24, 0.30, 0.78, 0.92)),
        ("mech-hero.jpg", (0.34, 0.20, 0.94, 0.96)),
        ("mech-lathe.jpg", (0.05, 0.28, 0.62, 0.94)),
        ("mech-detail.jpg", (0.45, 0.15, 0.95, 0.80)),
        ("mech-truss.jpg", (0.10, 0.18, 0.72, 0.86)),
    ],
    "auto": [
        ("auto-hero.jpg", (0.02, 0.22, 0.66, 1.00)),
        ("auto-susp.jpg", (0.02, 0.02, 0.98, 0.98)),
        ("auto-engine.jpg", (0.02, 0.04, 0.98, 0.98)),
        ("auto-interior.jpg", (0.00, 0.00, 1.00, 1.00)),
        ("auto-detail.jpg", (0.00, 0.00, 1.00, 1.00)),
        ("auto-susp.jpg", (0.30, 0.16, 0.90, 0.86)),
        ("auto-detail.jpg", (0.14, 0.06, 0.80, 0.88)),
        ("auto-engine.jpg", (0.24, 0.12, 0.94, 0.94)),
        ("auto-interior.jpg", (0.18, 0.10, 0.84, 0.92)),
        ("auto-hero.jpg", (0.36, 0.10, 0.86, 0.94)),
        ("auto-susp.jpg", (0.52, 0.34, 0.98, 0.92)),
        ("auto-engine.jpg", (0.50, 0.35, 0.98, 0.92)),
        ("auto-interior.jpg", (0.38, 0.30, 0.90, 0.96)),
        ("auto-detail.jpg", (0.30, 0.22, 0.88, 0.94)),
    ],
    "controls": [
        ("ctl-hero.jpg", (0.02, 0.02, 0.90, 0.98)),
        ("ctl-panel.jpg", (0.02, 0.04, 0.98, 0.98)),
        ("ctl-room.jpg", (0.02, 0.02, 0.98, 0.98)),
        ("ctl-detail.jpg", (0.00, 0.00, 1.00, 1.00)),
        ("ctl-hero2.jpg", (0.34, 0.18, 0.98, 0.98)),
        ("ctl-panel.jpg", (0.10, 0.22, 0.72, 0.94)),
        ("ctl-room.jpg", (0.26, 0.12, 0.90, 0.92)),
        ("ctl-hero.jpg", (0.28, 0.16, 0.84, 0.94)),
        ("ctl-detail.jpg", (0.18, 0.08, 0.80, 0.80)),
        ("ctl-panel.jpg", (0.52, 0.06, 0.98, 0.72)),
        ("ctl-hero2.jpg", (0.04, 0.30, 0.56, 0.92)),
        ("ctl-room.jpg", (0.35, 0.30, 0.95, 0.98)),
        ("ctl-detail.jpg", (0.40, 0.30, 0.92, 0.90)),
        ("ctl-hero.jpg", (0.12, 0.10, 0.80, 0.84)),
    ],
}

# The photograph across the top of each cover: full page width, 9.04 cm tall.
HERO = {
    "mech": ("mech-hero.jpg", (0.00, 0.06, 1.00, 0.94)),
    "auto": ("auto-hero.jpg", (0.00, 0.03, 1.00, 0.97)),
    "controls": ("ctl-hero2.jpg", (0.10, 0.00, 0.98, 0.86)),
}

# Must agree with cover.tex: the hero is \paperwidth wide and runs from
# \notes@herobottom (18.89 cm) to the top of US Letter (27.94 cm).
HERO_W_CM, HERO_H_CM = 21.59, 9.04
BORDER_CM = 0.30          # white print border; must equal \coverbordercm
MAX_PX = 1200             # longest side of a print; heroes keep native

SCENE_NAMES = {"mech": "Mech", "auto": "Auto", "controls": "Controls"}


def build_lut():
    def curve(v):
        t = v / 255.0
        t = min(1.0, max(0.0, 0.5 + (t - 0.5) * 1.12))
        return t ** 0.82

    table = []
    for v in range(256):
        t = curve(v)
        for i in range(len(STOPS) - 1):
            a, ca = STOPS[i]
            b, cb = STOPS[i + 1]
            if a <= t <= b:
                f = (t - a) / (b - a)
                f = f * f * (3 - 2 * f)
                table.append(tuple(int(round(ca[k] + (cb[k] - ca[k]) * f))
                                   for k in range(3)))
                break
    return table


LUT = build_lut()
RLUT = [c[0] for c in LUT]
GLUT = [c[1] for c in LUT]
BLUT = [c[2] for c in LUT]


def crop_to_aspect(im, aspect):
    w, h = im.size
    if w / h > aspect:                      # too wide: trim left/right
        new_w = int(round(h * aspect))
        left = (w - new_w) // 2
        return im.crop((left, 0, left + new_w, h))
    new_h = int(round(w / aspect))          # too tall: trim top/bottom
    top = (h - new_h) // 2
    return im.crop((0, top, w, top + new_h))


def duotone(im):
    g = ImageOps.autocontrast(im.convert("L"), cutoff=1.5)
    return Image.merge("RGB", (g.point(RLUT), g.point(GLUT), g.point(BLUT)))


def render(source, box, aspect, out_name, cap=MAX_PX):
    im = Image.open(os.path.join(SRC, source)).convert("RGB")
    w, h = im.size
    l, t, r, b = box
    im = im.crop((int(l * w), int(t * h), int(r * w), int(b * h)))
    im = crop_to_aspect(im, aspect)
    if cap and max(im.size) > cap:
        im.thumbnail((cap, cap), Image.LANCZOS)
    duotone(im).save(os.path.join(HERE, out_name), "JPEG", quality=92,
                     optimize=True, subsampling=0)


def build(book):
    source, box = HERO[book]
    render(source, box, HERO_W_CM / HERO_H_CM, f"{book}-hero.jpg", cap=None)

    lines = [f"\\newcommand{{\\CoverArt{SCENE_NAMES[book]}}}{{%"]
    for i, ((x, y, w, h, ang), (src, crop)) in enumerate(
            zip(GEOMETRY, CARDS[book]), start=1):
        aspect = (w - 2 * BORDER_CM) / (h - 2 * BORDER_CM)
        render(src, crop, aspect, f"{book}-{i}.jpg")
        lines.append(f"    \\coverprint{{{x:.2f}}}{{{y:.2f}}}{{{w:.2f}}}"
                     f"{{{h:.2f}}}{{{ang:d}}}{{{book}-{i}}}%")
    lines.append("}")
    return "\n".join(lines)


def drop_stale(books):
    """A card count change would otherwise leave old JPEGs behind."""
    keep = {f"{b}-hero.jpg" for b in books}
    keep |= {f"{b}-{i}.jpg" for b in books for i in range(1, len(GEOMETRY) + 1)}
    for name in os.listdir(HERE):
        if name.endswith(".jpg") and name.split("-")[0] in books and name not in keep:
            os.remove(os.path.join(HERE, name))


def main(books):
    drop_stale(books)
    chunks = [
        "% scenes.tex -- generated by make-covers.py, do not edit by hand.",
        "% One \\coverprint line per photograph on each cover, back to front.",
        "% The print border the JPEGs were cut to, read by \\coverprint.",
        "\\def\\coverbordercm{%.2f}" % BORDER_CM,
        "",
    ]
    for book in books:
        chunks.append(build(book))
        chunks.append("")
    with open(os.path.join(HERE, "scenes.tex"), "w", encoding="utf-8",
              newline="\n") as fh:
        fh.write("\n".join(chunks))
    print("wrote scenes.tex for:", ", ".join(books))


if __name__ == "__main__":
    # always rebuild every scene: scenes.tex is one file for all three books,
    # so writing it from a single book would drop the other two
    main(list(CARDS))
