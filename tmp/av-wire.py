#!/usr/bin/env python3
"""Wire batch AV photos: set image_url in data/batch-av.json and add
manifest entries (source_url -> LOCAL path) in data/image-manifest.json.
All 12 source URLs were verified by md5(url)[:8] == filename hash."""
import json

BASE = "/home/hatch/workspace/thebestalbuquerque"

# name -> (source_url, local file)
PHOTOS = {
    "Dr. Gabrielle Marie Adams, MD": (
        "https://static.wixstatic.com/media/d8a66d_12975e1b44744c399813f1d156b64513~mv2.jpg/v1/fill/w_590,h_590,al_c,lg_1,q_80,usm_1.20_1.00_0.01/Adams_250.jpg",
        "dr-gabrielle-marie-adams-md-f41dfd5f.jpg"),
    "Dr. Howard K. Gogel, MD": (
        "https://static.wixstatic.com/media/d8a66d_fe27002e02f745b5879bd954796a4b47~mv2.jpg/v1/fill/w_590,h_590,al_c,lg_1,q_80,usm_1.20_1.00_0.01/d8a66d_fe27002e02f745b5879bd954796a4b47~mv2.jpg",
        "dr-howard-k-gogel-md-d281158d.jpg"),
    "Dr. Nikki Lynn Parker-Ray, MD": (
        "https://static.wixstatic.com/media/d8a66d_9fe4ef8b739d4fc6b286525bf93f04ec~mv2.jpg/v1/fill/w_590,h_590,al_c,lg_1,q_80,usm_1.20_1.00_0.01/n_parker-ray_edited.jpg",
        "dr-nikki-lynn-parker-ray-md-e6483664.jpg"),
    "Dr. Angelina Adelida Villas-Adams, MD": (
        "https://static.wixstatic.com/media/d8a66d_01e35ce28fd04ad98e89c4f5702f9ede~mv2.jpg/v1/fill/w_590,h_590,al_c,lg_1,q_80,usm_1.20_1.00_0.01/villas-adams_250_edited.jpg",
        "dr-angelina-adelida-villas-adams-md-389a47ba.jpg"),
    "Dr. Lindsay A. Uribe, MD": (
        "https://static.wixstatic.com/media/d8a66d_4c152975e0ba4f2cbb7c73389acbd541~mv2.jpg/v1/crop/x_276,y_0,w_2397,h_2400/fill/w_590,h_590,al_c,q_80,usm_1.20_1.00_0.01/SWGA%206860.jpg",
        "dr-lindsay-a-uribe-md-ef4b8a7d.jpg"),
    "Dr. Azadeh F. Fotouhie, MD": (
        "https://static.wixstatic.com/media/d8a66d_d24fc0e11a7949409774e7f9c7b49f6e~mv2.jpg/v1/crop/x_878,y_0,w_2397,h_2400/fill/w_590,h_590,al_c,q_80,usm_1.20_1.00_0.01/SWGA%20Fotouhie%208638.jpg",
        "dr-azadeh-f-fotouhie-md-24d30fb5.jpg"),
    "Dr. Lance Trent Taylor, MD": (
        "https://static.wixstatic.com/media/d8a66d_fcb00636969d482faaf619703c77a6ce~mv2.jpg/v1/fill/w_590,h_590,al_c,lg_1,q_80,usm_1.20_1.00_0.01/LTaylor-250x250-32oe99y0yw29fh83xrun7k.jpg",
        "dr-lance-trent-taylor-md-46d61cab.jpg"),
    "Dr. Mitchal Aric Schreiner, MD": (
        "https://static.wixstatic.com/media/d8a66d_0f95fc2c69a64b67b4597f1bcdbf3df8~mv2.jpg/v1/fill/w_590,h_590,al_c,lg_1,q_80,usm_1.20_1.00_0.01/schreiner_250.jpg",
        "dr-mitchal-aric-schreiner-md-02997e3c.jpg"),
    "Dr. Antoine F. Jakiche, MD": (
        "https://static.wixstatic.com/media/d8a66d_8aa3e236e3b84074b1b44a5a34c963ae~mv2.jpg/v1/fill/w_590,h_590,al_c,lg_1,q_80,usm_1.20_1.00_0.01/Jakiche2cRita-9509_edited_edited-e1584044713953-3ahzo62fsnnsg860vgrocg%402x.jpg",
        "dr-antoine-f-jakiche-md-82c80181.jpg"),
    "Jeremy Navarro Realty Group": (
        "https://jeremynavarrorealtygroup.com/wp-content/uploads/2026/03/Jeremy2-768x512.jpg",
        "jeremy-navarro-realty-group-07208c1d.jpg"),
    "Albuquerque Realty": (
        "https://u.realgeeks.media/abqrealestateagent/Leland_Clean_whit_background_A.jpg",
        "albuquerque-realty-eafda52c.jpg"),
    "Relentless Real Estate": (
        "https://d33n85gzrwh0ic.cloudfront.net/profiles/250c1167-3e51-4e26-9794-634c58d7d29c/gallery-relentless-real-estate-albuquerque-nm-0-1794060965195-665f2493.jpg",
        "relentless-real-estate-7313f9c0.jpg"),
}

# 1. batch-av.json
with open(f"{BASE}/data/batch-av.json") as f:
    data = json.load(f)
n_set = 0
for kw in data:
    for b in kw["businesses"]:
        if b["name"] in PHOTOS:
            url, _ = PHOTOS[b["name"]]
            assert b.get("image_url") in (None, url), b["name"]
            b["image_url"] = url
            n_set += 1
        else:
            assert b.get("image_url") is None, b["name"]
assert n_set == 12, n_set
with open(f"{BASE}/data/batch-av.json", "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
print("batch-av.json: image_url set for", n_set)

# 2. image-manifest.json
with open(f"{BASE}/data/image-manifest.json") as f:
    manifest = json.load(f)
dl = manifest.setdefault("downloaded", {})
before = len(dl)
for name, (url, fname) in PHOTOS.items():
    local = f"public/assets/images/{fname}"
    if url in dl:
        assert dl[url] == local, (url, dl[url], local)
    else:
        dl[url] = local
with open(f"{BASE}/data/image-manifest.json", "w") as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"manifest: {before} -> {len(dl)} entries (+{len(dl)-before})")

# 3. verify no /R2/ paths among new entries, all files exist
import os
for name, (url, fname) in PHOTOS.items():
    p = f"{BASE}/public/assets/images/{fname}"
    assert os.path.exists(p), p
    assert not dl[url].startswith("https://pub-"), url
print("all 12 local files exist; manifest values are LOCAL paths (not R2)")
