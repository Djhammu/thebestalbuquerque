# Batch AJ research — Best Jewelry Stores + Best Tamales in Albuquerque

Prepared 2026-11-29 (research stage, not yet built into batch-aj.json).
Site is at 63 pages / 611 businesses live (batches M-AH); batch AI
(donuts + happy hour, 65 pages, sitemap 81) is built locally in
data/batch-ai.json and READY, PUSH PENDING the user's go-ahead — the
12:59 UTC message to the user said the approval card expired and
nothing is live yet (verified 2026-11-29 ~13:30 UTC: the live donuts
page returns 404). This dossier is the next batch, prepared in the
background so the build can start as soon as AI lands.

## Queue decision — next two unbuilt in the low-KD order

From data/low-kd-order.json (sorted by KD, then volume), after AI:

- `best jewelry stores albuquerque` (KD 0, vol 100) — next unbuilt
- `best tamales in albuquerque` (KD 0, vol 90) — next unbuilt after it

Batch AJ page 1: `best jewelry stores albuquerque`
Slug: `best-jewelry-stores-albuquerque`, category Shopping and Gifts.
Batch AJ page 2: `best tamales in albuquerque`
Slug: `best-tamales-in-albuquerque`, category Restaurants and Hotels.

KD CAVEAT — jewelry's KD 0 is alias-derived (kd_source: alias-min in
low-kd-order.json); its canonical keyword has no KD in the sheet.
The memory note on the low-KD list warns alias-min inflated a few
entries, so canonical-first is the rule. Tamales is canonical KD 0.
The saved list still puts jewelry ahead of happy hour, and AI skipped
it only to pair two restaurant pages, so jewelry + tamales follows the
saved order. ALTERNATIVE, if the build prefers canonical-KD-only
pairing: swap tamales out and pair jewelry with `best thrift stores
albuquerque` (canonical KD 0, vol 90, also Shopping and Gifts), and
hold tamales for the next batch with `best coffee in albuquerque`
(canonical KD 0, vol 80). Either way, do NOT publish jewelry twice.

Next queued after AJ (either pairing): thrift stores / coffee /
elementary schools / salads — all canonical KD 0, all still queued.

## Method (same as earlier batches)

Rank by score = rating x log10(review count + 1), ONE consistent
review source (Google, as in AH/AI), pull date recorded. Every figure
below is a LEAD ONLY from web search on 2026-11-29 — pull every rating
+ review count live from Google at build time; the order will move.

## WARNING — do not use snippet, aggregator or place-listing ratings for ranking

- The TrustAnalytica engagement-ring table below caps review counts
  (several entries sit at exactly 100) — those are sampled/capped
  counts, NOT Google totals. Use it only as a name shortlist.
- The place-listing results for jewelry show tiny counts (4, 7, 5, 1
  reviews) — that is a different, thin source, not Google totals.
  Same lesson as batches AD/AG/AE: aggregator ratings drift from
  live Google. If fewer than 10 stores have a verifiable Google
  rating, publish a genuinely shorter list (batch W precedent) rather
  than padding with unrated names, and flag entries under 20 reviews
  as "Limited reviews" per the site rule.

## Page 1 — Best Jewelry Stores in Albuquerque

Candidate shortlist (15 leads — pick the top 10 by live Google score).
Sources: TrustAnalytica "Best Engagement Ring Designers in
Albuquerque" (Nov 2026 rankings, updated 7 Oct 2026,
https://trustanalytica.org/us/nm/albuquerque/best-engagement-ring-designers)
and place listings, web search 2026-11-29. TrustAnalytica figures are
aggregator figures, NOT Google totals.

| Store | Address | Phone | Website / note | Rating lead |
|---|---|---|---|---|
| John Thomas Jewelers | pull live | (505) 342-9200 | — | 5.0 / 100 TrustAnalytica — capped count, re-pull |
| Lonnie's Custom Jewelers | pull live | (505) 878-9653 | custom jeweler | 5.0 / 96 TrustAnalytica — re-pull |
| Mark Diamond's Jewelers | pull live | (505) 296-9525 | — | 4.9 / 100 TrustAnalytica — capped, re-pull |
| Kay Jewelers | pull live (Coronado Center area) | (505) 883-5700 | — | 4.8 / 99 TrustAnalytica — re-pull |
| Ooh! Aah! Jewelry | pull live | (505) 265-7170 | — | 4.7 / 60 TrustAnalytica — re-pull |
| Romero Jewelers | pull live | (505) 293-6901 | — | 4.6 / 28 TrustAnalytica — re-pull |
| Jared | pull live | (505) 830-3075 | — | 4.3 / 100 TrustAnalytica — capped, re-pull |
| Zales — Coronado Center | 6600 Menaul Blvd NE Ste B13, 87110 | (505) 881-1307 | stores.zales.com | 3.7 / 154 TrustAnalytica — re-pull |
| Zales — Cottonwood Mall | 10000 Coors Bypass NW Ste G03A, 87114 | (505) 897-0500 | stores.zales.com | Same chain as above — FLAG: two Albuquerque locations. Previous batches list one entry per business name; decide at build whether to list the higher-scored location once or merge. Do NOT list both as separate ranked entries. |
| Shane Co. | pull live (verify Albuquerque store exists — Trustpilot reviews are national, not the ABQ store) | — | shaneco.com | No ABQ rating found — verify the store + pull live, or drop |
| Crown Jewels and Coin | 3248 San Mateo Blvd NE, 87110 | (505) 884-4888 | crownjewelsandcoin.com — engagement rings, Rolex, repairs, expensive | No rating in listing — pull live |
| Silver Owl Inc. | 2720 Carlisle Blvd NE, 87110 | (505) 888-3993 | silverowl.com — in-house master jeweler, repairs + custom | 4.9 / 7 place listing — thin source, re-pull from Google |
| Turquoise World | 2933 San Mateo Blvd NE, 87110 | (505) 881-6219 | theturquoiseworld.com — turquoise + Native American jewelry | 4.8 / 4 place listing — thin source, re-pull |
| Native American Treasures Store | 2130 San Mateo Blvd NE, 87110 | (855) 453-2977 | gift shop + jewelry | 5.0 / 4 place listing — thin source, re-pull |
| Studio GL | 4131 Prospect Ave NE, 87110 | (505) 878-0010 | studiogl.com — contemporary one-of-a-kind, turquoise inlay | No rating in listing — pull live |

Scope checks at build: the jewelry page is about stores that sell
jewelry, not makers/workshops only — Toadland Pewter (wholesaler,
5.0/1) and A C Jewelers (same address + phone as Silver Owl, likely
the same shop under two names — do NOT list twice) were left out.
Verify Silver Owl vs A C Jewelers identity before listing either.
"Best for" tags should separate fine/engagement jewelers (Zales, Kay,
Jared, Shane Co., John Thomas, Mark Diamond's, Lonnie's, Romero) from
turquoise / Native American specialists (Turquoise World, Native
American Treasures, Studio GL) — the mix is the page's real value.

## Page 2 — Best Tamales in Albuquerque

Candidate shortlist (13 leads — pick the top 10 by live Google score).
Sources: Travelmag tamale rankings (Oct 2026), FastFoodClub NM tamale
tour (Jan 2026), New Mexico Nomad chile list, Slurrp, web search
2026-11-29. No ratings surfaced in search — pull all live from Google
at build.

| Restaurant | Address | Phone | Website / note | Rating lead |
|---|---|---|---|---|
| El Modelo Mexican Foods | 1715 2nd St SW, 87102 | (505) 242-1843 | elmodelomexicanfood.com — since 1929, red chile pork tamales, takeout counter | 4.5 / 6,868 Google (verified in batch AH data, 2026-11-29) — re-pull at build. Already #1 on the tacos page and on the burrito page; cross-page listing is established precedent (it is on both AH pages), a different keyword page is fine. |
| Mary & Tito's Cafe | 2711 4th St NW, 87107 | pull live | James Beard classic (2010 America's Classics), red chile tamales | unknown — pull live |
| Frontier Restaurant | 2400 Central Ave SE, 87106 | (505) 266-0550 | frontierrestaurant.com — tamales on the menu | 4.5 / 11,075 Google (verified in batch AH data, 2026-11-29) — re-pull at build. Also on the burrito page; same precedent as El Modelo. |
| El Pinto Restaurant | pull live | pull live | Tamales named in the FastFoodClub top-5 NM tamale kitchens | unknown — pull live |
| La Mexicana Tortilla Co | 304 Coal Ave SW, 87102 | pull live | Tortilleria + masa shop, red chile pork tamales, big at Christmas | unknown — pull live |
| Cocina Azul (Original, 12th & Mountain) | pull live | pull live | Named in the FastFoodClub tamale tour | unknown — pull live |
| Taqueria Mexico | pull live | pull live | Named in the FastFoodClub tamale tour | unknown — pull live |
| El Patio De Albuquerque | pull live | pull live | Named in the FastFoodClub tamale tour | unknown — pull live |
| Padilla's Mexican Kitchen | pull live | pull live | Named in Travelmag's 10 best NM tamales | unknown — pull live |
| Barelas Coffee House | pull live | pull live | New Mexico Nomad chile list — tamales + stuffed sopapillas | unknown — pull live |
| Juani's Kitchen | 5010 Cutler Ave NE Ste D, 87110 | (505) 525-0717 | Facebook only — homemade tamales, green chile stew, pozole | unknown — pull live |
| King's Tamales | no street address found (Facebook only) | (505) 358-4985 | facebook.com/King.tamales — tamale specialist | unknown — verify the address exists before listing; drop if it is delivery-only with no verifiable location |
| La Guelaguetza | pull live | pull live | Traditional tacos + tamales + stews (Slurrp) | unknown — pull live |

SCOPE EXCLUSION: Hot Tamales New Mexican Kitchen, 1520 Rio Rancho
Blvd — Rio Rancho, NOT Albuquerque. Do not list (same city-scope rule
as earlier batches). Posa's / El Parasol / Teresa's / Fernando's /
Casa Tamalli / El Metate are Santa Fe, Española, Cleveland, Carlsbad
and Roswell — all out of scope, do not list.

## Build checklist (same as AH/AI)

- [ ] Live Google rating + review-count pull for every candidate, pull date recorded
- [ ] Photos: one real photo per business, visually verified; tamale photos should show the food, jewelry photos the storefront/work
- [ ] Emails: own-site / published contact only, never guessed; expect many nulls for small shops
- [ ] Zales two-location decision + Silver Owl / A C Jewelers identity check (see above)
- [ ] Queue wiring: mark `best jewelry stores albuquerque` + `best tamales in albuquerque` done (batch aj); if the thrift-swap alternative is used instead, mark that pair and leave tamales queued; next queued after AJ is thrift stores / coffee / elementary schools
- [ ] Build + verify locally (65 + 2 = 67 pages) before any push; push needs the user's go-ahead in chat, as with AI
