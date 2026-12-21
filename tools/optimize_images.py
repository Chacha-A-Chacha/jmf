#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Turn source photos into small, responsive WebP files for the site.

    python tools/optimize_images.py                 # app/static/img/images
    python tools/optimize_images.py D:/jmf-drive    # add more photos (e.g. from Google Drive)

Each photo becomes app/static/img/web/<key>-<width>.webp at every standard
width below its own (480, 960, 1600, 2560) plus its full size, up to 3840 px
(4K). Photos are never upscaled, so use full-resolution originals for 4K.
app/static/img/web/manifest.json records each key's size and widths so
templates can pick the right file and avoid layout shift.

Keys: photo_36_2025-02-01_20-27-23.jpg -> p36, photo_8_..._20-27-45.jpg -> q8,
ceo_landscape_01.jpeg -> ceo1, ceo_portrait_01.jpeg -> ceop1; any other file
keeps its slugified name (e.g. "Garden Brook Prize Day 03.JPG" -> garden-brook-prize-day-03).
Re-running skips files that are already up to date.
"""

import json
import os
import re
import sys

from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SRC = os.path.join(ROOT, "app", "static", "img", "images")
OUT = os.path.join(ROOT, "app", "static", "img", "web")
WIDTHS = (480, 960, 1600, 2560, 3840)
QUALITY = 78        # phone-sized files
QUALITY_LARGE = 86  # 1600px and up: big screens and the full-screen viewer
EXTS = (".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff")


def key_for(filename):
    stem = os.path.splitext(filename)[0]
    m = re.match(r"photo_(\d+)_2025-02-01_20-27-(23|45)$", stem)
    if m:
        return ("p" if m.group(2) == "23" else "q") + m.group(1)
    m = re.match(r"ceo_(landscape|portrait)_0?(\d+)$", stem)
    if m:
        return ("ceo" if m.group(1) == "landscape" else "ceop") + m.group(2)
    return re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-")


def process(path, manifest):
    key = key_for(os.path.basename(path))
    src_mtime = os.path.getmtime(path)
    if key in manifest and manifest[key].get("q") == QUALITY_LARGE and all(
        os.path.exists(t) and os.path.getmtime(t) >= src_mtime
        for t in (os.path.join(OUT, f"{key}-{w}.webp") for w in manifest[key]["widths"])
    ):
        return key, False

    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    w, h = im.size
    # Every standard width below the original, plus the original itself
    # (capped at 4K). Never upscale: a 1280px photo stays 1280px.
    top = min(w, WIDTHS[-1])
    widths = [s for s in WIDTHS if s < top] + [top]
    for tw in widths:
        out = im if tw == w else im.resize((tw, round(h * tw / w)), Image.LANCZOS)
        quality = QUALITY_LARGE if tw >= 1600 else QUALITY
        out.save(os.path.join(OUT, f"{key}-{tw}.webp"), "WEBP", quality=quality, method=6)
    # Remove this photo's outputs from earlier runs at other widths.
    for name in os.listdir(OUT):
        m = re.fullmatch(re.escape(key) + r"-(\d+)\.webp", name)
        if m and int(m.group(1)) not in widths:
            os.remove(os.path.join(OUT, name))
    manifest[key] = {"w": w, "h": h, "widths": widths, "q": QUALITY_LARGE, "source": os.path.basename(path)}
    return key, True


def main():
    sources = sys.argv[1:] or [DEFAULT_SRC]
    os.makedirs(OUT, exist_ok=True)
    manifest_path = os.path.join(OUT, "manifest.json")
    manifest = {}
    if os.path.exists(manifest_path):
        with open(manifest_path, encoding="utf-8") as fh:
            manifest = json.load(fh)

    done = 0
    for src in sources:
        for dirpath, _, files in os.walk(src):
            for name in sorted(files):
                if name.lower().endswith(EXTS):
                    key, changed = process(os.path.join(dirpath, name), manifest)
                    done += changed
                    if changed:
                        print("ok", key)

    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(dict(sorted(manifest.items())), fh, indent=1)
    print(f"{done} image(s) written, {len(manifest)} in manifest")


if __name__ == "__main__":
    main()
