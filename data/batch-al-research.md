# Batch AL research — Best Elementary Schools + Best Salads in Albuquerque

Prepared 2026-11-30 (research stage, not yet built into batch-al.json).
Site is at 63 pages / 611 businesses live (batches M-AH). Batches AI
(donuts + happy hour) and AJ (jewelry stores + tamales) are built
locally, 67 pages, sitemap 83 — PUSH PENDING the user's go-ahead.
Batch AK (thrift stores + coffee) is researched in
data/batch-ak-research.md and builds as soon as AI + AJ land. This
dossier is the batch after AK, prepared in the background so the build
can start as soon as AK is built, per the user's 2026-11-29
instruction to speed the work up.

## Queue decision — next two unbuilt in the low-KD order

From data/low-kd-order.json (sorted by KD, then volume), after AK:

- `best elementary schools in albuquerque` (KD 0, vol 80, canonical) — next unbuilt
- `best salads in albuquerque` (KD 0, vol 70, canonical) — next unbuilt after it

Batch AL page 1: `best elementary schools in albuquerque`
Slug: `best-elementary-schools-in-albuquerque`, category Education.
Batch AL page 2: `best salads in albuquerque`
Slug: `best-salads-in-albuquerque`, category Restaurants and Hotels.

Both are canonical KD 0. Next queued after AL (either pairing):
psychologist (KD 0, vol 60) / roofing (KD 0, vol 60) — both
canonical KD 0, both still queued.

## Method (same as earlier batches)

Rank by score = rating x log10(review count + 1), ONE consistent
review source (Google, as in AH/AI/AJ/AK), pull date recorded. Every
figure below is a LEAD ONLY from web search on 2026-11-30 — pull every
rating + review count live from Google at build time; the order will
move.

## WARNING — do not use proficiency ranks or aggregator ratings for ranking

- SchoolDigger state ranks (e.g. Altura #1 of 345, Georgia O'Keeffe
  #8, S.Y. Jackson #9, Hubert Humphrey #10), GreatSchools and Niche
  scores, and proficiency percentages are ACADEMIC measures, NOT
  Google review ratings. They are useful only as a name shortlist.
  The site's ranking formula uses Google ratings + Google review
  counts, so pull those live for every school at build.
- The salad figures below (Restaurantji, janesrestaurant) are
  aggregator figures, NOT verified Google totals. Use them only as a
  name shortlist. Same lesson as batches AD/AG/AE/AJ/AK: aggregator
  ratings drift from live Google. If fewer than 10 entries have a
  verifiable Google rating, publish a genuinely shorter list (batch W
  precedent) rather than padding with unrated names, and flag entries
  under 20 reviews as "Limited reviews" per the site rule.

## Page 1 — Best Elementary Schools in Albuquerque

Candidate shortlist (18 leads — pick the top 10 by live Google score).
Sources: SchoolDigger 2025 rankings (schooldigger.com, zip 87111 and
87122 pages), GreatSchools school search, Sherlock Homes NM top
elementary guide (sherlockhomesnm.com/top-elementary-schools-new-mexico/),
OrganizerTone parent guide, ABQ The Magazine Best of the City 2025
(North Star Elementary winner); web search 2026-11-30. No Google
ratings in any source — pull all live from Google at build.

| School | Lead / note |
|---|---|
| Altura Preparatory School | SchoolDigger #1 of 345 NM elementary schools 2024-25; 94.07% ELA proficient, 87.29% math; public charter K-5, 263 students; 8650 Alameda Blvd Bldg 2B, 87122; (505) 539-5369 |
| North Star Elementary | ABQ The Magazine Best of the City 2025 winner (Best Elementary School); public K-5, 510 students; 9301 Ventura St NE, 87122; (505) 856-6578; gifted program noted |
| Double Eagle Elementary | SchoolDigger top 3 in 87122 with Altura + North Star; pull address live |
| Georgia O'Keeffe Elementary | SchoolDigger rank 8th of 345; public K-5, 504 students; 11701 San Victorio NE, 87111; (505) 293-4259 |
| S.Y. Jackson Elementary | SchoolDigger rank 9th of 345; public K-5, 519 students; 87111 |
| Hubert H. Humphrey Elementary | SchoolDigger rank 10th of 345; public PK-5, 465 students; 87111 |
| John Baker Elementary | SchoolDigger rank 26th of 345; public K-5, 404 students; 12015-B Tivoli St NE, 87111 |
| Dennis Chavez Elementary | Named in GreatSchools NE Heights lists; pull address live |
| Zia Elementary | "Crown jewel" APS elementary, strong bilingual program, active PTA; homes sought in its zone |
| Osuna Elementary | La Cueva corridor, community-oriented, early literacy program; 87109 area |
| Chelwood Elementary | Mid-Heights, nurturing environment, dedicated staff |
| Comanche Elementary | Academically focused, proficiency above APS average |
| Painted Sky Elementary | Northern Heights near Bear Canyon, foothills corridor |
| Bandelier Elementary | ABQ The Magazine Best of the Rest 2025 |
| Manzano Mesa Elementary | ABQ The Magazine Best of the Rest 2025 |
| Monte Vista Elementary | ABQ The Magazine Best of the Rest 2025 |
| Cien Aguas International School | Highly regarded charter, dual-language immersion Spanish/English |
| Coral Community Charter School | Single-gender classrooms within a co-ed campus; charter |
| Onate Elementary | Named in GreatSchools NE Heights lists; pull address live |

SCOPE EXCLUSIONS / CHECKS at build: Rio Rancho schools are NOT
Albuquerque — Martin Luther King Jr. Elementary, Petroglyph
Elementary, Loma Colorado Elementary and Rio Rancho Elementary are
Rio Rancho Public Schools; leave out. Corrales International School
is in Corrales, a separate town — leave out unless the build decides
the page covers the metro (it should not — keep the scope clean, same
as AK's thrift exclusions). Private schools: decide at build whether
the page covers public + charter only or also private elementaries,
and state the scope in the intro either way; do not mix silently.
Charter schools admit by lottery regardless of address — worth one
line in the write-up, not a ranking factor. Photos: school
building/exterior, one real photo per school. Emails: expect mostly
nulls for public schools (use the school website, never guess an
email). "Best for" tags should separate academic standouts (Altura,
Georgia O'Keeffe, S.Y. Jackson), bilingual/dual-language (Zia, Cien
Aguas) and neighborhood anchors (North Star, Double Eagle, Zia).

## Page 2 — Best Salads in Albuquerque

Candidate shortlist (17 leads — pick the top 10 by live Google score).
Sources: Restaurantji best healthy salads Albuquerque 2026
(restaurantji.com/nm/albuquerque/salad/), janesrestaurant salad-shop
guide (9 shops, avg 4.3), Bottger Albuquerque restaurants guide
(bottger.com/restaurants-albuquerque/), DoorDash salad listings;
web search 2026-11-30. Ratings below are aggregator leads — re-pull
from Google at build.

| Restaurant | Lead / note |
|---|---|
| Vinaigrette | Salad specialist, ~20 made-to-order salads, farm-to-table, own farm produce; 1720 Central Ave SW, 87104; (505) 842-5507; aggregator 4.3/1,477 (janesrestaurant) vs 3.9/481 (Restaurantji) — drift proves the re-pull rule |
| Little Gems | Salad-focused, Crave-A-Bowl, 505 Cobb, vegan options; 6565 Americas Pkwy Ste 110; aggregator 4.4/78 |
| Green'Z Mediterranean Grill | French Bistro Salad, Shawarma Bowl, Artichoke Bowl; 6110 Alameda Blvd NE; aggregator 4.5/75 |
| Metro Subs, Soup & Salad | Persian Potato Salad with Chicken, Greek Salad; 2300 Morris St NE; aggregator 4.8/163 |
| Relish | Cubano Sandwich and Potato Salad, Green Apple Coleslaw; 8019 Menaul Blvd NE; aggregator 4.7/95 |
| Le Troquet | Seasonal Root Salad (beet, pickled red onion, feta); 228 Gold Ave SW; aggregator 4.4/300 |
| Dion's Pizza | Chef Salad, Pecan Chicken Salad, Crunchy Spinach Salad — FLAG: many Albuquerque locations, one entry per business name, pick the higher-scored location or merge, same rule as Savers/Goodwill/Little Bear |
| Jason's Deli | Build-Your-Own Salad, California Club; salad + deli chain |
| Panera Bread | Sandwiches + salads chain; decide at build whether chains sit alongside independents (Dion's precedent says yes, but state it) |
| Chicken Salad Chick | Chicken-salad specialist; pull Albuquerque address live |
| Richie B's Pizza, Subs & Salads | Pizza + subs + salads; pull address live |
| Roma Bakery & Deli | Southwest Tuna Croissant, salads + bakery; 501 Roma Ave NW |
| Milly's | Brunch spot with salads on the menu; 7308 Jefferson St NE |
| Baca Boys Cafe | Beef/Chicken Taco Salad, Chicken Caesar; 102 4th St NW |
| Jinja Bar & Bistro NE Heights | Asian fusion, salads on menu; 8900 Holly Ave NE B |
| Trombino's Bistro Italiano | Full Insalate menu (Antipasto, Grilled Salmon, Brutus, Trattoria); Italian restaurant, salad is a menu section not the concept — scope check |
| Cheese and Coffee | Soups, sandwiches and salads for lunch; Old Town area |

Also named in sources, decide at build: Sushi Gen (salad is
secondary to sushi — scope check, same question as Golden Crown
Panaderia on the coffee page), Joe's Pasta House, Gimani, Flying
Star / other cafes with a salad on the menu. "Best for" tags should
separate salad specialists (Vinaigrette, Little Gems, Green'Z) from
salad-strong general spots (Dion's, Jason's Deli, Le Troquet) and
vegan/healthy picks (Little Gems, Green'Z). Photos: salad dishes,
one real photo per restaurant.

## Build checklist (same as AH/AI/AJ/AK)

- [ ] Live Google rating + review-count pull for every candidate, pull date recorded
- [ ] Photos: one real photo per business/school, visually verified; school photos should show the campus/building, salad photos the salad/dish
- [ ] Emails: own-site / published contact only, never guessed; expect many nulls for public schools and small cafes
- [ ] Multi-location decisions: Dion's (salads) — one entry per business name
- [ ] Scope checks: Rio Rancho + Corrales schools out of elementary schools; salad-secondary spots decided explicitly on salads; private-school scope stated in the intro
- [ ] Queue wiring: mark `best elementary schools in albuquerque` + `best salads in albuquerque` done (batch al); next queued after AL is psychologist / roofing
- [ ] Build + verify locally (69 + 2 = 71 pages, sitemap ~87) before any push; push needs the user's go-ahead in chat, as with AI/AJ/AK
