# Batch AN research — Best Ice Cream + Best Rheumatologist in Albuquerque

Prepared 2026-11-30 (research stage, not yet built into batch-an.json).
Site is at 63 pages / 611 businesses live (batches M-AH). Batches AI
(donuts + happy hour) and AJ (jewelry stores + tamales) are built
locally, 67 pages, sitemap 83 — PUSH PENDING the user's go-ahead.
Batch AK (thrift stores + coffee) is researched in
data/batch-ak-research.md, batch AL (elementary schools + salads)
in data/batch-al-research.md, batch AM (psychologist + roofing) in
data/batch-am-research.md; AK builds first once AI + AJ land, then
AL, then AM. This dossier is the batch after AM, prepared in the
background so the build can start as soon as AM is built, per the
user's 2026-11-29 instruction to speed the work up.

## Queue decision — next two unbuilt in the low-KD order

From data/low-kd-order.json (sorted by KD, then volume), after AM:

- `best ice cream in albuquerque` (KD 0, vol 60, canonical) — next unbuilt
- `best rheumatologist in albuquerque` (KD 0, vol 50, canonical) — next unbuilt after it

Batch AN page 1: `best ice cream in albuquerque`
Slug: `best-ice-cream-in-albuquerque`, category Restaurants and Hotels.
Batch AN page 2: `best rheumatologist in albuquerque`
Slug: `best-rheumatologist-in-albuquerque`, category Doctors and Health.

Both are canonical KD 0. Next queued after AN (either pairing):
high schools (KD 0, vol 50) / biscochitos (KD 0, vol 40) — both
canonical KD 0, both still queued.

## Method (same as earlier batches)

Rank by score = rating x log10(review count + 1), ONE consistent
review source (Google, as in AH/AI/AJ/AK/AL/AM), pull date recorded.
Every figure below is a LEAD ONLY from web search on 2026-11-30 —
pull every rating + review count live from Google at build time;
the order will move.

## WARNING — do not use Yelp, WebMD or aggregator scores for ranking

- Ice cream: Stacker figures below are YELP ratings as of
  2025-06-24 (I Scream 4.8/315 Yelp, Yummy's 4.9/77 Yelp, Paleta
  Bar San Pedro 4.7/278 Yelp, Frost Gelato 4.4/235 Yelp). Yelp
  counts run well below Google counts, so they are leads only —
  re-pull from Google at build. The local "eight shops" list
  (albuquerquehomesolutions.com) gives no ratings at all.
- Rheumatologist: WebMD ratings below are WRITTEN-review counts,
  NOT Google totals (Rosandich 4.0/19 WebMD, Coquia 3.5/25 WebMD,
  Peisajovich 26 written reviews, Yaqub 10) — same trap as the
  psychologist page in AM. Pull every Google rating + count live
  at build. Expect many rheumatologists to have very few Google
  reviews — flag entries under 20 reviews as "Limited reviews"
  per the site rule, and if fewer than 10 have a verifiable Google
  rating, publish a genuinely shorter list (batch W precedent)
  rather than padding with unrated names.
- Rheumatologist page carries the medical note: rankings are based
  on public reviews, not professional endorsement. Verify
  credentials against the NM Medical Board / Doximity at build;
  WebMD "expired" flags were systematic staleness in batches
  L-AC, so do not publish a license warning from WebMD alone.
- Identity check at build: Pacheco appears twice — Dr. Leroy
  Arnold Pacheco (Albuquerque Center for Rheumatology, 1617
  University Blvd NE) is the rheumatologist; do NOT confuse with
  any other Pacheco. Dean (Jacqueline Kim Dean, same address) is
  a different person at the same practice — list separately, do
  not merge practice and person.

## Page 1 — Best Ice Cream in Albuquerque

Candidate shortlist (20 leads — pick the top 10 by live Google score).
Sources: Stacker highest-rated ice cream shops Albuquerque (Yelp
data as of 2025-06-24,
https://stacker.com/stories/new-mexico/albuquerque/highest-rated-ice-cream-shops-albuquerque-diners),
albuquerquehomesolutions.com eight-shop local list, New Mexico
Magazine best ice cream makers
(https://www.newmexicomagazine.org/blog/post/best-ice-cream/),
Daily Lobo top 5 frozen treats (2021-07-05); web search 2026-11-30.
No Google ratings in any source — pull all live from Google at build.

| Ice cream shop | Yelp lead (NOT for ranking) | Address / note |
|---|---|---|
| Yummy's Mini Donuts and Ice Cream | 4.9/77 | 1 Central Ave NW Ste D — FLAG: primarily a donut shop, also on the donuts shortlist (batch AI); decide at build whether it belongs on an ice cream page |
| I Scream Ice Cream | 4.8/315 | 2000 Carlisle Blvd NE; retro decor, PBS-recommended, Daily Lobo #1 |
| Mrs. Sprinkles Ice Cream | 4.8/41 | 3107 Eubank Blvd NE Ste 18 |
| Pink Pony Soft Serve | 4.8/64 | 2536 Alvarado Dr NE, near Menaul Blvd |
| Heidi's Ice Cream Shop | 4.7/62 | 3427 Vassar NE |
| The Paleta Bar (San Pedro) | 4.7/278 | 2325 San Pedro Dr NE — original/flagship; see multi-location note |
| Pop Fizz | 4.6/150 | 1701 4th St SW, National Hispanic Cultural Center campus; ice cream tacos |
| ChocGlitz & Cream | 4.6/115 | 10660 Unser Blvd NW Ste D |
| La Michoacana De Paquime | 4.5/22 | 6500 Zuni Rd SE, International District; Mexican ice cream + paletas, tamarind/mangonada |
| Frost Gelato | 4.4/235 | 2201 Q St NE Ste 9A, ABQ Uptown; gelato |
| Olo Dessert Studio | 4.4/131 | 3339 Central Ave NE Ste C, Nob Hill; build-your-own sundaes |
| ICICLES | 4.3/83 | 2300 Central Ave SE Ste C-1 |
| Paleteria La Reina de Michoacan | 4.2/26 | 4501 4th St NW Ste G1 |
| Rude Boy Cookies | 4.0/212 | 2500 12th St NW Unit E Ste 3 — FLAG: bakery/cookies first, ice cream second; decide at build |
| Burque Licks | no rating in sources | Lomas & Washington, Nob Hill; opened 2025, family-run, New Mexican flavors — Google count may still be thin, check live |
| Nitro Fog Creamery | no rating in sources | Green Jeans Farmery, 3600 Cutler Ave NE #6; liquid-nitrogen, made-to-order — verify still open at build |
| Van Rixel Bros. (gelato) | no rating in sources | 315 Juan Tabo Blvd NE; gelato/sorbet from Chocolate Cartel makers |
| Lil Mm Gelateria | no rating in sources | Copper Ave, Northeast Albuquerque; Italian-style gelato |
| Chocolate Cartel | no rating in sources | Old Town + multiple ABQ locations; chocolate + gelato — multi-location, pick one flagship |
| La Michoacana (other locations) | see above | Also named: El Tropico Paleteria 9601 Sage Rd SW (3.9/30 Yelp), La Choco 306 San Felipe NW (3.5/30), Menchie's 6500 Holly Ave NE (3.4/36, frozen yogurt — scope flag) |

SCOPE CHECKS at build: state the scope in the intro — ice cream,
gelato and paletas together (gelato shops Frost, Van Rixel, Lil Mm
are in); frozen-yogurt-only shops (Menchie's) and chains with 10+
national locations are OUT (Stacker already excluded big chains).
Multi-location decisions: The Paleta Bar has 3+ ABQ locations
(San Pedro, Riverside Plaza, Candelaria, Coors) — list the San
Pedro flagship once, note other locations in the write-up, do not
list the same brand twice. Same for Chocolate Cartel.
"Best for" tags should separate classic scoops (I Scream, Heidi's),
gelato (Frost, Van Rixel, Lil Mm), Mexican paletas (Paleta Bar,
La Michoacana), soft serve (Pink Pony) and made-to-order / novelty
(Nitro Fog, Pop Fizz ice cream tacos, Olo sundaes).

## Page 2 — Best Rheumatologist in Albuquerque

Candidate shortlist (16 leads — pick the top 10 by live Google score).
Sources: WebMD best rheumatologists in New Mexico
(https://doctor.webmd.com/providers/specialty/rheumatology/new-mexico),
Albuquerque Insider best rheumatologist (2026-09-09,
https://albuquerqueinsider.com/best-rheumatologist-in-albuquerque-nm),
OpenNPI, Medical News Today; web search 2026-11-30.
No Google ratings in any source — pull all live from Google at build.

| Rheumatologist / practice | Address / note |
|---|---|
| Dr. Leroy Arnold Pacheco, MD | 1617 University Blvd NE, 87102; Albuquerque Center for Rheumatology, 40 yrs experience; lupus care praised in patient comments |
| Dr. Jacqueline Kim Dean, MD | 1617 University Blvd NE, 87102; same practice as Pacheco, 36 yrs; thorough workups, supplements-aware |
| Dr. Juliet Arambulo Coquia, MD | 8200 Louisiana Blvd NE, 87113; Presbyterian Kaseman Hospital, 28 yrs; WebMD 3.5 (25 written reviews — NOT Google) |
| Dr. James Blair Steier, MD | Albuquerque; Insider list, "knows rheumatology inside and out" — pull address live |
| Dr. Peter Rosandich, MD | 8200 Louisiana Blvd NE, 87113; New Mexico Rheumatology, Emory residency; WebMD 4.0 (19 written reviews — NOT Google) |
| Dr. Rosemina Anverhussein Patel, MD | 8300 Constitution Ave NE Bldg D, 87110; Presbyterian Rheumatology, 11 yrs; no reviews on Medical News Today yet — check Google live, may be thin |
| Dr. Scott Stoerner, MD | Albuquerque; named in patient comments, long waits reported — pull address + Google live |
| Dr. Kimberly J. Reiter, MD | Albuquerque; "highly recommended by patients" per Insider — pull address + Google live |
| Dr. Maheswari Muruganandam, MD | Albuquerque; Insider list — pull address + Google live |
| Dr. Andres Peisajovich, MD | Albuquerque; 25 yrs, 26 written WebMD reviews — pull address + Google live |
| Dr. Sabeen Yaqub, MD | Albuquerque; 22 yrs, 10 written WebMD reviews — pull address + Google live |
| Dr. Ola Mustafa Abdel Ghani Azzouqah, MD | Rio Rancho (per WebMD) — FLAG: Rio Rancho, not Albuquerque; include only if the page scope states greater-ABQ coverage, otherwise leave out |
| Dr. Mahdis Solhjoo, MD | Rio Rancho (per WebMD), 15 yrs, WebMD 5.0 (1 written review) — same Rio Rancho flag as Azzouqah |
| Dr. Jorge Armando Uribe, MD | Albuquerque; WebMD similar-provider list — pull address + Google live |
| UNM Hospital Rheumatology clinic | 2211 Lomas Blvd NE area (verify); fellowship program, PCP referral + long waitlists reported — FLAG: university clinic, decide at build whether a clinic belongs beside individual rheumatologists |
| New Mexico Rheumatology (practice) | 8200 Louisiana Blvd NE, 87113; group practice (Rosandich, Coquia) — list doctors individually, not the practice as a separate entry |
| Health Specialists of New Mexico | Albuquerque; Insider list, team practice — pull rheumatologist names live, list people not the group |
| Sandia Rheumatology LLC | Albuquerque; Insider list, but terrible phone hold times / rude staff reported — if listed, the honest-drawback write-up must say so |

ACCESS NOTE (from patient comments, 2025-2026): rheumatology
access in Albuquerque is tight — long waits, waitlists, PCP
referral often required (UNM clinic, Stoerner). Worth one line in
the intro so readers know to call early; do not rank on it.
"Best for" tags should separate rheumatoid arthritis (New Mexico
Rheumatology), lupus (Pacheco), thorough diagnostics / second
opinions (Coquia, Dean) and Presbyterian-network care (Patel,
Coquia).

## Build checklist (same as AH/AI/AJ/AK/AL/AM)

- [ ] Live Google rating + review-count pull for every candidate, pull date recorded
- [ ] Photos: one real photo per business, visually verified; ice cream photos the shop / scoops, rheumatologist photos the practice/office building
- [ ] Emails: own-site / published contact only, never guessed; expect many nulls for individual rheumatologists
- [ ] Multi-location decisions: Paleta Bar + Chocolate Cartel — one flagship entry each, other locations noted in write-up
- [ ] Scope checks: donut shop (Yummy's) / bakery (Rude Boy) / froyo (Menchie's) on ice cream; Rio Rancho doctors + clinics on rheumatologist
- [ ] Queue wiring: mark `best ice cream in albuquerque` + `best rheumatologist in albuquerque` done (batch an); next queued after AN is high schools / biscochitos
- [ ] Build + verify locally (73 + 2 = 75 pages) before any push; push needs the user's go-ahead in chat, as with AI/AJ
