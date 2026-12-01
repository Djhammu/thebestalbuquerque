#!/usr/bin/env python3
"""Download one image via curl with browser UA + Referer, validate, resize, save.
Usage: python3 av-download.py <slug> <url>
Prints the saved filename or exits non-zero on failure."""
import hashlib, os, shutil, subprocess, sys
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
OUTDIR = "/home/hatch/workspace/thebestalbuquerque/public/assets/images"
CT2EXT = {"image/jpeg": "jpg", "image/png": "png", "image/webp": "webp", "image/gif": "gif", "image/avif": "avif"}

def main():
    slug, url = sys.argv[1], sys.argv[2]
    tmp = f"/tmp/av-dl-{slug}.bin"
    r = subprocess.run(["curl", "-s", "-L", "--max-time", "60", "-A", UA,
                        "-H", "Referer: https://the-best-albuquerque.pages.dev/",
                        "-o", tmp, "-w", "%{http_code}|%{content_type}|%{size_download}",
                        url], capture_output=True, text=True)
    code, ctype, size = r.stdout.strip().rsplit("|", 2)
    if r.returncode != 0 or code != "200":
        print(f"FAIL {slug}: http {code} rc={r.returncode} {url}", file=sys.stderr); return 1
    ctype = ctype.split(";")[0].strip().lower()
    if not ctype.startswith("image/"):
        print(f"FAIL {slug}: content-type {ctype} {url}", file=sys.stderr); return 1
    if int(size) < 1000:
        print(f"FAIL {slug}: too small {size} bytes {url}", file=sys.stderr); return 1
    ext = CT2EXT.get(ctype)
    if not ext:
        print(f"FAIL {slug}: unknown image type {ctype} {url}", file=sys.stderr); return 1
    h = hashlib.md5(url.encode()).hexdigest()[:8]
    fname = f"{slug}-{h}.{ext}"
    dest = os.path.join(OUTDIR, fname)
    shutil.move(tmp, dest)
    try:
        im = Image.open(dest)
        im.verify()
        im = Image.open(dest)
        w, hgt = im.size
        if os.path.getsize(dest) > 500 * 1024 or w > 1000:
            im.thumbnail((800, 800))
            im.save(dest, quality=82)
            print(f"OK {slug}: {fname} resized {w}x{hgt} -> {im.size} ({ctype})")
        else:
            print(f"OK {slug}: {fname} {w}x{hgt} ({ctype})")
    except Exception as e:
        os.remove(dest)
        print(f"FAIL {slug}: PIL invalid: {e} {url}", file=sys.stderr); return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
