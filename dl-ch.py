#!/usr/bin/env python3
"""Download one image for batch CH. Usage: dl-ch.py <slug> <source-url> [no-referer]
Filename = slug + md5(source-url)[:8] + ext from HTTP Content-Type.
Saves into ~/.tmp-ch/ first, validates with PIL, then moves to public/assets/images/.
"""
import hashlib, os, shutil, subprocess, sys
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"
SCRATCH = os.path.expanduser("~/.tmp-ch")
DEST = os.path.expanduser("~/workspace/thebestalbuquerque/public/assets/images")
EXT_BY_CT = {
    "image/jpeg": ".jpg", "image/jpg": ".jpg", "image/png": ".png",
    "image/gif": ".gif", "image/webp": ".webp", "image/avif": ".avif",
    "image/bmp": ".bmp",
}

def main():
    slug, url = sys.argv[1], sys.argv[2]
    use_referer = len(sys.argv) < 4 or sys.argv[3] != "no-referer"
    os.makedirs(SCRATCH, exist_ok=True)
    tmp = os.path.join(SCRATCH, slug + ".bin")
    cmd = ["curl", "-sSL", "--connect-timeout", "15", "--max-time", "60",
           "-A", UA, "-H", "Accept: */*"]
    if use_referer:
        cmd += ["-H", "Referer: " + REFERER]
    cmd += ["-o", tmp, "-w", "%{http_code} %{content_type} %{size_download}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    parts = r.stdout.strip().rsplit(" ", 2)
    if len(parts) != 3:
        print("FAIL", slug, "curl output:", r.stdout, r.stderr); return 1
    code, ctype, size = parts
    size = int(size)
    if code != "200":
        print("FAIL", slug, "HTTP", code); return 1
    ctype = ctype.split(";")[0].strip().lower()
    if not ctype.startswith("image/"):
        print("FAIL", slug, "not an image:", ctype); return 1
    if size <= 1000:
        print("FAIL", slug, "too small:", size, "bytes (possible hotlink block)"); return 1
    ext = EXT_BY_CT.get(ctype)
    if not ext:
        print("FAIL", slug, "unknown content type:", ctype); return 1
    try:
        im = Image.open(tmp); im.verify()
        im = Image.open(tmp)
        w, h = im.size
    except Exception as e:
        print("FAIL", slug, "not PIL-valid:", e); return 1
    fname = slug + "-" + hashlib.md5(url.encode()).hexdigest()[:8] + ext
    dest = os.path.join(DEST, fname)
    shutil.move(tmp, dest)
    print("OK", slug, "->", fname, f"{w}x{h}", size, "bytes", ctype)
    return 0

if __name__ == "__main__":
    sys.exit(main())
