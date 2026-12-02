#!/usr/bin/env python3
"""Download one image per business for batch BZ via curl, validate, resize, move.
Usage: python3 download-bz.py <jobs.json>
jobs.json: list of {"name": slug-name, "url": source_url}
Writes files into public/assets/images/, prints a report JSON.
"""
import json, sys, os, hashlib, subprocess, shutil, uuid
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"
IMGDIR = "public/assets/images"

def slugify(name):
    import re
    s = name.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s

def ext_from_ct(ct):
    ct = (ct or "").split(";")[0].strip().lower()
    return {"image/jpeg": ".jpg", "image/png": ".png", "image/gif": ".gif",
            "image/webp": ".webp", "image/avif": ".avif"}.get(ct)

def main():
    jobs = json.load(open(sys.argv[1]))
    report = []
    for job in jobs:
        name, url = job["name"], job["url"]
        tmp = f"/tmp/bz-dl-{uuid.uuid4().hex[:8]}"
        r = subprocess.run(["curl", "-sSL", "--connect-timeout", "15", "--max-time", "90",
                            "-A", UA, "-H", "Accept: */*", "-H", f"Referer: {REFERER}",
                            "-o", tmp, "-w", "%{http_code}|%{content_type}|%{size_download}",
                            url], capture_output=True, text=True)
        out = r.stdout.strip()
        try:
            code, ct, size = out.rsplit("|", 2)
            size = int(size)
        except ValueError:
            report.append({"name": name, "url": url, "ok": False, "error": f"curl out={out!r} rc={r.returncode} err={r.stderr[:200]}"})
            continue
        if code != "200" or not ct.startswith("image/") or size <= 1000:
            report.append({"name": name, "url": url, "ok": False, "error": f"http={code} ct={ct} size={size}"})
            continue
        ext = ext_from_ct(ct)
        if not ext:
            report.append({"name": name, "url": url, "ok": False, "error": f"unknown image ct {ct}"})
            continue
        try:
            im = Image.open(tmp)
            im.verify()
            im = Image.open(tmp)
            w, h = im.size
            fmt = im.format
        except Exception as e:
            report.append({"name": name, "url": url, "ok": False, "error": f"PIL invalid: {e}"})
            continue
        slug = slugify(name)
        md5 = hashlib.md5(url.encode()).hexdigest()[:8]
        fname = f"{slug}-{md5}{ext}"
        dest = os.path.join(IMGDIR, fname)
        # resize if over ~500KB or wider than 1000px
        need_resize = size > 500_000 or w > 1000
        if need_resize:
            im2 = im.copy()
            im2.thumbnail((800, 800))
            if im2.mode in ("RGBA", "LA", "P") and ext in (".jpg",):
                im2 = im2.convert("RGB")
            im2.save(dest, quality=82, optimize=True)
            newsize = os.path.getsize(dest)
            # PNG still >500KB -> convert to JPEG
            if ext == ".png" and newsize > 500_000:
                jpg = dest[:-4] + ".jpg"
                im2.convert("RGB").save(jpg, quality=82, optimize=True)
                os.remove(dest)
                dest, fname = jpg, fname[:-4] + ".jpg"
                newsize = os.path.getsize(dest)
            report.append({"name": name, "url": url, "ok": True, "file": fname, "size": newsize, "orig_size": size, "orig_dims": [w, h], "resized": True})
        else:
            shutil.move(tmp, dest)
            report.append({"name": name, "url": url, "ok": True, "file": fname, "size": size, "orig_dims": [w, h], "resized": False})
        if os.path.exists(tmp):
            os.remove(tmp)
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
