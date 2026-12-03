#!/usr/bin/env python3
"""Download batch DC photos via curl, validate, resize, update manifest + batch file.
Manifest entries go INSIDE data/image-manifest.json['downloaded'] (DA lesson).
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys

REPO = os.path.expanduser("~/workspace/thebestalbuquerque")
IMG_DIR = os.path.join(REPO, "public/assets/images")
SCRATCH = os.path.expanduser("~/.tmp-dc/dl")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
REFERER = "https://the-best-albuquerque.pages.dev/"

# (business name as in batch-dc.json, source image URL, slug)
JOBS = [
    ("The Evolution Group, Inc.",
     "https://www.rehab.com/wp-content/uploads/2024/09/evolution-group-albuquerque-nm-87102-entrance.jpeg",
     "the-evolution-group"),
    ("High Desert Healing",
     "https://cdn10.localdatacdn.com/nm/albuquerque/5336160/original/zQX2plc7N3.jpg",
     "high-desert-healing"),
    ("Age to Age Counseling PC",
     "https://www.freementalhealth.us/gallery/12613_nm_albuquerque_age-to-age-counseling-pc_mxz.jpg",
     "age-to-age-counseling"),
    ("Albuquerque Therapy Center",
     "https://www.albuquerquetherapycenter.com/wp-content/uploads/2025/11/kira-burgess-elmers-office.jpg",
     "albuquerque-therapy-center"),
    ("Sandia Therapy and Wellness Center",
     "https://irp.cdn-website.com/24b7cef5/dms3rep/multi/opt/sandia-therapy-office-albuquerque-640w.jpg",
     "sandia-therapy-and-wellness-center"),
    ("Coach Al's Driving School",
     "https://www.coachalsdrivingschool.com/images/service1.jpg",
     "coach-al-s-driving-school"),
    ("Old School of Driving",
     "https://manejaseguro.us/wp-content/uploads/2024/05/AF1QipOVfF_-MolhZXXJpCpQYT7M77oiVKee_z8bFxv8w800-h500-k-no.jpeg",
     "old-school-of-driving"),
    ("Achievement Driving School",
     "https://img1.wsimg.com/isteam/ip/64500b7f-c8f0-4bf2-a62d-818485cebc33/36b1f856-47f2-4bbb-8410-3e0594103ffa.jpg",
     "achievement-driving-school"),
    ("Turner's School of Driving",
     "https://lh5.googleusercontent.com/p/AF1QipOqd_UpBaH3qPausx4b1Kx4ZLIjAKTtd3RK5md2=w650-h317-k-no",
     "turner-s-school-of-driving"),
    ("Duke City Driver Education",
     "https://lh5.googleusercontent.com/p/AF1QipOx_4QiTGHyMSg9Lnx_di4em41kxO2sMDSyirdt=w408-h544-k-no",
     "duke-city-driver-education"),
    ("McGinnis Driver Safety Centers",
     "https://cdn2.localdatacdn.com/nm/albuquerque/5939006/original/ETjXoE2kj5.jpg",
     "mcginnis-driver-safety-centers"),
    ("Brad Stevenson, LLC - Quantum Behavioral Psychology",
     "https://27emotions.com/assets/grand-hall.webp",
     "brad-stevenson-quantum-behavioral-psychology"),
    ("Desert Road Academy LLC",
     "https://img1.wsimg.com/isteam/getty/2213856810",
     "desert-road-academy"),
]

EXT_BY_CT = {
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
    "image/gif": ".gif",
    "image/avif": ".avif",
}


def slug_md5(url):
    return hashlib.md5(url.encode()).hexdigest()[:8]


def download(url, dest, referer=True):
    cmd = ["curl", "-sL", "--max-time", "60", "-A", UA, "-o", dest]
    if referer:
        cmd += ["-H", f"Referer: {REFERER}"]
    cmd += ["-w", "%{http_code} %{content_type}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    parts = r.stdout.strip().split()
    code = parts[0] if parts else "000"
    ctype = parts[1] if len(parts) > 1 else ""
    return code, ctype


def main():
    os.makedirs(SCRATCH, exist_ok=True)
    from PIL import Image

    manifest_path = os.path.join(REPO, "data/image-manifest.json")
    manifest = json.load(open(manifest_path))
    downloaded = manifest["downloaded"]

    batch_path = os.path.join(REPO, "data/batch-dc.json")
    batch = json.load(open(batch_path))
    by_name = {}
    for group in batch:
        for b in group["businesses"]:
            by_name[b["name"]] = b

    results = []
    for name, url, slug in JOBS:
        tag = slug_md5(url)
        tmp = os.path.join(SCRATCH, f"{slug}-{tag}.tmp")
        code, ctype = download(url, tmp)
        if code != "200" and "2" not in code[:1]:
            # retry without Referer (hotlink trap)
            code, ctype = download(url, tmp, referer=False)
        if not code.startswith("2"):
            print(f"FAIL {name}: HTTP {code} {url}")
            results.append((name, None, f"HTTP {code}"))
            continue
        ctype = ctype.split(";")[0].strip().lower()
        if not ctype.startswith("image/"):
            print(f"FAIL {name}: content-type {ctype}")
            results.append((name, None, f"content-type {ctype}"))
            continue
        ext = EXT_BY_CT.get(ctype, ".jpg")
        fname = f"{slug}-{tag}{ext}"
        final = os.path.join(IMG_DIR, fname)
        # validate with PIL
        try:
            im = Image.open(tmp)
            im.verify()
            im = Image.open(tmp)
            w, h = im.size
            fmt = im.format
        except Exception as e:
            print(f"FAIL {name}: PIL invalid: {e}")
            results.append((name, None, f"PIL invalid {e}"))
            continue
        size = os.path.getsize(tmp)
        if size <= 1000:
            print(f"FAIL {name}: too small {size} bytes (possible hotlink trap)")
            results.append((name, None, f"too small {size}"))
            continue
        # resize if over ~500 KB
        if size > 500 * 1024:
            im = Image.open(tmp)
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGB")
            im.thumbnail((800, 800))
            if fmt == "PNG" and im.mode == "RGB":
                # convert to JPEG to save space; write directly with .jpg name
                fname = f"{slug}-{tag}.jpg"
                final = os.path.join(IMG_DIR, fname)
                im.save(final, "JPEG", quality=82)
            else:
                im.save(final, fmt, quality=82) if fmt in ("JPEG", "WEBP") else im.save(final, fmt)
            size = os.path.getsize(final)
            print(f"RESIZED {name}: {w}x{h} -> {size} bytes as {fname}")
        else:
            shutil.move(tmp, final)
        downloaded[url] = f"public/assets/images/{fname}"
        by_name[name]["image_url"] = url
        print(f"OK {name}: {fname} {w}x{h} {size} bytes")
        results.append((name, fname, "ok"))

    json.dump(manifest, open(manifest_path, "w"), indent=2, ensure_ascii=False)
    json.dump(batch, open(batch_path, "w"), indent=2, ensure_ascii=False)
    print("---")
    for name, fname, status in results:
        print(f"{status}\t{name}\t{fname or ''}")


if __name__ == "__main__":
    main()
