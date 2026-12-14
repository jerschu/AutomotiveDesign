r"""Render a hand-drawn cover page (SVG) to the 300 dpi JPEG a book includes.

The Automotive cover is drawn in Inkscape at exactly 8.5 x 11 in and printed
full-page by \BookCover[image=...].  This renders that page at 300 dpi with
headless Chrome (which handles the SVG's filters and embedded photographs) and
writes the JPEG the book includes.

From the repository root:

    python notes-style/covers/drawings/render.py \
        AutomotiveDevelopement/drawing-1.svg \
        notes-style/covers/drawings/auto-cover.jpg

The SVG's page must be US Letter; anything else is refused, because the cover is
included at \paperwidth and would otherwise be letterboxed or cropped.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

# 8.5 x 11 in at CSS 96 dpi, rendered at 3.125x = 300 dpi
PAGE_PX = (816, 1056)
SCALE = 3.125
TARGET_PX = (int(PAGE_PX[0] * SCALE), int(PAGE_PX[1] * SCALE))  # 2550 x 3300

CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "chrome",
    "google-chrome",
    "chromium",
]


def find_chrome(explicit=None):
    if explicit:
        return explicit
    for name in CHROME_CANDIDATES:
        path = shutil.which(name)
        if path:
            return path
    sys.exit("no Chrome or Edge found; pass --chrome PATH")


def render(svg, png, chrome):
    profile = tempfile.mkdtemp(prefix="cover-chrome-")
    try:
        subprocess.run(
            [
                chrome,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--force-device-scale-factor=%g" % SCALE,
                "--window-size=%d,%d" % PAGE_PX,
                "--user-data-dir=" + profile,
                "--screenshot=" + png,
                "file:///" + os.path.abspath(svg).replace("\\", "/"),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("svg")
    ap.add_argument("out", nargs="?", default="auto-cover.jpg")
    ap.add_argument("--chrome", help="path to a Chrome or Edge binary")
    ap.add_argument("--quality", type=int, default=95)
    args = ap.parse_args()

    if not os.path.isfile(args.svg):
        sys.exit("no such file: " + args.svg)

    tmp = tempfile.mkdtemp(prefix="cover-render-")
    png = os.path.join(tmp, "page.png")
    try:
        render(args.svg, png, find_chrome(args.chrome))
        im = Image.open(png).convert("RGB")
        if im.size != TARGET_PX:
            sys.exit("rendered %dx%d, expected %dx%d -- the SVG page is not "
                     "8.5 x 11 in" % (im.size + TARGET_PX))
        im.save(args.out, "JPEG", quality=args.quality, optimize=True,
                subsampling=0)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print("wrote %s: %dx%d, 300 dpi, %.2f MB"
          % (args.out, TARGET_PX[0], TARGET_PX[1],
             os.path.getsize(args.out) / 1e6))


if __name__ == "__main__":
    main()
