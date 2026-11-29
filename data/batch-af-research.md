# Batch AF research — Best Asian Massage + Best Affordable Apartments in Albuquerque

Prepared 2026-11-29 (research stage, not yet built into batch-af.json).
Two keywords, one batch — the first pages in two new categories.

- Keyword 1: `best asian massage albuquerque`
  Slug: `best-asian-massage-albuquerque`
  Category: Beauty and Wellness (61 queued, 0 done)
- Keyword 2: `best affordable apartments in albuquerque`
  Slug: `best-affordable-apartments-in-albuquerque`
  Category: Real Estate (14 queued, 0 done)

Queue status: both `queued` in data/publish-queue.json, first in their
category. No batch-af.json, articles-batch-af.json or
emails-batch-af.json exists yet. Site is at 57 pages / 754 queued
(summary in publish-queue.json). Batch AE (acupuncture + allergists)
is live.

Why now: the user asked 2026-11-29 07:23 UTC to publish articles in
Beauty and Wellness and Real Estate. Verified live 2026-11-29 07:33 UTC
(https://thebestalbuquerque.com/): the redesigned homepage shows 9
category cards and both categories still say "Coming soon". These two
pages fill them. Doctors and Health correctly shows 47 lists on the
live homepage, consistent with 45 done + the 2 AE pages.

Method (same as earlier batches): rank by score = rating x log10(review
count + 1), one consistent review source — Google, as on the live pages
("using public reviews from Google"). Providers with no Google rating
are listed last as "No rating yet".

## WARNING — do not use places-backend or snippet ratings for this batch

On batch AD the places backend returned JumpStart 4.9/33, but the
published page (live Google pull) shows 4.5/8. Pull every rating +
review count live from Google Maps at build time, and record the pull
date. Snippet/aggregator figures below are leads only.

## Page 1 — Best Asian Massage in Albuquerque

Scope: studios offering Asian massage styles (Chinese, Thai, shiatsu,
foot reflexology, Asian spa). Generic Western massage studios are NOT
in scope, even if they appear in "massage Albuquerque" results — they
belong on the separate queued pages (best couples massage, best deep
tissue massage, best day spa).

KEY FINDING: the verifiable pool is genuinely small — 9 distinct
businesses, not 15. Do not pad it with generic massage studios. LASIK
(9) / neurosurgeon (7) precedent applies: publish the verified count
and say so.

| Business | Address | Phone | Hours (as listed) | Google rating |
|---|---|---|---|---|
| Asian Spa | 4208 Central Ave SE, Albuquerque, NM | (505) 322-4182 | Daily 8:30 AM-11:30 PM | unknown — pull live |
| Chinese Healing Massage | 3214 San Mateo Blvd NE, Albuquerque, NM 87110 | (505) 884-1155 | unknown | 4.1 (75) — aggregator figure (salondiscover), re-verify live |
| Chinese Healing Massage (2nd location) | 6001 San Mateo Blvd NE, Albuquerque, NM | (505) 884-0830 | Daily 9:00 AM-9:00 PM | unknown — pull live; verify it is the same business as the 3214 address, not a copycat |
| Chinese Massage | 1515 Eubank Blvd NE, Albuquerque, NM 87112 | unknown — pull live | unknown | unknown — pull live; reviews are mixed ($60/hr per a Nov 2023 review; one review reports an unwanted advance — handle honestly in the write-up, do not hide it, do not repeat graphic detail) |
| Chinese Massage | 1301 San Pedro Dr NE, Albuquerque, NM | (505) 485-2994 | Daily 9:30 AM-10:00 PM | unknown — pull live |
| X I U Massage | 2400 Juan Tabo Blvd NE Ste C, Albuquerque, NM 87112 | unknown — pull live | unknown | 3.7 (7) — as shown on its Google business page, re-verify live. Describes itself as "Authentic Chinese massage" |
| New Sunshine Health Spa | 2923 San Mateo Blvd NE, Albuquerque, NM 87110 | (505) 913-1253 | Mon-Sat 9:00 AM-9:00 PM; Sun 10:00 AM-8:00 PM | unknown — pull live; price level inexpensive |
| Zen Foot Spa & Massage | 3214 San Mateo Blvd NE, Albuquerque, NM | (505) 884-1155 | Daily 9:00 AM-9:00 PM | unknown — pull live; SAME address + phone as Chinese Healing Massage 3214 — verify whether it is the same storefront under a second name and list it ONCE if so |
| Panda Spa Massage | 4011 Carlisle Blvd NE Ste C, Albuquerque, NM | (505) 730-0005 | Daily 9:00 AM-9:00 PM | unknown — pull live; describes itself as "The best kept secret of Albuquerque" |

Websites where known: asianmassagespa.xyz (Asian Spa — thin-looking
domain, verify the site loads and is the real business site before
linking), newsunshinehealthspa.com, pandamassage4011.wixsite.com,
nbgad2022.wixsite.com/chinese-healing-6001,
nbgad2022.wixsite.com/zen-foot-spa-3214,
chinese-healing-massage.business.site (3214 San Mateo).

Borderline — verify before including:
- Blue Roof Massage, 3513 Carlisle Blvd NE, (505) 800-1419, daily
  8:00 AM-midnight. Hours match the Asian-spa pattern but nothing in
  the listing says Asian massage. Include only if verified; otherwise
  leave out.

Excluded (do not list on this page):
- The Spa Room — the Yelp result is for San Leandro, CA, not
  Albuquerque. Trap result.
- The Remedy Day Spa, 113 Vassar Dr SE — generic day spa (facials,
  soaks, yoga), not Asian massage. Belongs on a future day-spa page.
- The Attitude Adjustment, Virtue Vitality Massage, Combined
  Therapeutics Wellness Clinic, Reflexology by Kevin Kunz, Restorative
  Wellness NM — generic Western massage / reflexology, not Asian-style.
- Dr. Li Li / acupuncture studios — acupuncture page already live;
  do not re-list acupuncturists as massage.

## Page 2 — Best Affordable Apartments in Albuquerque

Scope: named apartment COMMUNITIES (not single-unit rentals). Two
kinds qualify, and the page must keep them distinct in the key-facts
and write-ups: (a) income-restricted / subsidized communities
(income-based rent, vouchers accepted, waitlists), and (b) market-rate
communities whose starting rent is under ~$1,000. Do NOT merge the
separate queued keywords (best apartments albuquerque, best cheap
apartments in albuquerque, best luxury apartments) into this page.

Rents change fast — every rent below is "as listed" on the date noted
and MUST be re-verified at build time (property site or listing).
Context for the intro: HUD 2026 Fair Market Rent for Albuquerque is
$1,009 (studio) / $1,185 (1-bed) / $1,464 (2-bed); $23.14/hour is the
wage needed for a modest 2-bed (affordablehousingonline.com).

| Community | Address | Rent / basis (as listed) | Notes |
|---|---|---|---|
| Desert Willow Apartments | 8901 Jefferson St NE, 87113 | income-restricted | Short wait; accessible |
| Mountain View I Apartments | 2323 Kathryn Ave SE, 87106 | subsidized | Accessible |
| Sunport Apartments | 1301 Wellesley Dr NE, 87106 | income-restricted | — |
| Sunny Acres Apartments | 2821 Mountain Rd NW, 87104 | subsidized | Short wait; accessible |
| Copper Terrace | 12801 Copper Ave NE, 87123 | income-restricted | 1-4 bed |
| The Imperial Building / Imperial Apartments | 205 Silver Ave SW, 87102 | $545-995/mo | Studio-2 bed; accepts vouchers |
| Westpark Apartments | 9251 Eagle Ranch Rd NW, 87114 | $707-1200/mo | 1-3 bed |
| La Cantera Apartment | 3600 Old Airport Rd NW, 87114 | $840/mo | 2 bed |
| Canon De Arrowhead | 1700 Market St NW, 87120 | $711-979/mo | 1-3 bed |
| Generations at West Mesa | 5715 Avalon Rd NW, 87105 | $578-840/mo | 1-3 bed |
| Casitas de Colores | 215 Lead Ave SW, 87102 | income-based | Studio-3 bed; accepts vouchers; short wait |
| Casa Feliz Apartments | 443 Espanola St SE, 87108 | $641-670/mo | Studio-3 bed |
| Nuevo Atrisco | 201 Unser Blvd NW, 87121 | income-restricted | Studio-3 bed; short wait; accessible |
| Cuatro Apartments | 1319 4th St, 87102 | income-restricted | Studio-2 bed; accepts vouchers; short wait |
| Valle De Atrisco Apartments | 9901 Ceja Vista Rd SW, 87121 | $737-1019/mo | 1-3 bed |
| Solar Villas | 1135 Texas St NE, 87110 | income-restricted | 1 bed; short wait; accepts vouchers |
| The Arbors | 4501 Shepard Rd NE, 87110 | $475-715/mo | Studio-2 bed; pool; on-site management |
| The Courtyards | 6001 Topke Pl NE, 87109 | $580-970/mo | 1-3 bed; pool, fitness center |
| Amherst | 1111 Amherst Dr SE, 87106 | $695-745/mo | 1 bed |
| The Four01 | 401 Espanola St SE, 87108 | $695-725/mo | 1 bed |
| Home @ Valencia | 5500 Eastern Ave SE, 87108 | $695-700/mo | 1 bed |
| Canyon Crest | 7303 Montgomery Blvd NE, 87109 | $723-1140/mo | Studio-3 bed; note the top end is above $1,000 — starting rent qualifies, say so |
| Juniper Flats | 25 Hotel Cir NE, 87123 | from $660/mo | Studio-1 bed; pet-friendly; fitness center, coworking |
| Eagle Point Apartments | 4401 Morris St NE, 87111 | from $862/mo | Studio-2 bed |
| Mission Hill Apartments | 10000 Menaul Blvd NE, 87112 | from $975/mo | 1-2 bed; 17 acres, park-like setting |

Excluded: single-unit Zumper/Homes.com rentals (street addresses with
one unit for rent, e.g. 2426 Garfield Ave SE, 317 Adams St SE) — those
are not communities and their availability turns over in days. Also
exclude senior-only / disability-only communities from the main top 10
unless clearly labelled as such (Mesa Hills, Ahepa 501, Gene Gilbert
Manor, Edward Romero Terrace are senior/disabled-restricted — usable
only with that label, not as general affordable picks).

## Open items for the build step (main agent)

1. Pull live Google rating + review count for every candidate on both
   pages, rank by rating x log10(count+1), keep the top 10 per page.
   Re-verify the three snippet/aggregator ratings above live — do not
   trust snippets. Record the pull date.
2. Asian massage: if fewer than 10 verify with real Google ratings,
   publish the verified count and say so (LASIK/neurosurgeon
   precedent); do not pad with generic massage studios. Resolve the
   Chinese Healing / Zen Foot duplicate (same address + phone) and the
   two Chinese Healing locations before listing.
3. Apartments: re-verify every starting rent and the income-restriction
   / voucher / waitlist status at build time; rents in this dossier are
   as-listed snapshots, not current prices. Verify each is a named
   community. Keep rent basis (income-based vs market starting rent)
   visible in key-facts / Best-for tags — ranking by Google score
   alone would hide the affordability dimension.
4. Real review quotes per business (Google, 1-2 each), 80-120 word
   write-ups with one honest drawback, services/amenities (massage
   styles; beds, rent range, voucher/waitlist status for apartments).
5. Emails (emails-batch-af.json): find a real contact email per
   business, null where none is published. Do not guess addresses.
   Many apartment communities list only a property manager / leasing
   office — use that published contact or null.
6. Photos: one real photo per business (own site / Google listing).
   No-crop rule applies automatically via build.py (biz-photo--full).
7. Then: build batch-af.json + articles-batch-af.json, rebuild, upload
   new photos to R2 (keys are in chat history from 2026-11-29 and work
   — do not ask the user for them again), push, verify both live pages
   + homepage categories no longer "Coming soon" + sitemap.

## Sources (checked 2026-11-29)

- browser.search "best Asian massage Albuquerque NM", "Asian massage
  spa Albuquerque reviews Yelp", "Thai Chinese massage Albuquerque
  spa", "Thai massage Albuquerque NM spa", "foot reflexology shiatsu
  massage Albuquerque", '"Asian massage" Albuquerque spa Central
  Avenue Eubank' — place records with addresses, phones, hours,
  categories and (where shown) ratings, as tabulated above.
- browser.search "affordable apartments Albuquerque NM low income",
  "cheap affordable apartments Albuquerque rent under 1000" —
  affordablehousingonline.com Albuquerque / Bernalillo County listings
  (crawled 1-4 days ago), Zumper under-$1,000 / cheap pages (crawled
  4 hours ago), Homes.com under-$1,000 page (crawled 11 days ago),
  fairshothousing.com low-income guide (2026 income limits, AMI
  $100,400).
- data/publish-queue.json (both keywords queued, first in category;
  summary done 57 / queued 754) and data/publish-queue.md (category
  counts: Beauty and Wellness 61 queued / 0 done; Real Estate 14
  queued / 0 done).
- https://thebestalbuquerque.com/ opened 2026-11-29 07:33 UTC:
  redesigned homepage live, 9 category cards, Beauty and Wellness and
  Real Estate both "Coming soon".
