#!/usr/bin/env python3
"""Adds the founder portrait once Angela has approved the photograph. Needs Pillow (pip install pillow).

    python tools/portrait.py PHOTO.jpg [--focus 0.35]

Crops to 4:5 around the upper part of the image (--focus is the vertical centre, 0 top to 1 bottom), writes
assets/img/founder-800.webp and founder-400.webp with no camera or location metadata, and points
tools/projects.json at them. Then run python tools/build.py and python tools/check.py.
"""
import json, os, sys
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
if not args:
    sys.exit(__doc__)
focus = float(args[args.index("--focus") + 1]) if "--focus" in args else 0.35
im = ImageOps.exif_transpose(Image.open(args[0])).convert("RGB")  # applies rotation, then drops all metadata
w, h = im.size
cw, ch = (w, int(w * 5 / 4)) if h >= w * 5 / 4 else (int(h * 4 / 5), h)
top = min(max(int(h * focus - ch / 2), 0), h - ch)
im = im.crop(((w - cw) // 2, top, (w - cw) // 2 + cw, top + ch))
for size in (800, 400):
    im.resize((size, size * 5 // 4), Image.LANCZOS).save(os.path.join(ROOT, "assets", "img", f"founder-{size}.webp"), quality=86, method=6)
p = os.path.join(ROOT, "tools", "projects.json")
d = json.load(open(p, encoding="utf-8"))
d["founder"]["portrait"] = "/assets/img/founder-800.webp"
open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
print("portrait written; now run python tools/build.py and python tools/check.py")
