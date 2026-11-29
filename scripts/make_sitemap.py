#!/usr/bin/env python3
"""Generate sitemap.xml and robots.txt for thebestalbuquerque.com.

Reads every index.html under public/ and writes:
  public/sitemap.xml  - one <url> per page, absolute canonical URLs on
                        https://thebestalbuquerque.com, with lastmod from
                        the file mtime, changefreq and priority by page type.
  public/robots.txt   - allows all crawling and points to the sitemap.

Google sitemap rules followed: absolute URLs only, valid XML, lastmod in
YYYY-MM-DD, sitemap listed in robots.txt, every URL is a canonical page
the site actually serves. Run after `python3 scripts/build.py` because
the build regenerates public/.

Usage: python3 scripts/make_sitemap.py
"""
import datetime
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
DOMAIN = "https://thebestalbuquerque.com"

# (path prefix, changefreq, priority) — first match wins.
RULES = [
    ("best-", "weekly", "0.8"),              # keyword pages
    ("categories/", "weekly", "0.7"),         # category hubs
    ("categories", "weekly", "0.7"),          # categories index
    ("about", "monthly", "0.5"),
    ("contact", "monthly", "0.5"),
    ("privacy-policy", "monthly", "0.5"),
    ("terms-of-service", "monthly", "0.5"),
    ("how-we-rank", "monthly", "0.5"),
]


def rule_for(rel_path: str):
    if rel_path == "":
        return "daily", "1.0"                 # homepage
    for prefix, freq, prio in RULES:
        if rel_path.startswith(prefix):
            return freq, prio
    return "monthly", "0.5"


def main() -> int:
    pages = []
    for index in sorted(PUBLIC.rglob("index.html")):
        rel = index.relative_to(PUBLIC)
        # Directory "best-x/index.html" -> URL path "best-x/".
        url_path = str(rel.parent).replace("\\", "/")
        if url_path == ".":
            url_path = ""
        else:
            url_path += "/"
        freq, prio = rule_for(url_path)
        lastmod = datetime.datetime.fromtimestamp(
            index.stat().st_mtime, datetime.timezone.utc
        ).date().isoformat()
        pages.append((f"{DOMAIN}/{url_path}", lastmod, freq, prio))

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, lastmod, freq, prio in pages:
        lines.append("  <url>")
        lines.append(f"    <loc>{html.escape(loc)}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append(f"    <changefreq>{freq}</changefreq>")
        lines.append(f"    <priority>{prio}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    (PUBLIC / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    robots = (
        "User-agent: *\n"
        "Allow: /\n"
        f"Sitemap: {DOMAIN}/sitemap.xml\n"
    )
    (PUBLIC / "robots.txt").write_text(robots, encoding="utf-8")

    print(f"Wrote sitemap.xml with {len(pages)} URLs and robots.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
