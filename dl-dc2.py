#!/usr/bin/env python3
"""Batch DC photos, part 2: the 4 remaining businesses."""
import hashlib
import json
import os
import shutil
import subprocess

REPO = os.path.expanduser("~/workspace/thebestalbuquerque")
IMG_DIR = os.path.join(REPO, "public/assets/images")
SCRATCH = os.path.expanduser("~/.tmp-dc/dl2")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"

JOBS = [
    ("Age to Age Counseling PC",
     "https://assets.sagemenu.com/counseling-solutions-rio-rancho/similar/similar01-1.webp",
     "age-to-age-counseling",
     "https://www.rehab.com/wp-content/uploads/2024/09/age-to-age-counseling-pc-nm-87113-lounge-696x392.webp"),
    ("Relationship Center of Albuquerque",
     "https://s3-media3.fl.yelpcdn.com/bphoto/DKwEk1iSNQPyXupytKexng/l.jpg",
     "relationship-center-of-albuquerque",
     None),
    ("Albuquerque Guidance Center",
     "https://www.abqgc.com/assets/charmaine-lopez-founder.png",
     "albuquerque-guidance-center",
     None),
    ("Albuquerque Never Too Late Counseling",
     "https://www.abqnevertoolatecounseling.com/wp-content/uploads/2016/01/howiwillhelp.jpg",
     "albuquerque-never-too-late-counseling",
     None),
]

EXT_BY_CT = {
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
    "image/gif": ".gif",
    "image/avif": ".avif",
}


def fetch(url, dest, referer=True):
    cmd = ["curl", "-sL", "--max-time", "60", "-A", UA, "-o", dest]
    if referer:
        cmd += ["-H", f"Referer: {REFERER}"]
    cmd += ["-w", "%{http_code} %{content_type}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    parts = r.stdout.strip().split()
    return (parts[0] if parts else "000",
            parts[1].split(";")[0].strip().lower() if len(parts) > 1 else "")


def main():
    os.makedirs(SCRATCH, exist_ok=True)
    from PIL import Image
    manifest = json.load(open(os.path.join(REPO, "data/image-manifest.json")))
    downloaded = manifest["downloaded"]
    batch = json.load(open(os.path.join(REPO, "data/batch-dc.json")))
    by_name = {}
    for g in batch:
        for b in g["businesses"]:
            by_name[b["name"]] = b

    for name, url, slug, fallback in JOBS:
        tag = hashlib.md5(url.encode()).hexdigest()[:8]
        tmp = os.path.join(SCRATCH, f"{slug}-{tag}.tmp")
        code, ctype = fetch(url, tmp)
        if not code.startswith("2"):
            code, ctype = fetch(url, tmp, referer=False)
        if not code.startswith("2") and fallback:
            print(f"{name}: primary failed {code}, trying fallback")
            url = fallback
            tag = hashlib.md5(url.encode()).hexdigest()[:8]
            tmp = os.path.join(SCRATCH, f"{slug}-{tag}.tmp")
            code, ctype = fetch(url, tmp)
            if not code.startswith("2"):
                code, ctype = fetch(url, tmp, referer=False)
        if not code.startswith("2") or not ctype.startswith("image/"):
            print(f"FAIL {name}: HTTP {code} ctype {ctype}")
            continue
        ext = EXT_BY_CT.get(ctype, ".jpg")
        fname = f"{slug}-{tag}{ext}"
        final = os.path.join(IMG_DIR, fname)
        try:
            im = Image.open(tmp)
            im.verify()
            im = Image.open(tmp)
            w, h = im.size
            fmt = im.format
        except Exception as e:
            print(f"FAIL {name}: PIL invalid {e}")
            continue
        size = os.path.getsize(tmp)
        if size <= 1000:
            print(f"FAIL {name}: too small {size} (possible hotlink trap)")
            continue
        if size > 500 * 1024:
            im = Image.open(tmp)
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGB")
            im.thumbnail((800, 800))
            if fmt == "PNG":
                fname = f"{slug}-{tag}.jpg"
                final = os.path.join(IMG_DIR, fname)
                im.save(final, "JPEG", quality=82)
            elif fmt in ("JPEG", "WEBP"):
                im.save(final, fmt, quality=82)
            else:
                im.save(final, fmt)
            size = os.path.getsize(final)
            print(f"RESIZED {name}: {w}x{h} -> {size} bytes as {fname}")
        else:
            shutil.move(tmp, final)
        downloaded[url] = f"public/assets/images/{fname}"
        by_name[name]["image_url"] = url
        print(f"OK {name}: {fname} {w}x{h} {size} bytes")

    json.dump(manifest, open(os.path.join(REPO, "data/image-manifest.json"), "w"),
              indent=2, ensure_ascii=False)
    json.dump(batch, open(os.path.join(REPO, "data/batch-dc.json"), "w"),
              indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
