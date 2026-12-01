#!/usr/bin/env python3
"""Download one image via curl with browser UA + site Referer; validate and resize.
Usage: download.py <url> <slug-name>
Writes public/assets/images/<slug>-<md5(url)[:8]>.<ext from Content-Type>
Prints the local path and source URL on success.
"""
import hashlib, mimetypes, os, subprocess, sys
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"
OUTDIR = "/home/hatch/workspace/thebestalbuquerque/public/assets/images"

def main(url, slug):
    h = hashlib.md5(url.encode()).hexdigest()[:8]
    tmp = f"/tmp/dl-{slug}-{h}"
    # fetch headers first to get content type
    r = subprocess.run(["curl", "-sSL", "-A", UA, "-H", f"Referer: {REFERER}",
                        "-D", "-", "-o", tmp, "--max-time", "60", url],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("FAIL curl rc", r.returncode, url); return 1
    ctype = ""
    for line in r.stdout.splitlines():
        if line.lower().startswith("content-type:"):
            ctype = line.split(":", 1)[1].strip().split(";")[0].strip()
    if not ctype.startswith("image/"):
        print("FAIL not image, content-type:", ctype, url); return 1
    ext = {"image/jpeg": "jpg", "image/png": "png", "image/webp": "webp", "image/gif": "gif"}.get(ctype)
    if not ext:
        ext = mimetypes.guess_extension(ctype, strict=False).lstrip(".") or "jpg"
    size = os.path.getsize(tmp)
    if size <= 1000:
        print("FAIL too small:", size, url); return 1
    dest = os.path.join(OUTDIR, f"{slug}-{h}.{ext}")
    import shutil
    shutil.move(tmp, dest)
    im = Image.open(dest)
    im.verify()
    im = Image.open(dest)
    w, ht = im.size
    if size > 500 * 1024 or w > 1000:
        im.thumbnail((800, 800), Image.LANCZOS)
        im.save(dest, quality=82, optimize=True)
        print(f"RESIZED {w}x{ht} -> {im.size} size {os.path.getsize(dest)}")
    print(f"OK {dest} {im.size} {os.path.getsize(dest)} bytes <- {url}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
