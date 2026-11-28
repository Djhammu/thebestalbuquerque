#!/usr/bin/env python3
"""Build the static site for thebestalbuquerque.com into public/.

Reads data/batch-a.json .. batch-j.json (researched JSON, never modified)
and data/articles-batch-*.json (per business articles), and generates:
homepage, one page per keyword, category hub pages, essential pages,
assets/style.css and assets/search.js. Run: python3 scripts/build.py
"""
import json
import re
import html as htmlmod
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT = ROOT / "public"
BATCHES = ["batch-%s" % c for c in "abcdefghijkl"]
SITE_NAME = "The Best Albuquerque"
DOMAIN = "https://thebestalbuquerque.com"
UPDATED = "November 2026"
CONTACT_EMAIL = "meetdjhammu@gmail.com"
HERO_PHOTO = ("https://chaco.new-mexico-hotels.com/data/Pictures/OriginalPhoto/"
              "17228/1722829/1722829776/picture-albuquerque-hotel-chaco-10.JPEG")

CATEGORIES = [
    {"slug": "cars-and-dealerships", "name": "Cars and Dealerships",
     "tag": "Find a car you can trust",
     "desc": ("Buying a car is stressful enough. These are the Albuquerque "
              "dealerships customers actually trust, ranked by real reviews."),
     "keywords": ["best used car dealerships albuquerque reviews",
                  "best ford dealerships albuquerque reviews"]},
    {"slug": "trucks-and-commercial-vehicles", "name": "Trucks and Commercial Vehicles",
     "tag": "Rigs, work trucks and the shops that keep them running",
     "desc": ("Work trucks, box trucks and heavy duty rigs. The dealers and "
              "service shops Albuquerque businesses rely on every day."),
     "keywords": ["best commercial truck dealerships albuquerque",
                  "best commercial vehicle dealerships albuquerque",
                  "best used truck dealerships albuquerque"]},
    {"slug": "doctors-and-health", "name": "Doctors and Health",
     "tag": "Care you can feel good about",
     "desc": ("Doctors, dentists and specialists, ranked by what patients "
              "say. Finding good care should not feel like a gamble."),
     "keywords": ["best dermatologist in albuquerque",
                  "best cardiologist in albuquerque nm",
                  "best dentist albuquerque",
                  "best chiropractor albuquerque",
                  "best eye doctor in albuquerque",
                  "best orthopedic doctors in albuquerque",
                  "best audiologists in albuquerque nm",
                  "best gynecologist in albuquerque",
                  "best podiatrist in albuquerque",
                  "best neurologist in albuquerque",
                  "best bariatric surgeons in albuquerque",
                  "best cataract surgeon in albuquerque",
                  "best breast augmentation surgeons in albuquerque",
                  "best breast surgeon in albuquerque"]},
    {"slug": "home-services", "name": "Home Services",
     "tag": "Pros who show up and do it right",
     "desc": ("When something breaks at home, you want someone who shows up "
              "and does it right. These are the pros locals recommend most."),
     "keywords": ["best plumbers in albuquerque"]},
    {"slug": "restaurants-and-hotels", "name": "Restaurants and Hotels",
     "tag": "Eat well, sleep well",
     "desc": ("From green chile breakfasts to date night dinners, and a good "
              "night's sleep after. The places Albuquerque keeps coming back to."),
     "keywords": ["best restaurants in albuquerque",
                  "best hotels in albuquerque"]},
    {"slug": "legal-services", "name": "Legal Services",
     "tag": "Lawyers with strong client reviews",
     "desc": ("When you need a lawyer, you need a good one. These firms have "
              "the strongest client reviews in the city."),
     "keywords": ["best lawyers in albuquerque"]},
    {"slug": "shopping-and-gifts", "name": "Shopping and Gifts",
     "tag": "Local shops, thoughtful gifts",
     "desc": ("Flowers and thoughtful gifts from local shops. Small "
              "businesses, real reviews, easy choices."),
     "keywords": ["best florist in albuquerque"]},
]

FEATURED_KEYWORDS = ["best restaurants in albuquerque",
                     "best dentist albuquerque",
                     "best hotels in albuquerque",
                     "best used car dealerships albuquerque reviews"]
LATEST_KEYWORDS = ["best commercial truck dealerships albuquerque",
                   "best commercial vehicle dealerships albuquerque",
                   "best orthopedic doctors in albuquerque",
                   "best audiologists in albuquerque nm",
                   "best used truck dealerships albuquerque",
                   "best florist in albuquerque",
                   "best gynecologist in albuquerque",
                   "best lawyers in albuquerque",
                   "best podiatrist in albuquerque",
                   "best neurologist in albuquerque",
                   "best bariatric surgeons in albuquerque",
                   "best cataract surgeon in albuquerque",
                   "best breast augmentation surgeons in albuquerque",
                   "best breast surgeon in albuquerque"]

# ---------------------------------------------------------------- helpers
def slugify(keyword: str) -> str:
    s = keyword.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")

def norm_name(name: str) -> str:
    # punctuation-insensitive so "Otero-Lopez" matches "Otero Lopez"
    return re.sub(r"[^a-z0-9]+", " ", (name or "").lower()).strip()

def clean_dashes(text: str) -> str:
    """Remove AI style dash punctuation from data prose. Verbatim review
    quotes are left alone, this is only applied to our own summaries and
    article text."""
    if not text:
        return text
    text = text.replace(" \u2014 ", ", ").replace("\u2014", ",")
    text = text.replace(" \u2013 ", " to ").replace("\u2013", "-")
    return text

def topic_phrase(keyword: str) -> str:
    """Keyword minus location/filler words, for clean sentences, e.g.
    'best dermatologist in albuquerque' -> 'best dermatologist'."""
    drop = {"albuquerque", "nm", "in", "reviews"}
    return " ".join(w for w in keyword.lower().split() if w not in drop)

def title_case(keyword: str) -> str:
    words = keyword.split()
    out = []
    for w in words:
        if w.lower() == "nm":
            out.append("NM")
        elif w.lower() in ("in", "of"):
            out.append(w.lower())
        else:
            out.append(w.capitalize())
    return " ".join(out)

def esc(v) -> str:
    return htmlmod.escape(str(v), quote=True)

def tel_link(phone: str) -> str:
    digits = re.sub(r"\D", "", phone or "")
    if len(digits) == 10:
        digits = "1" + digits
    return "+" + digits if digits else ""

def web_url(url):
    if not url:
        return None
    u = url.strip()
    if not u.startswith(("http://", "https://")):
        u = "https://" + u
    return u

def rating_text(rating):
    if rating is None:
        return None
    return f"{float(rating):g}"

def stars_html(rating, review_count):
    if rating is None:
        return '<span class="no-rating">Rating not listed</span>'
    r = float(rating)
    full = int(r + 0.5)
    full = max(0, min(5, full))
    stars = "★" * full + "☆" * (5 - full)
    rc = f" ({int(review_count):,} reviews)" if review_count else ""
    return (f'<span class="stars" aria-label="{r:g} out of 5 stars">{stars}</span>'
            f' <strong>{r:g}</strong>{esc(rc)}')

def initials(name: str) -> str:
    parts = re.findall(r"[A-Za-z0-9]+", name)
    return "".join(p[0] for p in parts[:2]).upper()

def paragraphs_from_plain(text: str) -> str:
    """Turn a plain text article (batch-g style, no HTML) into <p> blocks,
    splitting sentences into groups of three."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    paras = []
    for i in range(0, len(sentences), 3):
        chunk = " ".join(sentences[i:i + 3])
        paras.append(f"<p>{esc(clean_dashes(chunk))}</p>")
    return "".join(paras)

# ---------------------------------------------------------------- load data
keywords = []  # list of dicts: keyword, slug, title, businesses, category
for batch in BATCHES:
    path = DATA_DIR / f"{batch}.json"
    if not path.exists():
        continue
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    for entry in data:
        kw = entry["keyword"]
        cat = next((c for c in CATEGORIES if kw in c["keywords"]), None)
        keywords.append({
            "keyword": kw,
            "slug": slugify(kw),
            "title": title_case(kw),
            "businesses": sorted(entry["businesses"], key=lambda b: b.get("rank") or 999),
            "category": cat["name"] if cat else "All Lists",
            "category_slug": cat["slug"] if cat else "",
        })

by_slug = {k["slug"]: k for k in keywords}
TOTAL_BUSINESSES = sum(len(k["businesses"]) for k in keywords)

# ---------------------------------------------------------------- load articles
# article_by_slug[kw_slug][normalized business name] = article HTML
article_by_slug = {}
for path in sorted(DATA_DIR.glob("articles-batch-*.json")):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    for entry in data:
        slug = entry.get("slug") or slugify(entry["keyword"])
        slot = article_by_slug.setdefault(slug, {})
        for biz in entry.get("businesses", []):
            if biz.get("article"):
                slot[norm_name(biz.get("name"))] = clean_dashes(biz["article"])
# batch-g style: inline plain text article field on the business itself
for k in keywords:
    slot = article_by_slug.setdefault(k["slug"], {})
    for b in k["businesses"]:
        if norm_name(b.get("name")) not in slot and b.get("article"):
            slot[norm_name(b.get("name"))] = paragraphs_from_plain(b["article"])

def article_for(kw_slug, business_name):
    return article_by_slug.get(kw_slug, {}).get(norm_name(business_name))

# ---------------------------------------------------------------- load emails
# email_by_slug[kw_slug][normalized business name] = public contact email or None
email_by_slug = {}
for path in sorted(DATA_DIR.glob("emails-batch-*.json")):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = [data]
    for entry in data:
        slug = entry.get("slug") or slugify(entry["keyword"])
        slot = email_by_slug.setdefault(slug, {})
        for biz in entry.get("businesses", []):
            slot[norm_name(biz.get("name"))] = biz.get("email")

def email_for(kw_slug, business_name):
    return email_by_slug.get(kw_slug, {}).get(norm_name(business_name))

def cat_photo(cat):
    """First real business photo in a category, for hub and homepage cards."""
    for kw in cat["keywords"]:
        k = by_slug.get(slugify(kw))
        if not k:
            continue
        for b in k["businesses"]:
            if b.get("image_url"):
                return b["image_url"], b["name"]
    return None, None

def top_pick(k):
    return k["businesses"][0] if k["businesses"] else None

# ---------------------------------------------------------------- CSS
CSS = """/* The Best Albuquerque — shared stylesheet.
   Warm New Mexico desert feel: terracotta and cream, deep teal accent,
   serif display type, generous whitespace. */
:root {
  --terra: #b4552d;
  --terra-dark: #8a3d1c;
  --terra-soft: #f6e3d7;
  --teal: #14524e;
  --teal-dark: #0d3835;
  --gold: #c07f16;
  --cream: #faf5ec;
  --sand: #f3ead9;
  --sand-dark: #e9dcc4;
  --ink: #2a211a;
  --muted: #6f5f4d;
  --line: #e3d6bf;
  --card: #ffffff;
  --radius: 16px;
  --serif: Georgia, 'Iowan Old Style', 'Palatino Linotype', 'Times New Roman', serif;
  --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: var(--sans);
  color: var(--ink);
  background: var(--cream);
  line-height: 1.65;
}
a { color: var(--terra); text-decoration: none; }
a:hover { text-decoration: underline; }
img { max-width: 100%; display: block; }
h1, h2, h3 { font-family: var(--serif); font-weight: 700; line-height: 1.25; }
h2 { font-size: 1.9rem; margin: 0 0 0.4rem; letter-spacing: -0.01em; }
h2 a { color: var(--ink); }
h2 a:hover { color: var(--terra); }

/* Nav */
.site-nav {
  position: sticky; top: 0; z-index: 50;
  background: rgba(250, 245, 236, 0.97);
  border-bottom: 1px solid var(--line);
  backdrop-filter: blur(4px);
}
.nav-inner {
  max-width: 1140px; margin: 0 auto; padding: 0.75rem 1.25rem;
  display: flex; align-items: center; justify-content: space-between; gap: 1rem;
}
.brand { font-family: var(--serif); font-size: 1.35rem; font-weight: 700; color: var(--ink); letter-spacing: -0.01em; }
.brand span { color: var(--terra); }
.brand:hover { text-decoration: none; }
.nav-links { display: flex; gap: 1.3rem; font-size: 0.95rem; }
.nav-links a { color: var(--muted); font-weight: 600; }
.nav-links a:hover { color: var(--terra); text-decoration: none; }

/* Layout */
.wrap { max-width: 1140px; margin: 0 auto; padding: 0 1.25rem 3rem; }
.wrap-narrow { max-width: 760px; margin: 0 auto; padding: 0 1.25rem 3rem; }
.section { padding: 3rem 0 0.5rem; }
.section-sub { color: var(--muted); margin: 0 0 1.4rem; font-size: 1.05rem; max-width: 680px; }
.eyebrow {
  font-size: 0.8rem; font-weight: 800; letter-spacing: 0.12em; text-transform: uppercase;
  color: var(--terra); margin: 0 0 0.5rem;
}

/* Hero */
.hero {
  position: relative; color: #fff; text-align: center;
  padding: 5rem 1.25rem 4.5rem;
  background-color: #5c2a12;
  background-image: linear-gradient(rgba(60, 22, 6, 0.62), rgba(60, 22, 6, 0.55)), url("__HERO_PHOTO__");
  background-size: cover; background-position: center;
}
.hero h1 {
  margin: 0 auto 0.8rem; max-width: 820px;
  font-size: 3.1rem; line-height: 1.12; letter-spacing: -0.015em;
  text-shadow: 0 2px 18px rgba(0,0,0,0.35);
}
.hero p.lede {
  margin: 0 auto 1.8rem; max-width: 640px; font-size: 1.2rem; line-height: 1.6;
  text-shadow: 0 1px 10px rgba(0,0,0,0.4);
}
.search-box { max-width: 580px; margin: 0 auto; }
.search-box input {
  width: 100%; padding: 1rem 1.3rem; font-size: 1.08rem;
  border: none; border-radius: 999px; outline: none;
  box-shadow: 0 6px 24px rgba(0,0,0,0.35);
}
.search-hint { font-size: 0.92rem; opacity: 0.92; margin-top: 0.7rem; text-shadow: 0 1px 8px rgba(0,0,0,0.4); }

/* Stats band */
.stats-band {
  max-width: 1140px; margin: -2.2rem auto 0; padding: 0 1.25rem;
  position: relative; z-index: 2;
}
.stats {
  background: #fff; border: 1px solid var(--line); border-radius: var(--radius);
  box-shadow: 0 10px 30px rgba(42, 33, 26, 0.10);
  display: grid; grid-template-columns: repeat(4, 1fr);
  padding: 1.4rem 0.5rem; text-align: center;
}
.stat strong { display: block; font-family: var(--serif); font-size: 2rem; color: var(--terra); line-height: 1.1; }
.stat span { font-size: 0.92rem; color: var(--muted); }
.stat + .stat { border-left: 1px solid var(--line); }

/* Grids and cards */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 1.25rem; }
.cat-card, .guide-card {
  background: var(--card); border: 1px solid var(--line); border-radius: var(--radius);
  overflow: hidden; display: flex; flex-direction: column;
  transition: box-shadow 0.2s ease, transform 0.2s ease;
}
.cat-card:hover, .guide-card:hover { box-shadow: 0 12px 28px rgba(42, 33, 26, 0.12); transform: translateY(-2px); }
.cat-photo, .guide-photo { aspect-ratio: 16 / 9; overflow: hidden; background: var(--sand); }
.cat-photo img, .guide-photo img { width: 100%; height: 100%; object-fit: cover; }
.cat-body, .guide-body { padding: 1.1rem 1.25rem 1.3rem; display: flex; flex-direction: column; gap: 0.4rem; flex: 1; }
.cat-body h3, .guide-body h3 { margin: 0; font-size: 1.25rem; }
.cat-body h3 a, .guide-body h3 a { color: var(--ink); }
.cat-body h3 a:hover, .guide-body h3 a:hover { color: var(--terra); }
.cat-tag { font-size: 0.95rem; color: var(--muted); margin: 0; }
.cat-meta { font-size: 0.88rem; color: var(--muted); margin: auto 0 0; padding-top: 0.5rem; }
.cat-meta strong { color: var(--ink); }
.count-badge {
  display: inline-block; font-size: 0.78rem; font-weight: 700; color: var(--terra-dark);
  background: var(--terra-soft); border-radius: 999px; padding: 0.12rem 0.65rem;
}
.new-badge {
  display: inline-block; font-size: 0.75rem; font-weight: 800; color: #fff;
  background: var(--teal); border-radius: 999px; padding: 0.12rem 0.6rem;
  text-transform: uppercase; letter-spacing: 0.06em; vertical-align: middle;
}
.stars { color: var(--gold); letter-spacing: 0.05em; }
.no-rating { color: var(--muted); font-style: italic; }

/* Featured guides */
.featured-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; }
.guide-card { flex-direction: row; }
.guide-photo { flex: 0 0 42%; aspect-ratio: auto; min-height: 190px; }
.guide-photo img { height: 100%; }
.guide-body .top-pick { font-size: 0.93rem; color: var(--muted); margin: 0; }
.guide-body .top-pick strong { color: var(--ink); }
.guide-body p { margin: 0; }

/* How we rank steps */
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.25rem; }
.step {
  background: #fff; border: 1px solid var(--line); border-radius: var(--radius);
  padding: 1.4rem 1.3rem;
}
.step-num {
  display: inline-flex; align-items: center; justify-content: center;
  width: 44px; height: 44px; border-radius: 50%;
  background: var(--terra); color: #fff; font-family: var(--serif);
  font-size: 1.3rem; font-weight: 700; margin-bottom: 0.7rem;
}
.step h3 { margin: 0 0 0.4rem; font-size: 1.2rem; }
.step p { margin: 0; color: var(--muted); font-size: 0.98rem; }
.steps-cta { margin-top: 1.1rem; }

/* Latest guides */
.latest-list { list-style: none; margin: 0; padding: 0; columns: 2; column-gap: 2.5rem; }
.latest-list li { break-inside: avoid; padding: 0.45rem 0; border-bottom: 1px solid var(--line); }
.latest-list a { color: var(--ink); font-weight: 600; }
.latest-list a:hover { color: var(--terra); }
.latest-list .top-pick { display: block; font-size: 0.9rem; color: var(--muted); margin-top: 0.1rem; }

/* Searchable index */
.kw-index { list-style: none; margin: 0; padding: 0; columns: 2; column-gap: 2.5rem; }
.kw-index li { break-inside: avoid; padding: 0.35rem 0; }
.kw-index a { color: var(--ink); font-weight: 600; }
.kw-index a:hover { color: var(--terra); }
.no-results { color: var(--muted); font-style: italic; }

/* CTA band */
.cta-band {
  margin-top: 3.5rem; border-radius: var(--radius);
  background: linear-gradient(120deg, var(--terra-dark), var(--terra) 60%, #c96a2e);
  color: #fff; text-align: center; padding: 2.8rem 1.5rem;
}
.cta-band h2 { color: #fff; font-size: 2rem; margin: 0 0 0.5rem; }
.cta-band p { margin: 0 auto 1.4rem; max-width: 560px; opacity: 0.95; }
.btn {
  display: inline-block; background: #fff; color: var(--terra-dark);
  font-weight: 700; padding: 0.75rem 1.6rem; border-radius: 999px;
}
.btn:hover { text-decoration: none; background: var(--sand); }
.btn-teal { background: var(--teal); color: #fff; }
.btn-teal:hover { background: var(--teal-dark); }

/* Note boxes */
.note-box {
  background: #fff; border: 1px solid var(--line); border-left: 4px solid var(--terra);
  border-radius: 8px; padding: 1rem 1.2rem; margin: 2.5rem 0 0;
}
.note-box h2, .note-box h3 { margin-top: 0; font-size: 1.15rem; }
.note-box p { margin: 0.4rem 0; color: var(--muted); }
.note-box p:last-child { margin-bottom: 0; }

/* Page header (keyword and hub pages) */
.page-head { padding: 2.4rem 0 0.5rem; }
.crumbs { font-size: 0.9rem; color: var(--muted); margin-bottom: 0.6rem; }
.crumbs a { color: var(--muted); }
.page-head h1 { font-size: 2.2rem; line-height: 1.2; margin: 0 0 0.75rem; letter-spacing: -0.015em; }
.intro { font-size: 1.1rem; color: #4a3f33; max-width: 760px; }
.count-note { font-size: 0.95rem; color: var(--muted); }

/* Business cards */
.biz-list { display: flex; flex-direction: column; gap: 1.6rem; margin-top: 1.5rem; }
.biz {
  background: var(--card); border: 1px solid var(--line); border-radius: var(--radius);
  overflow: hidden; display: grid; grid-template-columns: 320px 1fr; align-items: start;
  box-shadow: 0 4px 16px rgba(42, 33, 26, 0.05);
}
.biz-photo { background: var(--sand-dark); width: 320px; height: 320px; overflow: hidden; }
.biz-photo img { width: 100%; height: 100%; object-fit: cover; display: block; }
.biz-photo .placeholder {
  height: 100%; min-height: 220px; display: flex; flex-direction: column;
  align-items: center; justify-content: center; gap: 0.4rem;
  background: linear-gradient(135deg, var(--sand-dark), #e8dcc8); color: var(--muted);
}
.biz-photo .placeholder .ph-initials {
  font-size: 2.4rem; font-weight: 800; color: var(--terra);
  border: 2px solid var(--terra); border-radius: 50%;
  width: 72px; height: 72px; display: flex; align-items: center; justify-content: center;
}
.biz-photo .placeholder small { font-size: 0.85rem; }
.biz-body { padding: 1.3rem 1.5rem 1.4rem; }
.biz-head { display: flex; gap: 0.7rem; align-items: baseline; flex-wrap: wrap; }
.rank-badge {
  flex: 0 0 auto; background: var(--terra); color: #fff; font-weight: 800;
  font-size: 0.95rem; border-radius: 8px; padding: 0.15rem 0.6rem;
}
.biz-head h2 { margin: 0; font-size: 1.4rem; }
.biz-rating { margin: 0.35rem 0 0.6rem; font-size: 0.98rem; }
.biz-rating .stars { font-size: 1.05rem; }
.biz-meta { list-style: none; margin: 0 0 0.7rem; padding: 0; font-size: 0.96rem; }
.biz-meta li { margin: 0.15rem 0; }
.biz-meta .label { color: var(--muted); font-weight: 600; }
.chips { display: flex; flex-wrap: wrap; gap: 0.35rem; margin: 0.5rem 0 0.8rem; padding: 0; list-style: none; }
.chips li {
  background: var(--sand); border: 1px solid var(--line); border-radius: 999px;
  padding: 0.15rem 0.7rem; font-size: 0.85rem; color: #4a3f33;
}
.why { margin: 0.6rem 0 0; font-size: 0.97rem; }
.why strong { color: var(--terra-dark); }
.reviews { margin: 0.9rem 0 0; border-top: 1px solid var(--line); padding-top: 0.8rem; }
.reviews h3 { font-size: 0.95rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); margin: 0 0 0.6rem; font-family: var(--sans); }
.reviews blockquote {
  margin: 0 0 0.6rem; padding: 0 0 0 0.8rem; border-left: 3px solid var(--terra);
  font-style: italic; color: #4a3f33;
}
.reviews blockquote footer { font-style: normal; font-size: 0.85rem; color: var(--muted); margin-top: 0.2rem; }
.reviews .reviewer-note { font-size: 0.95rem; color: #4a3f33; margin: 0 0 0.6rem; }
.reviews .reviewer-note .src { font-size: 0.85rem; color: var(--muted); }

/* Full per business article */
.biz-article { border-top: 1px solid var(--line); margin-top: 1rem; padding-top: 0.9rem; }
.biz-article .article-kicker {
  font-size: 0.8rem; font-weight: 800; letter-spacing: 0.1em; text-transform: uppercase;
  color: var(--teal); margin: 0 0 0.5rem;
}
.biz-article h3 { font-size: 1.08rem; margin: 1.1rem 0 0.3rem; color: var(--terra-dark); }
.biz-article p { margin: 0.45rem 0; font-size: 0.98rem; }
.biz-details { margin: 0.9rem 0 0.5rem; }
.biz-details h3 { font-size: 1.08rem; margin: 0 0 0.5rem; color: var(--terra-dark); }
.biz-details table { width: 100%; border-collapse: collapse; font-size: 0.95rem; }
.biz-details th, .biz-details td { text-align: left; padding: 0.45rem 0.65rem; border: 1px solid var(--line); vertical-align: top; }
.biz-details td { overflow-wrap: anywhere; }
.biz-details th { width: 9rem; background: var(--sand); color: var(--muted); font-weight: 600; }
@media (max-width: 600px) {
  .biz-details th { width: 7rem; }
}

/* More lists */
.more-lists { margin-top: 2.5rem; }
.more-lists ul { columns: 2; column-gap: 2rem; list-style: none; margin: 0; padding: 0; }
.more-lists li { break-inside: avoid; padding: 0.25rem 0; }

/* Prose pages (about, privacy, terms, how we rank) */
.prose h1 { font-size: 2.2rem; margin: 0 0 0.8rem; }
.prose h2 { font-size: 1.45rem; margin: 2rem 0 0.5rem; }
.prose p { margin: 0.6rem 0; }
.prose ul { margin: 0.6rem 0; padding-left: 1.3rem; }
.prose li { margin: 0.3rem 0; }
.prose .lede { font-size: 1.15rem; color: #4a3f33; }

/* Contact form */
.contact-form { background: #fff; border: 1px solid var(--line); border-radius: var(--radius); padding: 1.6rem; margin-top: 1.5rem; }
.contact-form label { display: block; font-weight: 700; font-size: 0.95rem; margin: 0 0 1rem; }
.contact-form input, .contact-form textarea {
  display: block; width: 100%; margin-top: 0.35rem; padding: 0.7rem 0.85rem;
  font-size: 1rem; font-family: var(--sans);
  border: 1px solid var(--line); border-radius: 10px; background: var(--cream);
}
.contact-form input:focus, .contact-form textarea:focus { outline: 2px solid var(--terra); outline-offset: 1px; background: #fff; }
.contact-form button {
  background: var(--terra); color: #fff; border: none; cursor: pointer;
  font-size: 1rem; font-weight: 700; padding: 0.75rem 1.6rem; border-radius: 999px;
}
.contact-form button:hover { background: var(--terra-dark); }
.form-note { font-size: 0.92rem; color: var(--muted); margin: 1rem 0 0; }
.form-success { display: none; background: #eef5ef; border: 1px solid #bcd8bf; border-radius: 10px; padding: 0.9rem 1.1rem; margin-top: 1rem; }

/* Footer */
footer.site-footer {
  background: var(--teal-dark); color: #cfe3de; margin-top: 3.5rem;
  padding: 2.5rem 1.25rem 2rem; font-size: 0.93rem;
}
.footer-inner { max-width: 1140px; margin: 0 auto; display: grid; grid-template-columns: 1.4fr 1fr 1fr; gap: 2rem; }
.footer-inner h3 { color: #fff; font-size: 1.05rem; margin: 0 0 0.6rem; font-family: var(--serif); }
.footer-inner p { margin: 0.3rem 0; }
.footer-inner ul { list-style: none; margin: 0; padding: 0; }
.footer-inner li { padding: 0.2rem 0; }
.footer-inner a { color: #cfe3de; }
.footer-inner a:hover { color: #fff; }
.footer-bottom {
  max-width: 1140px; margin: 2rem auto 0; padding-top: 1.2rem;
  border-top: 1px solid rgba(255,255,255,0.18);
  font-size: 0.85rem; color: #9dbfb6; text-align: center;
}
.footer-bottom a { color: #cfe3de; }

@media (max-width: 820px) {
  .hero h1 { font-size: 2.1rem; }
  .hero { padding: 3.5rem 1.25rem 3.5rem; }
  .stats { grid-template-columns: repeat(2, 1fr); row-gap: 1rem; }
  .stat:nth-child(3) { border-left: none; }
  .steps { grid-template-columns: 1fr; }
  .featured-grid { grid-template-columns: 1fr; }
  .guide-card { flex-direction: column; }
  .guide-photo { flex: none; aspect-ratio: 16 / 9; }
  .footer-inner { grid-template-columns: 1fr; }
  .latest-list, .kw-index, .more-lists ul { columns: 1; }
}
@media (max-width: 720px) {
  .page-head h1 { font-size: 1.7rem; }
  .biz { grid-template-columns: 1fr; }
  .biz-photo { width: 100%; height: auto; aspect-ratio: 1 / 1; }
  .biz-photo .placeholder { height: auto; min-height: 0; aspect-ratio: 1 / 1; }
  .nav-links { display: none; }
}
""".replace("__HERO_PHOTO__", HERO_PHOTO)

# ---------------------------------------------------------------- JS
JS = """// Homepage keyword filter for thebestalbuquerque.com
(function () {
  var input = document.getElementById('kw-search');
  var list = document.getElementById('kw-index');
  var empty = document.getElementById('kw-no-results');
  if (!input || !list) return;
  var items = list.querySelectorAll('li');
  input.addEventListener('input', function () {
    var q = input.value.trim().toLowerCase();
    var visible = 0;
    items.forEach(function (li) {
      var match = !q || li.textContent.toLowerCase().indexOf(q) !== -1;
      li.style.display = match ? '' : 'none';
      if (match) visible++;
    });
    if (empty) empty.style.display = visible ? 'none' : '';
  });
})();
"""

# ---------------------------------------------------------------- shared HTML
def nav():
    return """<header class="site-nav"><div class="nav-inner">
<a class="brand" href="/">The Best <span>Albuquerque</span></a>
<nav class="nav-links">
<a href="/categories/">Categories</a>
<a href="/how-we-rank/">How We Rank</a>
<a href="/about/">About</a>
<a href="/contact/">Contact</a>
</nav>
</div></header>"""

def cat_links():
    return "".join(
        f'<li><a href="/categories/{c["slug"]}/">{esc(c["name"])}</a></li>'
        for c in CATEGORIES
    )

FOOTER = f"""<footer class="site-footer">
<div class="footer-inner">
<div>
<h3>The Best Albuquerque</h3>
<p>Honest, review based rankings of the top 10 businesses in Albuquerque, New Mexico. Real ratings, real customer reviews, real photos. No paid placement, ever.</p>
<p>Questions or a business to suggest? Email us at <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></p>
</div>
<div>
<h3>Categories</h3>
<ul>{cat_links()}</ul>
</div>
<div>
<h3>About the site</h3>
<ul>
<li><a href="/about/">About</a></li>
<li><a href="/how-we-rank/">How We Rank</a></li>
<li><a href="/contact/">Contact</a></li>
<li><a href="/privacy-policy/">Privacy Policy</a></li>
<li><a href="/terms-of-service/">Terms of Service</a></li>
</ul>
</div>
</div>
<div class="footer-bottom">
<p>Made with care in Albuquerque, New Mexico. Data from Google, Yelp and other review sites. Last updated {UPDATED}.</p>
<p><a href="/">Home</a> &middot; <a href="/categories/">All categories</a> &middot; <a href="/#all-lists">All top 10 lists</a></p>
</div>
</footer>"""

METHODOLOGY = f"""<section class="note-box" aria-label="How we rank">
<h2>How we rank</h2>
<p>Rankings are based on real customer ratings and review volume from Google, Yelp and other review sites, along with the consistency of recent feedback. We never accept payment for placement.</p>
<p>Business details, hours and photos come from the businesses themselves and public listings. Ratings and review counts change over time. This page was last updated in {UPDATED}. <a href="/how-we-rank/">Read the full method</a></p>
</section>"""

def page_shell(title, description, slug_path, body_html, extra_head=""):
    canon = f"{DOMAIN}/{slug_path}" if slug_path else DOMAIN + "/"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canon}">
<link rel="stylesheet" href="/assets/style.css">
{extra_head}</head>
<body>
{nav()}
<main>
{body_html}
</main>
{FOOTER}
</body>
</html>
"""

# ---------------------------------------------------------------- JSON-LD schema
# Structured data for Google and LLM search: one ItemList per keyword page
# (each ranked business as a typed LocalBusiness with its real rating),
# plus WebSite/Organization on the homepage and About/Contact pages.
# Only facts present in the research data are emitted. Nothing is invented.

def json_ld(data) -> str:
    text = json.dumps(data, ensure_ascii=False, indent=2)
    text = text.replace("</", "<\\/")  # never let data close the script tag
    return f'<script type="application/ld+json">\n{text}\n</script>'

def biz_schema_type(keyword: str) -> str:
    kw = keyword.lower()
    if "dentist" in kw:
        return "Dentist"
    if any(w in kw for w in ("dermatologist", "cardiologist", "orthopedic",
                             "gynecologist", "podiatrist", "neurologist",
                             "audiologist")):
        return "Physician"
    if "chiropractor" in kw:
        return "Chiropractic"
    if "eye doctor" in kw:
        return "Optometric"
    if "dealership" in kw:
        return "AutoDealer"
    if "restaurant" in kw:
        return "Restaurant"
    if "hotel" in kw:
        return "Hotel"
    if "plumber" in kw:
        return "Plumber"
    if "florist" in kw:
        return "Florist"
    if "lawyer" in kw:
        return "Attorney"
    return "LocalBusiness"

ADDR_RE = re.compile(r"^(.*?),\s*([^,]+),\s*([A-Z]{2})\s+(\d{5}(?:-\d{4})?)\s*$")
ADDR_NO_ZIP_RE = re.compile(r"^(.*?),\s*([^,]+),\s*([A-Z]{2})\s*$")
ADDR_CITY_RE = re.compile(r"^([^,]+),\s*([A-Z]{2})\s*$")

def address_schema(addr: str):
    # drop a trailing parenthetical note like "(Lovelace Women's Hospital)"
    clean = re.sub(r"\s*\([^)]*\)\s*$", "", addr.strip())
    m = ADDR_RE.match(clean)
    if m:
        return {
            "@type": "PostalAddress",
            "streetAddress": m.group(1).strip(),
            "addressLocality": m.group(2).strip(),
            "addressRegion": m.group(3),
            "postalCode": m.group(4),
            "addressCountry": "US",
        }
    m = ADDR_NO_ZIP_RE.match(clean)
    if m:
        return {
            "@type": "PostalAddress",
            "streetAddress": m.group(1).strip(),
            "addressLocality": m.group(2).strip(),
            "addressRegion": m.group(3),
            "addressCountry": "US",
        }
    m = ADDR_CITY_RE.match(clean)
    if m:
        return {
            "@type": "PostalAddress",
            "addressLocality": m.group(1).strip(),
            "addressRegion": m.group(2),
            "addressCountry": "US",
        }
    return None  # not a real street address (e.g. "Telehealth only"), omit it

def business_schema(b, keyword: str, email=None):
    node = {
        "@type": biz_schema_type(keyword),
        "name": b.get("name"),
    }
    site = web_url(b.get("website"))
    if site:
        node["url"] = site
    if b.get("image_url"):
        node["image"] = b["image_url"]
    if b.get("phone"):
        node["telephone"] = b["phone"]
    if email:
        node["email"] = email
    if b.get("address"):
        parsed = address_schema(b["address"])
        if parsed:
            node["address"] = parsed
    if b.get("price_range"):
        node["priceRange"] = b["price_range"]
    rating = b.get("rating")
    rc = b.get("review_count")
    if rating is not None and rc is not None:
        node["aggregateRating"] = {
            "@type": "AggregateRating",
            "ratingValue": float(rating),
            "reviewCount": int(rc),
            "bestRating": 5,
        }
    return node

def keyword_schema(k):
    items = []
    for i, b in enumerate(k["businesses"], start=1):
        entry = {
            "@type": "ListItem",
            "position": i,
            "name": b.get("name"),
            "item": business_schema(b, k["keyword"],
                                    email_for(k["slug"], b.get("name"))),
        }
        site = web_url(b.get("website"))
        if site:
            entry["url"] = site
        items.append(entry)
    return {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": k["title"],
        "url": f"{DOMAIN}/{k['slug']}/",
        "numberOfItems": len(k["businesses"]),
        "itemListElement": items,
    }

def homepage_schema():
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "name": SITE_NAME,
                "url": f"{DOMAIN}/",
                "description": ("The Best Albuquerque ranks the top 10 businesses in "
                                "Albuquerque, NM in every category, real ratings, customer "
                                "reviews, addresses and photos."),
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": {
                        "@type": "EntryPoint",
                        "urlTemplate": f"{DOMAIN}/?q={{search_term_string}}",
                    },
                    "query-input": "required name=search_term_string",
                },
            },
            {
                "@type": "Organization",
                "name": SITE_NAME,
                "url": f"{DOMAIN}/",
                "email": CONTACT_EMAIL,
                "description": ("Independent local business rankings for Albuquerque, New "
                                "Mexico. Real ratings, real reviews, no paid placement."),
            },
        ],
    }

def about_schema():
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": SITE_NAME,
        "url": f"{DOMAIN}/",
        "email": CONTACT_EMAIL,
        "description": ("The Best Albuquerque is an independent local business review "
                        "directory for Albuquerque, New Mexico. It ranks the top 10 "
                        "businesses in each category from real customer ratings and "
                        "reviews. No business can pay to be ranked or to move up a list."),
    }

def contact_schema():
    return {
        "@context": "https://schema.org",
        "@type": "ContactPage",
        "name": f"Contact | {SITE_NAME}",
        "url": f"{DOMAIN}/contact/",
    }

# ---------------------------------------------------------------- business card
def details_table(b, kw_slug):
    """Business details table: Name, Number, Working Hours, Email, Address, Services.
    Missing values show as Not listed, never invented."""
    def row(label, value_html):
        return f'<tr><th scope="row">{label}</th><td>{value_html}</td></tr>'
    name = esc(b.get("name") or "Not listed")
    phone = b.get("phone")
    phone_html = (f'<a href="tel:{esc(tel_link(phone))}">{esc(phone)}</a>'
                  if phone else "Not listed")
    hours = esc(clean_dashes(b["hours"])) if b.get("hours") else "Not listed"
    email = email_for(kw_slug, b.get("name"))
    email_html = (f'<a href="mailto:{esc(email)}">{esc(email)}</a>'
                  if email else "Not listed")
    address = esc(clean_dashes(b["address"])) if b.get("address") else "Not listed"
    services = b.get("services") or []
    services_html = (esc(", ".join(clean_dashes(s) for s in services))
                     if services else "Not listed")
    rows = "".join([
        row("Name", name),
        row("Number", phone_html),
        row("Working Hours", hours),
        row("Email", email_html),
        row("Address", address),
        row("Services", services_html),
    ])
    return (f'<div class="biz-details"><h3>Business details</h3>'
            f'<table><tbody>{rows}</tbody></table></div>')

def biz_card(b, kw_slug):
    name = esc(b.get("name") or "Business name not listed")
    rank = b.get("rank")
    rating = b.get("rating")
    rc = b.get("review_count")
    img = b.get("image_url")
    if img:
        photo = (f'<div class="biz-photo"><img src="{esc(img)}" alt="Photo of {name}" '
                 f'loading="lazy" referrerpolicy="no-referrer"></div>')
    else:
        photo = (f'<div class="biz-photo"><div class="placeholder">'
                 f'<span class="ph-initials">{esc(initials(b.get("name") or "?"))}</span>'
                 f'<small>Photo not available</small></div></div>')
    meta = []
    if b.get("address"):
        meta.append(f'<li><span class="label">Address:</span> {esc(clean_dashes(b["address"]))}</li>')
    if b.get("phone"):
        meta.append(f'<li><span class="label">Phone:</span> '
                    f'<a href="tel:{esc(tel_link(b["phone"]))}">{esc(b["phone"])}</a></li>')
    if b.get("website"):
        meta.append(f'<li><span class="label">Website:</span> '
                    f'<a href="{esc(web_url(b["website"]))}" rel="nofollow noopener" target="_blank">'
                    f'Visit website</a></li>')
    if b.get("hours"):
        meta.append(f'<li><span class="label">Hours:</span> {esc(clean_dashes(b["hours"]))}</li>')
    if b.get("price_range"):
        meta.append(f'<li><span class="label">Price:</span> {esc(b["price_range"])}</li>')
    meta_html = f'<ul class="biz-meta">{"".join(meta)}</ul>' if meta else ""
    services = b.get("services") or []
    chips = (f'<ul class="chips">{"".join(f"<li>{esc(clean_dashes(s))}</li>" for s in services)}</ul>'
             if services else "")
    why = (f'<p class="why"><strong>Why it ranks:</strong> {esc(clean_dashes(b["why_it_ranks"]))}</p>'
           if b.get("why_it_ranks") else "")
    rev_html = ""
    reviews = b.get("reviews") or []
    if reviews:
        parts = ['<div class="reviews"><h3>Customer reviews</h3>']
        for r in reviews:
            text = esc(r.get("text") or "")
            src = esc(r.get("source") or "Review site")
            if not text:
                continue
            if r.get("summary"):
                text = esc(clean_dashes(r.get("text") or ""))
                parts.append(f'<p class="reviewer-note"><strong>What reviewers say:</strong> {text} '
                             f'<span class="src">, a summary of reviews on {src}</span></p>')
            else:
                parts.append(f'<blockquote>&ldquo;{text}&rdquo;'
                             f'<footer>via {src}</footer></blockquote>')
        parts.append("</div>")
        rev_html = "".join(parts)
    article_html = article_for(kw_slug, b.get("name"))
    details = details_table(b, kw_slug)
    article_block = ""
    if article_html:
        article_block = (f'<div class="biz-article">'
                         f'<p class="article-kicker">Our full write up</p>'
                         f'{details}'
                         f'{article_html}</div>')
    else:
        article_block = f'<div class="biz-article">{details}</div>'
    return f"""<article class="biz">
{photo}
<div class="biz-body">
<div class="biz-head"><span class="rank-badge">#{rank}</span><h2>{name}</h2></div>
<p class="biz-rating">{stars_html(rating, rc)}</p>
{meta_html}
{chips}
{why}
{rev_html}
{article_block}
</div>
</article>"""

# ---------------------------------------------------------------- keyword pages
def keyword_page(k):
    n = len(k["businesses"])
    title = k["title"]
    desc = (f"The top {n} {topic_phrase(k['keyword'])} in Albuquerque, NM, real ratings, customer "
            f"reviews, addresses, phone numbers and photos. Updated {UPDATED}.")
    if n < 10:
        count_note = (f'<p class="count-note">We found {n} businesses in this category with enough '
                      f'verified review data to rank, so this list shows the top {n}.</p>')
    else:
        count_note = ""
    intro = (f"We compared ratings, review volume and recent customer feedback from Google, Yelp "
             f"and other review sites to rank the top {n} {topic_phrase(k['keyword'])} in Albuquerque, New Mexico. "
             f"Each listing below includes the business's real rating, what customers actually say, "
             f"address, phone, website, hours and a real photo, plus a full write up of what they "
             f"offer and why they made the list.")
    cards = "\n".join(biz_card(b, k["slug"]) for b in k["businesses"])
    others = [o for o in keywords if o["slug"] != k["slug"]]
    more = "".join(
        f'<li><a href="/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in others
    )
    cat_crumb = (f'<a href="/categories/{k["category_slug"]}/">{esc(k["category"])}</a>'
                 if k["category_slug"] else f'<a href="/categories/">{esc(k["category"])}</a>')
    body = f"""<div class="wrap">
<div class="page-head">
<p class="crumbs"><a href="/">Home</a> &rsaquo; {cat_crumb} &rsaquo; {esc(title)}</p>
<h1>{esc(title)}</h1>
<p class="intro">{intro}</p>
{count_note}
</div>
<div class="biz-list">
{cards}
</div>
{METHODOLOGY}
<section class="more-lists"><h2>More top 10 lists in Albuquerque</h2>
<ul>{more}</ul></section>
</div>"""
    return page_shell(f"{title} | {SITE_NAME}", desc, f"{k['slug']}/", body,
                      extra_head=json_ld(keyword_schema(k)))

# ---------------------------------------------------------------- homepage
def category_card(cat):
    img, img_name = cat_photo(cat)
    n_lists = len(cat["keywords"])
    first_kw = by_slug.get(slugify(cat["keywords"][0])) if cat["keywords"] else None
    top_line = ""
    if first_kw:
        top = top_pick(first_kw)
        if top:
            top_line = (f'<p class="cat-meta">Top pick: <strong>{esc(top["name"])}</strong> '
                        f'{stars_html(top.get("rating"), top.get("review_count"))}</p>')
    photo_html = ""
    if img:
        photo_html = (f'<div class="cat-photo"><img src="{esc(img)}" '
                      f'alt="Photo of {esc(img_name)} in Albuquerque" loading="lazy" '
                      f'referrerpolicy="no-referrer"></div>')
    return f"""<article class="cat-card">
{photo_html}
<div class="cat-body">
<span class="count-badge">{n_lists} top 10 {'list' if n_lists == 1 else 'lists'}</span>
<h3><a href="/categories/{cat["slug"]}/">{esc(cat["name"])}</a></h3>
<p class="cat-tag">{esc(cat["tag"])}</p>
{top_line}
</div>
</article>"""

def guide_card(k):
    top = top_pick(k)
    img = top.get("image_url") if top else None
    top_line = ""
    if top:
        top_line = (f'<p class="top-pick">#1: <strong>{esc(top["name"])}</strong> '
                    f'{stars_html(top.get("rating"), top.get("review_count"))}</p>')
    photo_html = ""
    if img:
        photo_html = (f'<div class="guide-photo"><img src="{esc(img)}" '
                      f'alt="Photo of {esc(top["name"])}" loading="lazy" '
                      f'referrerpolicy="no-referrer"></div>')
    return f"""<article class="guide-card">
{photo_html}
<div class="guide-body">
<span class="count-badge">Top {len(k["businesses"])}</span>
<h3><a href="/{k["slug"]}/">{esc(k["title"])}</a></h3>
{top_line}
<p><a href="/{k["slug"]}/">Read the full top 10 &rsaquo;</a></p>
</div>
</article>"""

def homepage():
    cat_cards = "".join(category_card(c) for c in CATEGORIES)
    featured = "".join(guide_card(by_slug[slugify(kw)]) for kw in FEATURED_KEYWORDS
                       if slugify(kw) in by_slug)
    latest_items = ""
    for kw in LATEST_KEYWORDS:
        k = by_slug.get(slugify(kw))
        if not k:
            continue
        top = top_pick(k)
        top_line = ""
        if top:
            top_line = (f'<span class="top-pick">#1: {esc(top["name"])} '
                        f'{stars_html(top.get("rating"), top.get("review_count"))}</span>')
        latest_items += (f'<li><span class="new-badge">New</span> '
                         f'<a href="/{k["slug"]}/">{esc(k["title"])}</a>{top_line}</li>')
    index_items = "".join(
        f'<li><a href="/{k["slug"]}/">{esc(k["title"])}</a> '
        f'<span class="count-badge">Top {len(k["businesses"])}</span></li>'
        for k in keywords
    )
    body = f"""<section class="hero">
<h1>The best of Albuquerque, found the honest way</h1>
<p class="lede">We read thousands of real customer reviews and rank the top 10 businesses in every category, from dentists to taco spots. No ads. No paid spots. No shortcuts.</p>
<div class="search-box">
<label for="kw-search" class="sr-only" style="position:absolute;left:-9999px">Search lists</label>
<input type="search" id="kw-search" placeholder="Search, try &lsquo;dentist&rsquo;, &lsquo;plumber&rsquo;, &lsquo;restaurants&rsquo;&hellip;" autocomplete="off">
<p class="search-hint">{len(keywords)} top 10 lists, {TOTAL_BUSINESSES} businesses reviewed</p>
</div>
</section>
<div class="stats-band"><div class="stats">
<div class="stat"><strong>{len(keywords)}</strong><span>top 10 lists live</span></div>
<div class="stat"><strong>{TOTAL_BUSINESSES}</strong><span>businesses reviewed</span></div>
<div class="stat"><strong>100%</strong><span>independent, no paid spots</span></div>
<div class="stat"><strong>Nov 2026</strong><span>last updated</span></div>
</div></div>
<div class="wrap">
<section class="section" id="categories">
<p class="eyebrow">Browse by category</p>
<h2>What are you looking for?</h2>
<p class="section-sub">Every list is ranked from real ratings and real customer reviews. Pick a category and start with the top 10.</p>
<div class="grid">{cat_cards}</div>
</section>
<section class="section" id="featured">
<p class="eyebrow">Featured guides</p>
<h2>Most read this week</h2>
<p class="section-sub">The lists Albuquerque locals open first, with full write ups on every business.</p>
<div class="featured-grid">{featured}</div>
</section>
<section class="section" id="how-we-rank">
<p class="eyebrow">How we rank</p>
<h2>Three steps, no shortcuts</h2>
<p class="section-sub">Here is the whole method, in plain words. <a href="/how-we-rank/">Read the full method</a></p>
<div class="steps">
<div class="step"><span class="step-num">1</span><h3>We check the numbers</h3><p>We look at real ratings and review counts on Google, Yelp and other review sites. A place needs real customers behind it, not just a pretty website.</p></div>
<div class="step"><span class="step-num">2</span><h3>We read what people actually wrote</h3><p>Star counts only tell part of the story, so we read the reviews. We look for the same praise and the same complaints coming up again and again.</p></div>
<div class="step"><span class="step-num">3</span><h3>We rank, and no one can pay to move up</h3><p>The order comes from the data. Businesses cannot pay for a better spot, and we say so plainly when a list is short because the data is thin.</p></div>
</div>
</section>
<section class="section" id="latest">
<p class="eyebrow">Fresh off the list</p>
<h2>Latest guides</h2>
<p class="section-sub">New top 10 lists, researched and published this month.</p>
<ul class="latest-list">{latest_items}</ul>
</section>
<section class="section" id="all-lists">
<p class="eyebrow">Every list on the site</p>
<h2>All top 10 lists</h2>
<p class="section-sub">Search every ranking, or scroll the full list.</p>
<ul class="kw-index" id="kw-index">{index_items}</ul>
<p class="no-results" id="kw-no-results" style="display:none">No lists match that search yet. Try another keyword.</p>
</section>
<section class="cta-band">
<h2>Looking for something specific?</h2>
<p>Search the full list of top 10 rankings, or browse by category to find the best rated businesses near you.</p>
<p><a class="btn" href="/categories/">Browse all categories</a></p>
</section>
</div>
<script src="/assets/search.js" defer></script>"""
    return page_shell(
        f"{SITE_NAME} | Top 10 Businesses in Albuquerque, NM",
        "The Best Albuquerque ranks the top 10 businesses in Albuquerque, NM in every category, "
        "real ratings, customer reviews, addresses and photos. Updated November 2026.",
        "",
        body,
        extra_head=json_ld(homepage_schema()),
    )

# ---------------------------------------------------------------- category hubs
def category_hub_page(cat):
    cards = []
    for kw in cat["keywords"]:
        k = by_slug.get(slugify(kw))
        if not k:
            continue
        top = top_pick(k)
        img = top.get("image_url") if top else None
        photo_html = ""
        if img:
            photo_html = (f'<div class="cat-photo"><img src="{esc(img)}" '
                          f'alt="Photo of {esc(top["name"])}" loading="lazy" '
                          f'referrerpolicy="no-referrer"></div>')
        top_line = ""
        if top:
            top_line = (f'<p class="cat-meta">Top pick: <strong>{esc(top["name"])}</strong> '
                        f'{stars_html(top.get("rating"), top.get("review_count"))}</p>')
        cards.append(f"""<article class="cat-card">
{photo_html}
<div class="cat-body">
<span class="count-badge">Top {len(k["businesses"])}</span>
<h3><a href="/{k["slug"]}/">{esc(k["title"])}</a></h3>
{top_line}
<p class="cat-meta"><a href="/{k["slug"]}/">Read the full top 10 &rsaquo;</a></p>
</div>
</article>""")
    other_cats = "".join(
        f'<li><a href="/categories/{c["slug"]}/">{esc(c["name"])}</a></li>'
        for c in CATEGORIES if c["slug"] != cat["slug"]
    )
    body = f"""<div class="wrap">
<div class="page-head">
<p class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/categories/">Categories</a> &rsaquo; {esc(cat["name"])}</p>
<h1>{esc(cat["name"])}</h1>
<p class="intro">{esc(cat["desc"])}</p>
</div>
<div class="grid" style="margin-top:1.5rem">{"".join(cards)}</div>
<section class="more-lists"><h2>Browse other categories</h2>
<ul>{other_cats}</ul></section>
</div>"""
    desc = (f"Top 10 {cat['name'].lower()} in Albuquerque, NM, ranked by real customer "
            f"reviews. Updated {UPDATED}.")
    return page_shell(f"{cat['name']} in Albuquerque | {SITE_NAME}", desc,
                      f"categories/{cat['slug']}/", body)

def categories_index_page():
    cards = "".join(category_card(c) for c in CATEGORIES)
    body = f"""<div class="wrap">
<div class="page-head">
<p class="crumbs"><a href="/">Home</a> &rsaquo; Categories</p>
<h1>Browse by category</h1>
<p class="intro">Every ranking on the site, grouped by category. Each list shows the top 10 businesses, ranked by real ratings and real customer reviews.</p>
</div>
<div class="grid" style="margin-top:1.5rem">{cards}</div>
</div>"""
    return page_shell(f"Categories | {SITE_NAME}",
                      "Browse all top 10 business rankings in Albuquerque, NM by category.",
                      "categories/", body)

# ---------------------------------------------------------------- essential pages
CONTACT_SCRIPT = """<script>
function sendContact(e) {
  e.preventDefault();
  var f = document.getElementById('contact-form');
  var name = f.elements['name'].value.trim();
  var email = f.elements['email'].value.trim();
  var subject = f.elements['subject'].value.trim();
  var message = f.elements['message'].value.trim();
  var body = 'Name: ' + name + '\\nEmail: ' + email + '\\n\\n' + message;
  window.location.href = 'mailto:meetdjhammu@gmail.com?subject='
    + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  document.getElementById('form-success').style.display = 'block';
  return false;
}
</script>"""

def about_page():
    body = """<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; About</p>
<h1>About The Best Albuquerque</h1>
<p class="lede">We started this site with a simple idea. Albuquerque has a lot of great local businesses, and finding the best one should not take hours of scrolling through mixed reviews and sponsored results.</p>
<h2>What we do</h2>
<p>We research local businesses across Albuquerque and rank the top 10 in each category, from dentists and plumbers to restaurants and car dealerships. Every ranking is built from real customer ratings and real reviews on Google, Yelp and other review sites. Every business on a list gets a full write up: what services they offer, why you should consider them, and why they made the list.</p>
<h2>Why we built it</h2>
<p>When you search for a dentist or a plumber, you mostly get ads, or lists that read like they were written by a machine. We wanted something better: a site that feels like a neighbor who already did the homework. Someone who read the reviews, checked the ratings, and can tell you plainly who is worth calling first.</p>
<h2>How we stay independent</h2>
<p>No business can pay to be ranked, and no business can pay to move up a list. The order comes from the data. If a list is short, we say so, and we say why. We would rather show you five solid, verified businesses than pad a list to ten with names we cannot stand behind.</p>
<h2>Who this is for</h2>
<p>Anyone who lives in Albuquerque, or is visiting, and wants a straight answer to a simple question: who is actually the best at this? If this site saves you one bad appointment or one disappointing dinner, it did its job.</p>
<h2>Get in touch</h2>
<p>Found a great business we missed? Spotted something wrong on a page? <a href="/contact/">Send us a message</a>. We read everything.</p>
</div></div>"""
    return page_shell(f"About | {SITE_NAME}",
                      "What The Best Albuquerque is, why it exists, and how it ranks the top 10 businesses in Albuquerque, NM.",
                      "about/", body, extra_head=json_ld(about_schema()))

def contact_page():
    body = f"""<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; Contact</p>
<h1>Contact Us</h1>
<p class="lede">Questions, corrections, or a business you think belongs on a list? We would love to hear from you.</p>
<p>You can email us directly at <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>, or use the form below. The form opens your own email app with the message addressed to us, so nothing you write is stored on this site.</p>
<form class="contact-form" id="contact-form" onsubmit="return sendContact(event)">
<label>Your name
<input type="text" name="name" required autocomplete="name"></label>
<label>Your email
<input type="email" name="email" required autocomplete="email"></label>
<label>Subject
<input type="text" name="subject" required></label>
<label>Message
<textarea name="message" rows="6" required></textarea></label>
<button type="submit">Send email</button>
<p class="form-note">This opens your email app with the message addressed to {CONTACT_EMAIL}. If your email app does not open, just send an email to that address directly.</p>
<p class="form-success" id="form-success">Your email app should have opened with the message ready to send. Thanks for writing to us.</p>
</form>
</div></div>"""
    return page_shell(f"Contact | {SITE_NAME}",
                      "Contact The Best Albuquerque. Send a question, a correction, or suggest a business for a top 10 list.",
                      "contact/", body,
                      extra_head=CONTACT_SCRIPT + "\n" + json_ld(contact_schema()))

def privacy_page():
    body = """<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; Privacy Policy</p>
<h1>Privacy Policy</h1>
<p class="lede">This site is a simple static website. We collect very little, and this page explains what that is.</p>
<h2>What we collect</h2>
<p>We do not run user accounts, and we do not ask you to sign in. The site itself does not set tracking cookies and does not collect your name, address, or browsing history. If you use the contact form, your email app sends us a message, and the only information we receive is what you choose to write in it.</p>
<h2>Photos and business information</h2>
<p>Business names, addresses, phone numbers, hours, ratings, reviews and photos on this site come from public listings and the businesses themselves. Photos are hosted by the businesses or by the review sites and platforms they were published on, and they load directly from those sources when you open a page.</p>
<h2>Links to other sites</h2>
<p>Our pages link out to business websites, Google, Yelp and other review sites. Those sites have their own privacy policies, and we are not responsible for how they handle your information once you leave our site.</p>
<h2>Changes to this policy</h2>
<p>If this policy changes, we will update this page and the date below.</p>
<p>Last updated: November 2026. Questions? Email us at <a href="mailto:meetdjhammu@gmail.com">meetdjhammu@gmail.com</a>.</p>
</div></div>"""
    return page_shell(f"Privacy Policy | {SITE_NAME}",
                      "Privacy policy for The Best Albuquerque. What information this site collects and how it is used.",
                      "privacy-policy/", body)

def terms_page():
    body = """<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; Terms of Service</p>
<h1>Terms of Service</h1>
<p class="lede">Plain words first: this site shares research to help you choose local businesses. It is not a promise that any business is right for you.</p>
<h2>Using this site</h2>
<p>You are welcome to read, share and link to our pages. Please do not copy large parts of the site and present them as your own work, and do not use the site in a way that breaks the law or harms other people.</p>
<h2>Accuracy</h2>
<p>We work hard to keep ratings, review counts, addresses, phone numbers, hours and photos accurate, and we refresh our lists regularly. But businesses change hours, move, close, and collect new reviews every day. We cannot guarantee that every detail is current at the moment you read it, so please confirm the details that matter with the business before you go.</p>
<h2>Reviews and ratings</h2>
<p>Ratings and review quotes on this site come from Google, Yelp and other public review sites, and we name the source wherever we can. Reviews are the opinions of the customers who wrote them, not ours.</p>
<h2>No paid placement</h2>
<p>No business can pay to appear on a list or to move up a ranking. If a business ever offers payment for placement, we turn it down.</p>
<h2>Links to other sites</h2>
<p>Pages on this site link to business websites and review platforms. We do not control those sites and are not responsible for their content, prices, or services.</p>
<h2>Changes</h2>
<p>We may update these terms from time to time. The date below shows the latest version.</p>
<p>Last updated: November 2026. Questions? Email us at <a href="mailto:meetdjhammu@gmail.com">meetdjhammu@gmail.com</a>.</p>
</div></div>"""
    return page_shell(f"Terms of Service | {SITE_NAME}",
                      "Terms of service for The Best Albuquerque.",
                      "terms-of-service/", body)

def how_we_rank_page():
    body = """<div class="wrap-narrow"><div class="page-head prose">
<p class="crumbs"><a href="/">Home</a> &rsaquo; How We Rank</p>
<h1>How We Rank</h1>
<p class="lede">Every top 10 list on this site is built the same way: real ratings, real reviews, and no paid placement. Here is the full method, in plain words.</p>
<h2>Step 1: We check the numbers</h2>
<p>We start with ratings and review volume from Google, Yelp and other public review sites. A business needs real customers behind it. A perfect score from three reviews does not beat a 4.8 from two thousand reviews, and we say so when a small review count is doing the heavy lifting.</p>
<h2>Step 2: We read what people actually wrote</h2>
<p>Star counts only tell part of the story, so we read the reviews. We look for the same praise and the same complaints coming up again and again. When we quote a customer, we name the source. When no direct quote was available, we say clearly that the note is a summary of what reviewers say, not a quote.</p>
<h2>Step 3: We rank, and no one can pay to move up</h2>
<p>The order comes from the data: rating, review volume, and how consistent the recent feedback is. Businesses cannot pay for a better spot. There are no sponsored positions on any list, and no business gets a heads up before a list goes live.</p>
<h2>When a list is short</h2>
<p>Sometimes a category only has a few businesses with enough verified review data to rank honestly. When that happens, we publish a shorter list and say so on the page, instead of padding it with businesses we cannot stand behind.</p>
<h2>Photos</h2>
<p>Every business gets one real photo, from the business itself, a public listing, or a real customer photo. If we cannot verify a photo belongs to that business, we leave the photo out rather than use a stock image or a photo of the wrong place.</p>
<h2>How often we update</h2>
<p>Lists are refreshed regularly, because ratings and review counts move. Each page shows when it was last updated. If you spot a closed business, a wrong address, or a rating that has moved a lot, <a href="/contact/">tell us</a> and we will check it.</p>
</div></div>"""
    return page_shell(f"How We Rank | {SITE_NAME}",
                      "How The Best Albuquerque ranks the top 10 businesses in each category: real ratings, real reviews, no paid placement.",
                      "how-we-rank/", body)

# ---------------------------------------------------------------- write
def write_page(rel_path, html_text):
    dest = OUT / rel_path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html_text, encoding="utf-8")

def main():
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    (OUT / "assets" / "style.css").write_text(CSS, encoding="utf-8")
    (OUT / "assets" / "search.js").write_text(JS, encoding="utf-8")
    write_page("index.html", homepage())
    for k in keywords:
        write_page(f"{k['slug']}/index.html", keyword_page(k))
    for cat in CATEGORIES:
        write_page(f"categories/{cat['slug']}/index.html", category_hub_page(cat))
    write_page("categories/index.html", categories_index_page())
    write_page("about/index.html", about_page())
    write_page("contact/index.html", contact_page())
    write_page("privacy-policy/index.html", privacy_page())
    write_page("terms-of-service/index.html", terms_page())
    write_page("how-we-rank/index.html", how_we_rank_page())
    n_articles = sum(len(v) for v in article_by_slug.values())
    print(f"Wrote {len(keywords)} keyword pages, {len(CATEGORIES)} category hubs, "
          f"5 essential pages, homepage")
    print(f"Total businesses: {TOTAL_BUSINESSES}, articles attached: {n_articles}")
    for k in keywords:
        n_art = sum(1 for b in k["businesses"] if article_for(k["slug"], b.get("name")))
        print(f"  /{k['slug']}/ : {len(k['businesses'])} businesses, {n_art} with articles")

if __name__ == "__main__":
    main()
