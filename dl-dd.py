#!/usr/bin/env python3
"""Download one image via curl with browser UA + Referer, verify with PIL, resize if >500KB.
Fixed vs dl-cx.py: PNG->JPEG conversion writes directly to a .jpg filename."""
import hashlib, os, shutil, subprocess, sys
try:
    import pillow_avif  # noqa: F401  (registers AVIF support in Pillow)
except ImportError:
    pass
from PIL import Image

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"
SCRATCH = os.path.expanduser("~/.tmp-dd-img")
DEST = "/home/hatch/workspace/thebestalbuquerque/public/assets/images"

def ext_from_ctype(ct):
    ct = (ct or "").lower().split(";")[0].strip()
    return {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp",
            "image/gif": ".gif", "image/avif": ".avif"}.get(ct)

def download(url, slug, referer=True):
    os.makedirs(SCRATCH, exist_ok=True)
    tmp = os.path.join(SCRATCH, hashlib.md5(url.encode()).hexdigest()[:12] + ".bin")
    cmd = ["curl", "-sSL", "--max-time", "60", "-A", UA, "-H", "Accept: */*"]
    if referer:
        cmd += ["-H", "Referer: " + REFERER]
    cmd += ["-o", tmp, "-w", "%{http_code}|%{content_type}|%{size_download}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        code, ctype, size = r.stdout.strip().rsplit("|", 2)
        size = int(size)
    except Exception:
        print(f"FAIL curl out={r.stdout!r} err={r.stderr[:200]} url={url}"); return None
    if int(code) != 200:
        print(f"FAIL http={code} url={url}"); return None
    ext = ext_from_ctype(ctype)
    if not ext or size <= 1000:
        print(f"FAIL ctype={ctype} size={size} url={url}"); return None
    fn = f"{slug}-{hashlib.md5(url.encode()).hexdigest()[:8]}{ext}"
    dest = os.path.join(DEST, fn)
    shutil.move(tmp, dest)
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
        if fmt == "PNG":
            jpg_dest = dest[:-4] + ".jpg"
            im2.convert("RGB").save(jpg_dest, format="JPEG", quality=82)
            os.remove(dest)
            dest, fn = jpg_dest, fn[:-4] + ".jpg"
        else:
            im2.save(dest, format=fmt, quality=82)
        im = Image.open(dest); w, h = im.size
    print(f"OK {fn} {w}x{h} {os.path.getsize(dest)}B url={url}")
    return fn, w, h, os.path.getsize(dest)

if __name__ == "__main__":
    url, slug = sys.argv[1], sys.argv[2]
    referer = len(sys.argv) < 4 or sys.argv[3] != "noref"
    res = download(url, slug, referer)
    sys.exit(0 if res else 1)
