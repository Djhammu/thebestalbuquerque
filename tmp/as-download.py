#!/usr/bin/env python3
"""Download one image with curl (browser UA + site Referer), validate, resize, save."""
import hashlib, os, subprocess, sys
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"
IMGDIR = "/home/hatch/workspace/thebestalbuquerque/public/assets/images"

CT_EXT = {
    "image/jpeg": "jpg",
    "image/png": "png",
    "image/webp": "webp",
    "image/gif": "gif",
    "image/avif": "avif",
}

def main():
    url, slug = sys.argv[1], sys.argv[2]
    h = hashlib.md5(url.encode()).hexdigest()[:8]
    # HEAD first to get content type
    head = subprocess.run(
        ["curl", "-fsSLI", "--connect-timeout", "15", "--max-time", "60",
         "-A", UA, "-H", "Accept: image/*", "-H", f"Referer: {REFERER}", url],
        capture_output=True, text=True)
    if head.returncode != 0:
        print("FAIL head", head.returncode, head.stderr[:200]); return 1
    ctype = ""
    for line in head.stdout.splitlines():
        if line.lower().startswith("content-type:"):
            ctype = line.split(":", 1)[1].strip().split(";")[0].lower()
    if ctype not in CT_EXT:
        print("FAIL content-type:", ctype); return 1
    ext = CT_EXT[ctype]
    dest = os.path.join(IMGDIR, f"{slug}-{h}.{ext}")
    if os.path.exists(dest):
        print("EXISTS", dest); return 0
    dl = subprocess.run(
        ["curl", "-fsSL", "--connect-timeout", "15", "--max-time", "90",
         "-A", UA, "-H", "Accept: image/*", "-H", f"Referer: {REFERER}",
         "-o", dest, url],
        capture_output=True, text=True)
    if dl.returncode != 0:
        print("FAIL download", dl.returncode, dl.stderr[:200]); return 1
    size = os.path.getsize(dest)
    if size <= 1000:
        os.remove(dest); print("FAIL too small", size); return 1
    try:
        im = Image.open(dest); im.verify()
        im = Image.open(dest)
        w, hh = im.size
    except Exception as e:
        os.remove(dest); print("FAIL PIL", e); return 1
    # resize if >500KB or wider than 1000px
    if size > 500_000 or w > 1000:
        im.thumbnail((800, 800))
        fmt = {"jpg": "JPEG", "png": "PNG", "webp": "WEBP", "gif": "GIF"}.get(ext)
        if fmt:
            im.save(dest, fmt, quality=82)
        print("RESIZED", dest, f"{w}x{hh}", "->", im.size, os.path.getsize(dest))
    else:
        print("OK", dest, f"{w}x{hh}", size)
    return 0

if __name__ == "__main__":
    sys.exit(main())
