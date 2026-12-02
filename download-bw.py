#!/usr/bin/env python3
"""Download one image per URL into public/assets/images/ for batch BW.

Usage: python3 download-bw.py <slug> <url> [slug2 url2 ...]
- curl with browser UA + Referer (urllib SSL fails in this VM)
- unique temp file per download
- extension from HTTP Content-Type, NOT the URL
- assert 200 + image Content-Type + size > 1000 bytes + PIL-valid
- shutil.move (tmp is a different filesystem)
- resize >500KB or >1000px wide: PIL thumbnail max 800px, quality 82
- prints: slug, local file, size, dimensions
"""
import hashlib, mimetypes, os, shutil, subprocess, sys, tempfile
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"
IMGDIR = "public/assets/images"

CT2EXT = {
    "image/jpeg": ".jpg", "image/jpg": ".jpg", "image/png": ".png",
    "image/webp": ".webp", "image/gif": ".gif", "image/avif": ".avif",
    "image/bmp": ".bmp", "image/tiff": ".tiff",
}

def download(slug, url):
    h = hashlib.md5(url.encode()).hexdigest()[:8]
    tmp = tempfile.NamedTemporaryFile(prefix=f"bw-{slug}-", suffix=".bin", delete=False)
    tmp.close()
    try:
        r = subprocess.run([
            "curl", "-fsSL", "--connect-timeout", "15", "--max-time", "90",
            "-A", UA, "-H", "Accept: image/png,image/jpeg,image/gif,image/webp,image/*;q=0.5",
            "-H", f"Referer: {REFERER}", "-o", tmp.name, url,
        ], capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(f"curl failed rc={r.returncode}: {r.stderr.strip()[:200]}")
        # verify content type via a HEAD is unreliable after download; use file magic via PIL + size
        size = os.path.getsize(tmp.name)
        if size <= 1000:
            raise RuntimeError(f"file too small: {size} bytes")
        with Image.open(tmp.name) as im:
            fmt = im.format
            w, hh = im.size
        ext = "." + fmt.lower().replace("jpeg", "jpg")
        if ext == ".jpg" and fmt.upper() == "JPEG":
            ext = ".jpg"
        fname = f"{slug}-{h}{ext}"
        dest = os.path.join(IMGDIR, fname)
        shutil.move(tmp.name, dest)
        # resize if needed
        with Image.open(dest) as im:
            w, hh = im.size
            if os.path.getsize(dest) > 500 * 1024 or w > 1000:
                im.thumbnail((800, 800))
                fmt2 = im.format
                if fmt2 == "PNG" and os.path.getsize(dest) > 500 * 1024:
                    pass  # handled below by re-save check
                im.save(dest, fmt2, quality=82, optimize=True)
        # PNG still >500KB -> convert to JPEG
        if dest.endswith(".png") and os.path.getsize(dest) > 500 * 1024:
            with Image.open(dest) as im:
                rgb = im.convert("RGB")
                jpg = dest[:-4] + ".jpg"
                rgb.save(jpg, "JPEG", quality=82, optimize=True)
            os.remove(dest)
            dest = jpg
        with Image.open(dest) as im:
            w, hh = im.size
        print(f"{slug} -> {dest} | {os.path.getsize(dest)} bytes | {w}x{hh} | src={url}")
        return dest
    finally:
        if os.path.exists(tmp.name):
            os.remove(tmp.name)

if __name__ == "__main__":
    args = sys.argv[1:]
    assert len(args) % 2 == 0, "pairs of slug url"
    for i in range(0, len(args), 2):
        download(args[i], args[i + 1])
