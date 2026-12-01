# Batch AO research — Best High Schools + Best Biscochitos in Albuquerque

Prepared 2026-12-01 (research stage, not yet built into batch-ao.json).
Site is at 63 pages / 611 businesses live (batches M-AH). Batches AI
(donuts + happy hour) and AJ (jewelry stores + tamales) are built
locally, 67 pages, sitemap 83 — PUSH PENDING the user's go-ahead.
Batch AK (thrift stores + coffee) is researched in
data/batch-ak-research.md, batch AL (elementary schools + salads)
in data/batch-al-research.md, batch AM (psychologist + roofing) in
data/batch-am-research.md, batch AN (ice cream + rheumatologist) in
data/batch-an-research.md; AK builds first once AI + AJ land, then
AL, then AM, then AN. This dossier is the batch after AN, prepared in
the background so the build can start as soon as AN is built, per the
user's 2026-11-29 instruction to speed the work up.

Live check 2026-12-01 06:53 UTC: the 4 pending pages (donuts, happy
hour, jewelry, tamales) still return 404; homepage returns 200.
The main agent already answered the user's "??" (2026-12-01 06:52 UTC)
in chat: the pages are built but not pushed, and the push needs his
approval while the card is live (30-minute expiry, expired twice).

## Queue decision — next two unbuilt in the low-KD order

From data/low-kd-order.json (sorted by KD, then volume), after AN:

- `best high schools in albuquerque` (KD 0, vol 50, canonical) — next unbuilt
- `best biscochitos in albuquerque` (KD 0, vol 40, canonical) — next unbuilt after it

Batch AO page 1: `best high schools in albuquerque`
Slug: `best-high-schools-in-albuquerque`, category Education.
Batch AO page 2: `best biscochitos in albuquerque`
Slug: `best-biscochitos-in-albuquerque`, category Restaurants and Hotels.

Both are canonical KD 0. Next queued after AO (either pairing):
coffee shops (KD 0, vol 40) / motorcycle accident lawyer (KD 0, vol 30)
— both canonical KD 0, both still queued. NOTE: `best coffee shops
albuquerque` is a separate keyword from `best coffee in albuquerque`
(batch AK); do not merge them.

## Method (same as earlier batches)

Rank by score = rating x log10(review count + 1), ONE consistent
review source (Google, as in AH/AI/AJ/AK/AL/AM/AN), pull date recorded.
Every figure below is a LEAD ONLY from web search on 2026-12-01 —
pull every rating + review count live from Google at build time;
the order will move.

## WARNING — do not use Niche grades, U.S. News ranks or Yelp for ranking

- High schools: Niche grades (A+ etc.), U.S. News state/national ranks
  and SchoolDigger stars below are LEADS ONLY, not the ranking source.
  The site ranks by Google rating x log10(Google review count + 1),
  like every other page. Schools have thin Google review counts
  compared with restaurants — flag entries under 20 reviews as
  "Limited reviews" per the site rule, and if fewer than 10 have a
  verifiable Google rating, publish a genuinely shorter list (batch W
  precedent) rather than padding with unrated names.
- High schools: many top schools are grades 6-12 (AIMS, Academy,
  Sandia Prep, Bosque, St. Pius X, Cottonwood) — state that in the
  intro and in each card's key facts (grades served). Do not present a
  6-12 school as 9-12 only. Private-school cards must show tuition
  where published (Academy ~$29,163, Bosque ~$27,960, Sandia Prep
  ~$27,400 per Homes.com/Niche leads — verify live at build, never
  publish a stale tuition figure).
- Biscochitos: biscochitos are New Mexico's official state cookie
  (cinnamon + anise, traditionally lard shortbread). A fresh
  Today in ABQ guide (updated 2026-11-29) lists 15 biscochito spots,
  but most sell biscochito-FLAVOURED products, not the cookie itself
  (liqueur, tea, soap, granola, coffee, cronut). Rank ONLY places
  selling actual biscochito cookies; the flavoured spin-offs are out
  of scope for ranking (see scope checks). Seasonal: several sellers
  are holiday-season / made-to-order — verify still selling at build
  and say so in the write-up if seasonal.
- Biscochito spelling: the keyword is "biscochitos"; Golden Crown and
  some sources spell it "bizcochitos". Use the keyword spelling in
  titles/URLs; note the variant in the intro if needed.

## Page 1 — Best High Schools in Albuquerque

Candidate shortlist (18 leads — pick the top 10 by live Google score).
Sources: College Transitions top Albuquerque high schools
(https://www.collegetransitions.com/blog/top-high-schools-albuquerque-nm/),
Stacker best high schools in New Mexico from Niche
(https://stacker.com/stories/new-mexico/best-high-schools-new-mexico),
Homes.com school search
(https://www.homes.com/school-search/albuquerque-nm/high-schools/),
highschoolslists.com top 50 (2026)
(https://highschoolslists.com/high-schools-in-albuquerque/);
web search 2026-12-01. No Google ratings in any source — pull all
live from Google at build.

| High school | Lead (NOT for ranking) | Address / note |
|---|---|---|
| Albuquerque Institute of Math and Science (AIMS) | U.S. News #1 NM, #6 nationally; charter, grades 6-12, ~310 students | 933 Bradbury Dr SE; STEM, AP 100% participation, grad rate ~90% |
| Cottonwood Classical Preparatory School | U.S. News #2 NM; charter, IB, grades 6-12, ~800 students | 7801 Jefferson St NE; only ABQ school requiring IB Diploma for all juniors/seniors, 88% IB pass rate (class of 2023) |
| Albuquerque Academy | Niche A+, private 6-12, ~1,166-1,182 students, tuition ~$29,163 | 6400 Wyoming Blvd NE; premier independent school, college placement |
| Sandia Preparatory School | Niche A+, private 6-12, ~447-513 students, tuition ~$27,400 | 532 Osuna Rd NE; well-rounded, character education |
| Bosque School | Niche A+, private 6-12, ~369-411 students, tuition ~$27,960 | 4000 Bosque School Rd NW; inquiry-based, near Rio Grande |
| La Cueva High School | U.S. News #7 NM; public 9-12, ~1,831 students, Niche B+ | 7801 Wilshire Ave NE; strongest traditional APS comprehensive, AP ~40%+, grad ~90% |
| Early College Academy | U.S. News #6 NM; public magnet 9-12, dual enrollment at CNM | 807 Mountain Rd NW; accelerated dual-enrollment model, GreatSchools 10/10 lead |
| St. Pius X High School | Niche A, private Catholic 6-12, ~978 students | 5301 St. Josephs Dr NW, phone (505) 831-8661; faith-based college prep, open to all faiths |
| Eldorado High School | U.S. News #17 NM; public 9-12, ~1,608 students, grad ~87% | Northeast Heights — pull address live at build |
| Volcano Vista High School | Public 9-12, ~2,251 students, Niche B+, SAT ~1080 lead | 8100 Rainbow Blvd NW; Westside, modern facilities |
| Cibola High School | Public 9-12, large comprehensive | 1510 Ellison Dr NW — pull Google live at build |
| Nex+Gen Academy | Public magnet, project-based learning | 5325 Montgomery Blvd NE |
| Sandia High School | Public 9-12 | Pull address + Google live at build |
| Manzano High School | Public 9-12 | Pull address + Google live at build |
| Albuquerque High School | Public 9-12, est. 1879, oldest | 800 Odelia Rd NE |
| Atrisco Heritage Academy | Public 9-12 | 10800 Dennis Chavez Rd SW |
| Menaul School | Private | Pull address + Google live at build |
| East Mountain High School | Charter | Sandia Park (PO Box 340) — FLAG: outside Albuquerque proper; include only if page scope states greater-ABQ coverage, otherwise leave out |

SCOPE CHECKS at build: state the scope in the intro — public,
charter/magnet and private high schools together, ranked on the same
Google formula; do not rank on test scores or Niche grades. "Best for"
tags should separate STEM (AIMS), IB (Cottonwood), elite college prep
(Academy, Sandia Prep, Bosque), Catholic education (St. Pius X),
large comprehensive public (La Cueva, Eldorado, Cibola, Volcano Vista)
and dual enrollment / project-based (Early College Academy, Nex+Gen).
Admission note: charters/magnets and privates have selective
admission or tuition — one line in the intro so readers know to check
admission, do not rank on it.

## Page 2 — Best Biscochitos in Albuquerque

Candidate shortlist (10 leads — pick the top 10 by live Google score;
if fewer than 10 cookie sellers have a verifiable Google rating,
publish a shorter list rather than padding).
Sources: Today in ABQ 15 biscochito spots, updated 2026-11-29
(https://todayinabq.com/guides/biscochito-season/), Golden Crown
DoorDash menu, Roadfood, Unearth the Voyage; web search 2026-12-01.
No Google ratings in any source — pull all live from Google at build.

| Seller | Lead (NOT for ranking) | Address / note |
|---|---|---|
| Golden Crown Panaderia | 4.6 stars / 2,000+ reviews (aggregator lead, NOT Google); since 1972, Food & Wine 100 Best Bakeries in America 2023 (only NM entry) | 1103 Mountain Rd NW, (505) 243-2424, goldencrown.biz; traditional + chocolate + blue corn + cappuccino biscochitos, $11.88/dozen traditional; closed Mon-Tue per one source, Mon per another — verify hours live |
| Celina's Biscochitos | Bakery dedicated to biscochitos; 117 reviews on Restaurantji (lead only) | 404 Osuna Rd NW Ste A, Los Ranchos, (505) 269-4997, celinasbiscochitos.com; classic + red chile chocolate-dipped + blue corn pinon, gift tins, year-round |
| Abuelita's Old Town Bakery | Opened 2025 in Old Town Plaza (ex Flying Roadrunner space) | 302 Rio Grande Blvd NW Ste 124; Zia-stamped traditional biscochitos, $0.50 each; marranitos + wedding cookies alongside |
| Angela's Biscochitos | Family recipe since 1988, holiday tins | Pull address + Google live at build; original, red chile, green chile, pumpkin varieties |
| Dulce Tradicion | South Valley baker, soft handmade biscochitos | 318 Isleta Blvd SW; brandy-cinnamon, anisette, winter chocolate flavours |
| Sweet Pea Bakery ABQ | NE Heights home bakery, made to order by appointment | Pull address live; Red Chile Pinon Biscochitos in Christmas Cookie Gift Box — seasonal / preorder, verify still selling at build |
| Los Ranchos Bakery | Bakes the fleur-de-lis biscochito served at Cutbow Coffee | Pull address + Google live at build; sold via Cutbow Coffee, 1208 Rio Grande Blvd NW |
| Petite Violette | Rio Rancho porch bakery, gluten-free biscochitos, honor system | 1950 Guava Ct NE, Rio Rancho — FLAG: Rio Rancho, not Albuquerque; include only if page scope states greater-ABQ coverage, otherwise leave out |
| Cutbow Coffee | Serves Los Ranchos biscochito beside its Flor de Lis flat white | 1208 Rio Grande Blvd NW — FLAG: coffee shop, not a biscochito seller itself; list Los Ranchos Bakery, not Cutbow, as the cookie entry |
| Creme de la Creme (Sawmill Market) | Biscochito cronut with Celina's pastry cream | 1909 Bellamah Ave NW — FLAG: a cronut, not a biscochito cookie; out of scope for ranking, do not list as a cookie seller |

OUT OF SCOPE for ranking (biscochito-flavoured, not the cookie):
Safe House Distilling Biscochito Creme liqueur (616 Gold Ave SW),
Old Barrel Tea Biscochito Cookie tea (2041 S Plaza St NW), Three
Sisters Kitchen Biscochito Orange Granola (1701 Mountain Rd NW),
People & Planet Refill biscochito hand soap, Latte Corazon / Top of
the Block biscochito drinks. Do not list these as biscochito sellers;
at most one intro line that the flavour shows up beyond the cookie.

"Best for" tags should separate classic traditional (Golden Crown,
Celina's, Abuelita's), flavoured varieties (Celina's red chile /
blue corn pinon, Angela's green chile / pumpkin), gluten-free
(Petite Violette, if in scope), gift tins / shipping (Golden Crown
ships US-wide, Celina's gift tins) and budget single cookies
(Abuelita's $0.50).

## Build checklist (same as AH/AI/AJ/AK/AL/AM/AN)

- [ ] Live Google rating + review-count pull for every candidate, pull date recorded
- [ ] Photos: one real photo per business, visually verified; high-school photos the school building/campus, biscochito photos the cookies/bakery
- [ ] Emails: own-site / published contact only, never guessed; expect many nulls for public schools (use school office contact only where published)
- [ ] Multi-location / scope decisions: East Mountain + Petite Violette (outside ABQ); Cutbow / Creme de la Creme / liqueur / tea / soap (not cookie sellers)
- [ ] Queue wiring: mark `best high schools in albuquerque` + `best biscochitos in albuquerque` done (batch ao); next queued after AO is coffee shops / motorcycle accident lawyer
- [ ] Build + verify locally (75 + 2 = 77 pages) before any push; push needs the user's go-ahead in chat, as with AI/AJ
