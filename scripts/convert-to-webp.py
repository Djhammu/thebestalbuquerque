#!/usr/bin/env python3
"""Convert thebestalbuquerque.com photo library to WebP (no resize, no crop).

Why: the image pipeline keeps each photo's original format (the downloader
derives the extension from the HTTP Content-Type), so 296 photos are JPG and
23 are PNG even though WebP is ~25-40% smaller than JPG and far smaller than
PNG for photos. Measured 2026-11-29 on the real library (PIL, quality 82,
method 6, dimensions unchanged):

  JPG: 296 files, 17.37 MB -> 10.62 MB  (-38.8%)
  PNG:  23 files,  5.85 MB ->  0.58 MB  (-90.0%)
  TOTAL: 319 files, 23.22 MB -> 11.21 MB (-51.7%, 12.01 MB saved)
  Biggest single win: parkway-dental-ccf9eeb4.png 850 KB -> 46 KB.

  The 51 photos that arrived as WebP and the 1 GIF are left untouched.

Safety / ordering (important):
  1. Run this script (it converts local files and rewrites
     data/image-manifest.json so R2 URLs end in .webp; it backs the
     manifest up to data/image-manifest.json.pre-webp first).
  2. Upload the NEW .webp files to R2 with scripts/r2-upload.py
     (needs R2_ACCESS_KEY_ID / R2_SECRET_ACCESS_KEY env vars).
  3. Only then rebuild (scripts/build.py) and push, so no page ever
     points at an R2 key that does not exist yet.
  4. After verifying live, the old .jpg/.png R2 objects can be deleted.

This respects the site's no-crop rule: conversion re-encodes only, every
photo keeps its exact pixel dimensions. WebP is supported by all modern
browsers; the R2 uploader already maps .webp to image/webp.

Usage:
  python3 scripts/convert-to-webp.py --dry-run   # report only, change nothing
  python3 scripts/convert-to-webp.py             # convert + update manifest
"""
import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT / "public" / "assets" / "images"
MANIFEST = ROOT / "data" / "image-manifest.json"
QUALITY = 82


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    from PIL import Image

    files = sorted(IMG_DIR.glob("*"))
    convertible = [f for f in files if f.suffix.lower() in (".jpg", ".jpeg", ".png")]
    orig_total = webp_total = 0
    plan = []
    for f in convertible:
        try:
            im = Image.open(f)
            im.load()
        except Exception as exc:  # noqa: BLE001 - report and continue
            print(f"SKIP {f.name}: {exc}", file=sys.stderr)
            continue
        if im.mode in ("RGBA", "LA", "PA"):
            im = im.convert("RGBA")
        elif im.mode != "RGB":
            im = im.convert("RGB")
        out = f.with_suffix(".webp")
        if args.dry_run:
            # Encode to memory only, to measure without writing anything.
            import io

            buf = io.BytesIO()
            im.save(buf, "WEBP", quality=QUALITY, method=6)
            w = len(buf.getvalue())
        else:
            im.save(out, "WEBP", quality=QUALITY, method=6)
            w = out.stat().st_size
        o = f.stat().st_size
        orig_total += o
        webp_total += w
        plan.append((f.name, out.name, o, w))

    print(f"convertible: {len(plan)} files")
    print(f"total: {orig_total / 1048576:.2f} MB -> {webp_total / 1048576:.2f} MB "
          f"(-{(1 - webp_total / orig_total) * 100:.1f}%, "
          f"{(orig_total - webp_total) / 1048576:.2f} MB saved)")
    for name, new, o, w in sorted(plan, key=lambda r: r[2] - r[3], reverse=True)[:10]:
        print(f"  {name}: {o // 1024} KB -> {w // 1024} KB")

    if args.dry_run:
        print("dry run: nothing written.")
        return 0

    # Rewriting the manifest: map each old R2 filename to its .webp name.
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    downloaded = manifest.get("downloaded") or {}
    renamed = {}
    for old_name, new_name, _o, _w in plan:
        renamed[old_name] = new_name
    changed = 0
    for remote, r2url in list(downloaded.items()):
        base = r2url.rsplit("/", 1)[-1]
        if base in renamed:
            downloaded[remote] = r2url[: -len(base)] + renamed[base]
            changed += 1
    # Write backup of the ORIGINAL manifest before overwriting.
    orig_text = MANIFEST.read_text(encoding="utf-8")
    backup = MANIFEST.with_suffix(".json.pre-webp")
    backup.write_text(orig_text, encoding="utf-8")
    MANIFEST.write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    print(f"manifest: {changed} R2 URLs rewritten to .webp; "
          f"original backed up to {backup}")
    # Remove the old JPG/PNG locals only after the .webp files exist.
    removed = 0
    for old_name, _new, _o, _w in plan:
        old_path = IMG_DIR / old_name
        if (IMG_DIR / renamed[old_name]).exists():
            old_path.unlink()
            removed += 1
    print(f"removed {removed} old local JPG/PNG files "
          f"(R2 copies stay until verified live, then delete there too).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
