#!/usr/bin/env python3
"""Wire batch AU photos: set image_url in data/batch-au.json and add the 10
NEW source->local entries to data/image-manifest.json 'downloaded'.
Reuse photos are NOT added to the manifest (their source URLs already map
to R2 URLs there); only their image_url is set.
"""
import json

BASE = "/home/hatch/workspace/thebestalbuquerque"

# name -> (source_url, local_file or None for reuse)
PHOTOS = {
    # best green chili cheeseburger
    "Frontier Restaurant": ("https://images.fineartamerica.com/images/artworkimages/mediumlarge/3/frontier-restaurant-albuquerque-new-mexico-usa-bob-pardue.jpg", None),
    "66 Diner": ("https://images.familydestinationsguide.com/wp-content/uploads/2025/04/2a.-66-Diner-Albuquerque.jpg", None),
    "The Grill on San Mateo": ("https://lh3.googleusercontent.com/places/ANXAkqGsT7_xb5nTP59cb2XBUU_CcuWYpIymZWkX5uiCO6Z0R0LTjNSo0zZBhaybdAfEmbA4RiNcSdBKpT1JZWJ_rcDGSV5v2W-yrw=s1600-w480", "public/assets/images/the-grill-on-san-mateo-436a37cb.jpg"),
    "Monte Carlo Liquors & Steak House": ("https://southwestcontemporary.com/wp-content/uploads/2023/05/4A4EC9D0-07DD-4E92-AAF9-84079AC97418.jpg", None),
    "Owl Cafe": ("https://images.familydestinationsguide.com/wp-content/uploads/2025/04/7b.-The-Owl-Cafe-Albuquerque.jpg", None),
    "Monroe's Restaurant": ("https://monroeschile.com/images/design/slide1.webp", None),
    "Laguna Burger": ("https://cdn10.localdatacdn.com/nm/albuquerque/2329362/original/JWoeBlA4uP.jpg", "public/assets/images/laguna-burger-5cc6cce2.jpg"),
    "Holy Burger": ("https://b4385483.smushcdn.com/4385483/wp-content/uploads/2013/08/HolyCow15-scaled.jpeg?lossy=2&strip=1&webp=1", "public/assets/images/holy-burger-a9534c48.jpg"),
    "Bob's Burgers": ("https://stayabq.com/wp-content/uploads/2026/11/bob-s-burgers-juan-tabo-blvd-stayabq-1024x683.jpg", "public/assets/images/bobs-burgers-e0874123.jpg"),
    "Blake's Lotaburger": ("https://dynamic-media.tacdn.com/media/photo-o/19/26/39/7b/blake-s-lotaburger.jpg", "public/assets/images/blakes-lotaburger-61dbd158.jpg"),
    # best endocrinologist
    "Dr. Kathleen Colleran, MD": ("https://dims.healthgrades.com/dims3/MMH/format/webp/?url=https:%2F%2Fphotos.healthgrades.com%2Fimg%2Fprov%2F3%2Fg%2Fc%2F3gc2b_w185h248_v4d92dac1a63b4c4bde385bd08d23fafa1b5202e2.jpg%3Fname%3DDr.%2520Kathleen%2520Colleran%252C%2520MD", None),
    "Dr. Namrata Jannareddy, MD": ("https://dims.healthgrades.com/dims3/MMH/format/webp/?url=https:%2F%2Fphotos.healthgrades.com%2Fimg%2Fprov%2Fg%2Fk%2Ff%2Fgkfepiv459_w185h248_vaee3a91917d626e074a1a467f06e628874167194.jpg%3Fname%3DDr.%2520Namrata%2520Jannareddy%252C%2520MD", None),
    "Dr. Anita Sloan, MD": ("https://doximity-res.cloudinary.com/images/f_auto,q_auto,t_public_profile_photo_320x320/ifjlkzjgqrsbph6c4yld/anita-sloan-md-albuquerque-nm.jpg?noindex=true", "public/assets/images/dr-anita-sloan-md-ad4f1f2a.jpg"),
    "Dr. Marta Terlecki, MD": ("https://doximity-res.cloudinary.com/images/f_auto,q_auto,t_public_profile_photo_320x320/eqsbflxkwi2kemauyzqo/marta-terlecki-md-albuquerque-nm.jpg", "public/assets/images/dr-marta-terlecki-md-b89cb306.jpg"),
    "Dr. Ivan Pinon, MD": ("https://dims.healthgrades.com/dims3/MMH/format/webp/?url=https:%2F%2Fphotos.healthgrades.com%2Fimg%2Fprov%2Fy%2Fs%2Fg%2Fysgj5_w185h248_v193e089db63d9c90585140e34bc6f00c82fdcb78.jpg%3Fname%3DDr.%2520Ivan%2520Pinon%252C%2520MD", None),
    "Dr. Maisoon Torfah, MD": ("https://dims.healthgrades.com/dims3/MMH/format/webp/?url=https:%2F%2Fphotos.healthgrades.com%2Fimg%2Fprov%2Fx%2Fy%2Fn%2Fxynfqs4_w185h248_v216a628ae5bd25d1b72a60086b3d996646f14ab0.jpg%3Fname%3DDr.%2520Maisoon%2520Torfah%252C%2520MD", None),
    "Dr. Mansi Mehta, MD": ("https://doximity-res.cloudinary.com/images/f_auto,q_auto,t_public_profile_photo_320x320/v3fqlmjjfo16k5fzzuai/mansi-mehta-md-albuquerque-nm.jpg", "public/assets/images/dr-mansi-mehta-md-e390ed3c.jpg"),
    "Dr. Patil Balozian, MD": ("https://cdn.ardenthealthservices.com/providers/1992317879.webp", "public/assets/images/dr-patil-balozian-md-ad567a1e.webp"),
    "Dr. May Reyes, MD": ("https://threebestrated.com/images/MayReyesMDPRESBYTERIANMEDICALGROUPENDOCRINOLOGY-Albuquerque-NM.jpeg", "public/assets/images/dr-may-reyes-md-9e3735c5.jpg"),
    # Dr. Christina Lovato, MD -> null (no verifiable photo)
}

batch_path = f"{BASE}/data/batch-au.json"
man_path = f"{BASE}/data/image-manifest.json"

batch = json.load(open(batch_path))
man = json.load(open(man_path))

matched = 0
for kw in batch:
    for b in kw["businesses"]:
        name = b["name"]
        if name == "Dr. Christina Lovato, MD":
            assert b.get("image_url") is None, name
            matched += 1
            continue
        assert name in PHOTOS, f"no photo mapping for {name!r}"
        src, local = PHOTOS[name]
        b["image_url"] = src
        matched += 1
        if local is not None:
            assert src not in man["downloaded"], f"manifest already has {src}"
            man["downloaded"][src] = local

assert matched == 20, f"matched {matched}, expected 20"
assert len(PHOTOS) == 19, len(PHOTOS)

json.dump(batch, open(batch_path, "w"), indent=2)
open(batch_path, "a").write("\n")
json.dump(man, open(man_path, "w"), indent=2)
open(man_path, "a").write("\n")
print("wired 19 image_urls in batch-au.json (Lovato null); manifest downloaded now",
      len(man["downloaded"]), "entries (+10 new local)")
