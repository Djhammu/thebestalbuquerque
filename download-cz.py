#!/usr/bin/env python3
"""Download one image per business for batch CZ via curl, validate, resize, move.
Usage: python3 download-cz.py <jobs.json>
jobs.json: list of {"name": slug-name, "url": source_url, "fetch_url": optional actual download URL}
Writes files into public/assets/images/, prints a report JSON.
Scratch: ~/.tmp-cz/ (unique temp file per download).
"""
import json, sys, os, hashlib, subprocess, shutil, uuid, re
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"
IMGDIR = "public/assets/images"
SCRATCH = os.path.expanduser("~/.tmp-cz")
os.makedirs(SCRATCH, exist_ok=True)

def slugify(name):
    s = name.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s

def ext_from_ct(ct):
    ct = (ct or "").split(";")[0].strip().lower()
    return {"image/jpeg": ".jpg", "image/png": ".png", "image/gif": ".gif",
            "image/webp": ".webp", "image/avif": ".avif"}.get(ct)

def fetch(url, referer=True):
    tmp = os.path.join(SCRATCH, f"cz-dl-{uuid.uuid4().hex[:8]}")
    cmd = ["curl", "-sSL", "--connect-timeout", "15", "--max-time", "90",
           "-A", UA, "-H", "Accept: */*"]
    if referer:
        cmd += ["-H", f"Referer: {REFERER}"]
    cmd += ["-o", tmp, "-w", "%{http_code}|%{content_type}|%{size_download}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.strip()
    try:
        code, ct, size = out.rsplit("|", 2)
        size = int(size)
    except ValueError:
        return tmp, None, None, None, f"curl out={out!r} rc={r.returncode} err={r.stderr[:200]}"
    return tmp, code, ct, size, None

def main():
    jobs = json.load(open(sys.argv[1]))
    report = []
    for job in jobs:
        name, url = job["name"], job["url"]
        durl = job.get("fetch_url", url)
        tmp, code, ct, size, err = fetch(durl)
        if err:
            report.append({"name": name, "url": url, "fetch_url": durl, "ok": False, "error": err})
            continue
        # suspiciously small PNG with referer -> retry without referer (hotlink trap)
        if code == "200" and ct.startswith("image/png") and size <= 1000:
            if os.path.exists(tmp):
                os.remove(tmp)
            tmp, code, ct, size, err = fetch(durl, referer=False)
            if err:
                report.append({"name": name, "url": url, "fetch_url": durl, "ok": False, "error": err})
                continue
        if code != "200" or size <= 1000 or not (ct.startswith("image/") or ct.startswith("application/octet-stream")):
            report.append({"name": name, "url": url, "fetch_url": durl, "ok": False, "error": f"http={code} ct={ct} size={size}"})
            if os.path.exists(tmp):
                os.remove(tmp)
            continue
        try:
            im = Image.open(tmp)
            im.verify()
            im = Image.open(tmp)
            w, h = im.size
            fmt = im.format
        except Exception as e:
            report.append({"name": name, "url": url, "fetch_url": durl, "ok": False, "error": f"PIL invalid: {e}"})
            if os.path.exists(tmp):
                os.remove(tmp)
            continue
        ext = ext_from_ct(ct)
        if not ext:
            # octet-stream fallback: trust PIL format
            ext = {".JPEG": ".jpg", "PNG": ".png", "GIF": ".gif", "WEBP": ".webp"}.get("." + (fmt or ""), None)
            if fmt == "JPEG":
                ext = ".jpg"
            elif fmt == "PNG":
                ext = ".png"
            elif fmt == "WEBP":
                ext = ".webp"
            elif fmt == "GIF":
                ext = ".gif"
            if not ext:
                report.append({"name": name, "url": url, "fetch_url": durl, "ok": False, "error": f"unknown image ct {ct} fmt {fmt}"})
                if os.path.exists(tmp):
                    os.remove(tmp)
                continue
        slug = slugify(name)
        md5 = hashlib.md5(url.encode()).hexdigest()[:8]
        fname = f"{slug}-{md5}{ext}"
        dest = os.path.join(IMGDIR, fname)
        need_resize = size > 500_000 or w > 1000
        if need_resize:
            im2 = im.copy()
            im2.thumbnail((800, 800))
            if im2.mode in ("RGBA", "LA", "P") and ext in (".jpg",):
                im2 = im2.convert("RGB")
            im2.save(dest, quality=82, optimize=True)
            newsize = os.path.getsize(dest)
            if ext == ".png" and newsize > 500_000:
                jpg = dest[:-4] + ".jpg"
                im2.convert("RGB").save(jpg, quality=82, optimize=True)
                os.remove(dest)
                dest, fname = jpg, fname[:-4] + ".jpg"
                newsize = os.path.getsize(dest)
            report.append({"name": name, "url": url, "fetch_url": durl, "ok": True, "file": fname, "size": newsize, "orig_size": size, "orig_dims": [w, h], "resized": True})
        else:
            shutil.move(tmp, dest)
            report.append({"name": name, "url": url, "fetch_url": durl, "ok": True, "file": fname, "size": size, "orig_dims": [w, h], "resized": False})
        if os.path.exists(tmp):
            os.remove(tmp)
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
