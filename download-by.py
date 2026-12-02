#!/usr/bin/env python3
"""Download one image via curl, validate, resize, move into public/assets/images/."""
import hashlib, json, os, re, shutil, subprocess, sys, tempfile
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"
IMGDIR = os.path.expanduser("~/workspace/thebestalbuquerque/public/assets/images")

EXT = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp",
       "image/gif": ".gif", "image/avif": ".avif"}

def slugify(name):
    s = name.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s

def download(url, name):
    h = hashlib.md5(url.encode()).hexdigest()[:8]
    slug = slugify(name)
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".bin")
    tmp.close()
    try:
        r = subprocess.run(["curl", "-fsSL", "--connect-timeout", "15", "--max-time", "90",
                            "-A", UA, "-H", "Accept: */*", "-H", f"Referer: {REFERER}",
                            "-o", tmp.name, url], capture_output=True, text=True)
        if r.returncode != 0:
            print(f"FAIL curl rc={r.returncode}: {url}\n{r.stderr[:300]}")
            return None
        size = os.path.getsize(tmp.name)
        if size <= 1000:
            print(f"FAIL too small ({size}B): {url}")
            return None
        # content type via file magic / PIL
        try:
            im = Image.open(tmp.name)
            im.verify()
        except Exception as e:
            print(f"FAIL not a valid image: {url} ({e})")
            return None
        im = Image.open(tmp.name)
        fmt = (im.format or "").lower()
        ext = {"jpeg": ".jpg", "jpg": ".jpg", "png": ".png", "webp": ".webp",
               "gif": ".gif", "avif": ".avif"}.get(fmt)
        if not ext:
            print(f"FAIL unknown format {im.format}: {url}")
            return None
        fname = f"{slug}-{h}{ext}"
        dest = os.path.join(IMGDIR, fname)
        if os.path.exists(dest):
            # md5 check against existing
            import hashlib as hl
            if hl.md5(open(dest, "rb").read()).hexdigest() == hl.md5(open(tmp.name, "rb").read()).hexdigest():
                print(f"EXISTS byte-identical: {fname}")
                return fname
            print(f"EXISTS but different bytes (same url hash?): {fname}")
        shutil.move(tmp.name, dest)
        # resize if >500KB and wider than 1000px
        if os.path.getsize(dest) > 500 * 1024:
            im = Image.open(dest)
            w, hh = im.size
            if w > 1000:
                im.thumbnail((800, 800))
                im.save(dest, quality=82, optimize=True)
                print(f"resized to {im.size}, {os.path.getsize(dest)}B")
            if os.path.getsize(dest) > 500 * 1024 and ext == ".png":
                jpg = dest[:-4] + ".jpg"
                im.convert("RGB").save(jpg, quality=82, optimize=True)
                os.remove(dest)
                dest = jpg
                fname = os.path.basename(jpg)
                print(f"converted PNG->JPEG: {fname}")
        print(f"OK {fname} {os.path.getsize(dest)}B {Image.open(dest).size}")
        return fname
    finally:
        if os.path.exists(tmp.name):
            os.remove(tmp.name)

if __name__ == "__main__":
    url, name = sys.argv[1], sys.argv[2]
    f = download(url, name)
    sys.exit(0 if f else 1)
