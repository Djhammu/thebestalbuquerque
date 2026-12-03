#!/usr/bin/env python3
"""Download one image via curl with browser UA + Referer, verify with PIL, resize if >500KB."""
import hashlib, os, shutil, subprocess, sys
from PIL import Image

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"
SCRATCH = os.path.expanduser("~/.tmp-cx-dl")
DEST = "/home/hatch/workspace/thebestalbuquerque/public/assets/images"

def ext_from_ctype(ct):
    ct = (ct or "").lower().split(";")[0].strip()
    return {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp",
            "image/gif": ".gif", "image/avif": ".avif"}.get(ct)

def download(url, slug, referer=True):
    tmp = os.path.join(SCRATCH, hashlib.md5(url.encode()).hexdigest()[:12] + ".bin")
    cmd = ["curl", "-sSL", "--max-time", "60", "-A", UA, "-H", "Accept: */*"]
    if referer:
        cmd += ["-H", "Referer: " + REFERER]
    cmd += ["-o", tmp, "-w", "%{http_code}|%{content_type}|%{size_download}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    code, ctype, size = r.stdout.strip().rsplit("|", 2)
    size = int(size)
    if int(code) != 200:
        print(f"FAIL http={code} url={url}"); return None
    ext = ext_from_ctype(ctype)
    if not ext or size <= 1000:
        print(f"FAIL ctype={ctype} size={size} url={url}"); return None
    fn = f"{slug}-{hashlib.md5(url.encode()).hexdigest()[:8]}{ext}"
    dest = os.path.join(DEST, fn)
    shutil.move(tmp, dest)
    # verify + resize
    try:
        im = Image.open(dest); im.verify()
        im = Image.open(dest)
        w, h = im.size
    except Exception as e:
        os.remove(dest); print(f"FAIL PIL {e} url={url}"); return None
    if os.path.getsize(dest) > 500_000:
        fmt = im.format
        im2 = im.copy()
        im2.thumbnail((800, 800))
        im2.save(dest, format=fmt, quality=82)
        if os.path.getsize(dest) > 500_000 and fmt == "PNG":
            im2.convert("RGB").save(dest, format="JPEG", quality=82)
            dest = dest[:-4] + ".jpg"; fn = fn[:-4] + ".jpg"
        im = Image.open(dest); w, h = im.size
    print(f"OK {fn} {w}x{h} {os.path.getsize(dest)}B url={url}")
    return fn, w, h, os.path.getsize(dest)

if __name__ == "__main__":
    url, slug = sys.argv[1], sys.argv[2]
    referer = len(sys.argv) < 4 or sys.argv[3] != "noref"
    res = download(url, slug, referer)
    sys.exit(0 if res else 1)
