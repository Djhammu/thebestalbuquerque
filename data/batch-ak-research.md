# Batch AK research — Best Thrift Stores + Best Coffee in Albuquerque

Prepared 2026-11-30 (research stage, not yet built into batch-ak.json).
Site is at 63 pages / 611 businesses live (batches M-AH). Batches AI
(donuts + happy hour) and AJ (jewelry stores + tamales) are built
locally in data/batch-ai.json and data/batch-aj.json, 67 pages,
sitemap 83 — PUSH PENDING the user's go-ahead. Verified 2026-11-30
~08:30 UTC: all four live pages still return 404
(best-donuts-in-albuquerque, best-happy-hour-albuquerque,
best-jewelry-stores-albuquerque, best-tamales-in-albuquerque), home
page 200. This dossier is the next batch, prepared in the background
so the build can start as soon as AI + AJ land, per the user's
2026-11-29 instruction to speed the work up.

## Queue decision — next two unbuilt in the low-KD order

From data/low-kd-order.json (sorted by KD, then volume), after AJ:

- `best thrift stores albuquerque` (KD 0, vol 90, canonical) — next unbuilt
- `best coffee in albuquerque` (KD 0, vol 80, canonical) — next unbuilt after it

Batch AK page 1: `best thrift stores albuquerque`
Slug: `best-thrift-stores-albuquerque`, category Shopping and Gifts.
Batch AK page 2: `best coffee in albuquerque`
Slug: `best-coffee-in-albuquerque`, category Restaurants and Hotels.

Both are canonical KD 0 (no alias-min caveat, unlike jewelry in AJ).
Next queued after AK (either pairing): elementary schools (KD 0,
vol 80) / salads (KD 0, vol 70) / psychologist (KD 0, vol 60) /
roofing (KD 0, vol 60) — all canonical KD 0, all still queued.

## Method (same as earlier batches)

Rank by score = rating x log10(review count + 1), ONE consistent
review source (Google, as in AH/AI/AJ), pull date recorded. Every
figure below is a LEAD ONLY from web search on 2026-11-30 — pull every
rating + review count live from Google at build time; the order will
move.

## WARNING — do not use snippet, aggregator or place-listing ratings for ranking

- The coffee ratings below (Trifecta 4.8, Cutbow 4.8, Little Bear
  4.7, Michael Thomas 4.6, Humble 4.5) come from My Coffee Explorer
  guides, an aggregator-style roundup, NOT verified Google totals.
  Use them only as a name shortlist.
- No ratings surfaced in search for any thrift store — pull all live
  from Google at build. Same lesson as batches AD/AG/AE/AJ:
  aggregator ratings drift from live Google. If fewer than 10 shops
  have a verifiable Google rating, publish a genuinely shorter list
  (batch W precedent) rather than padding with unrated names, and
  flag entries under 20 reviews as "Limited reviews" per the site rule.

## Page 1 — Best Thrift Stores in Albuquerque

Candidate shortlist (17 leads — pick the top 10 by live Google score).
Sources: Travelmag thrift guides (Oct 2026),
https://www.travelmag.com/albuquerque-new-mexico-thrift-stores-where-bargain-hunters-can-score-incredible-finds-8ef3e12b/
and https://www.travelmag.com/massive-thrift-stores-in-new-mexico-where-bargain-hunters-lose-track-of-time/,
Sustainable Jungle, ABQ Mom thrift guide (updated 2026-07-06),
Green Matters; web search 2026-11-30. No ratings in any source —
pull all live from Google at build.

| Store | Address | Phone / note |
|---|---|---|
| Thrift Town | 3900 Menaul Blvd NE, 87110 | Big general thrift, named in every guide |
| Savers | Carlisle Blvd (Travelmag lists a Carlisle location; also a Calle Cuervo location) — FLAG: two Albuquerque locations. Previous batches list one entry per business name; decide at build whether to list the higher-scored location once or merge. Do NOT list both as separate ranked entries. |
| Goodwill | Renaissance Blvd and San Mateo Blvd locations both named — same two-location flag as Savers: one entry per business name, pick the higher-scored location or merge. |
| Family Thrift Center | Juan Tabo Blvd (Travelmag) | Military/veteran/senior discounts noted |
| Animal Humane Thrift Shop | 5341 Menaul Blvd NE, 87110 | Nonprofit, animal-welfare mission |
| Assistance League of Albuquerque Thrift Shops | 5211 Lomas Blvd NE, 87110 | Volunteer-run nonprofit |
| In The Middle: Thrift Reimagined | 5333 Menaul Blvd NE, 87110 | Booth-rental model, newer shop |
| G.E.M. Thrift Shop | 3711 12th St NW, 87107 | Family-owned, clothing + furniture + books |
| St. Vincent de Paul Thrift Store | Archdiocese of Santa Fe store, Albuquerque | Pull address live |
| Habitat for Humanity ReStore | 4900 Menaul Blvd NE, 87110 | Furniture + home goods focus |
| Buffalo Exchange | Albuquerque location | Buy-sell-trade, trendy/vintage clothing — pull address live |
| Plato's Closet | Albuquerque location | Teen/young-adult secondhand — pull address live |
| Joy Junction Thrift Shoppe | 4012 Menaul Blvd NE, 87110 | Nonprofit serving homeless population |
| arc Thrift Shop | Coors Blvd location | Pull address live |
| Thrift Smart (Silver Horizons NM) | 3100-C San Mateo Blvd NE, 87110 | Seniors charity |
| The Common Good Thrift Store | 2902 Eubank NE, 87112 | East Central Ministries venture |
| Outdoor REgear | 4520 Alexander Blvd NE, 87107 | Outdoor-gear consignment specialist — "Best for" tag should separate it from general thrift |

SCOPE EXCLUSIONS / CHECKS at build: antique malls and vintage-only
shops are NOT thrift stores — Vintage Vault @Mid-Town (4646 Menaul
Blvd NE), Antiques & Things (4710 Central Ave SE), Antique Specialty
Mall, Antique Co-op: leave out unless the build decides the page
covers vintage/antique too (it should not — keep the scope clean).
The Flea Market at EXPO New Mexico and Rail Yards Market are
markets, not thrift stores — do not list. Revolver Vintage,
My Best Friend's Closet and Thrift-A-Lot are reported permanently
closed — verify before listing, do not list if closed. Once Upon A
Child (10701 Corrales Rd Ste 14) is children's clothes/toys only —
decide at build whether a kids-only specialty entry fits the page.
Avenger's Vintage / Your Other Closet / Off Broadway Vintage are
vintage clothing, not general thrift — include only if the page's
scope is stated to cover vintage shops.

## Page 2 — Best Coffee in Albuquerque

Candidate shortlist (16 leads — pick the top 10 by live Google score).
Sources: Visit Albuquerque coffee roundup,
https://www.visitalbuquerque.org/abq365/blog/post/warm-up-with-a-roundup-of-the-best-coffee-spots-in-albuquerque/,
My Coffee Explorer Albuquerque guides (15 shops, 6 roasters),
https://mycoffeeexplorer.com/guides/albuquerque and
https://mycoffeeexplorer.com/blog/albuquerque-coffee-scene-guide,
Albuquerque Insider best-coffee lists (Nov 2026),
Corner Coffee Store top 10 (2026); web search 2026-11-30. Ratings
below are My Coffee Explorer figures — aggregator leads, re-pull
from Google at build.

| Coffee shop | Rating lead | Note |
|---|---|---|
| Trifecta Coffee Company | 4.8 aggregator | North Valley roaster, est. 2015 |
| Cutbow Coffee Roasters | 4.8 aggregator | Food & Wine best coffee shop in New Mexico 2022, near Old Town |
| Little Bear Coffee | 4.7 aggregator | Nob Hill original (2018) + Uptown + Civic Plaza + Sawmill Market — FLAG: multiple locations, one entry per business name, pick the higher-scored location or merge, same rule as Zales/Savers |
| Michael Thomas Coffee | 4.6 aggregator | Nob Hill institution since 2004 |
| Humble Coffee | 4.5 aggregator | Nob Hill, single-origin espresso, est. 2014 |
| Zendo Coffee | pull live | Downtown, Aztec Latte (dark chocolate + cayenne) |
| The Brew | pull live | Downtown, Honey Lavender latte |
| Suenos Coffee Co. | pull live | Downtown, coffee flights, slow-coffee vibe |
| Blackbird Coffee House | pull live | Old Town, cold brew + tea lattes |
| Slow Burn Coffee Roasters | pull live | Wells Park, Food & Wine best roaster in NM (Grey Smith) |
| Red Rock Roasters | pull live | Northeast Heights, family business since 1993 |
| New Mexico Pinon Coffee | pull live | Biscochito-flavored drinks, roasting since 1994 |
| Bike In Coffee | pull live | Old Town Farm ranch setting, bicycle-focused |
| Castle Coffee | pull live | Downtown, community-focused, natural light |
| Meraki | pull live | Northeast Heights, Greek-style iced coffee |
| Java Joe's | pull live | Named in Corner Coffee Store top 10 — pull address live |

Also named in sources, decide at build: Cafe es Amor, Kashmir
Coffee Lounge (Park Square Market), LazyDaze, Remedy Coffee ABQ,
Amalie Coffee Co, Espresso Fino, Flying Roadrunner Bakery (bakery
with strong pinon brew — coffee is secondary, scope check).
Golden Crown Panaderia is #1 on the donuts page (batch AI) and
appears in the Visit Albuquerque coffee roundup — it is a panaderia
first, coffee second; decide at build whether it belongs on the
coffee page (cross-page precedent exists for El Modelo / Frontier,
but a bakery's coffee ranking should be judged on its coffee, not
its donuts).

"Best for" tags should separate roasters (Trifecta, Cutbow, Slow
Burn, Red Rock, New Mexico Pinon) from laptop/work cafes (Humble,
Castle, Cutbow) and neighborhood anchors (Little Bear / Michael
Thomas in Nob Hill, Zendo / The Brew / Suenos downtown).

## Build checklist (same as AH/AI/AJ)

- [ ] Live Google rating + review-count pull for every candidate, pull date recorded
- [ ] Photos: one real photo per business, visually verified; thrift photos should show the shop/interior, coffee photos the cafe/drink
- [ ] Emails: own-site / published contact only, never guessed; expect many nulls for small shops
- [ ] Multi-location decisions: Savers + Goodwill (thrift), Little Bear (coffee) — one entry per business name
- [ ] Scope checks: antiques/vintage-only and markets out of thrift; bakery/coffee-secondary out or flagged on coffee
- [ ] Queue wiring: mark `best thrift stores albuquerque` + `best coffee in albuquerque` done (batch ak); next queued after AK is elementary schools / salads / psychologist / roofing
- [ ] Build + verify locally (67 + 2 = 69 pages) before any push; push needs the user's go-ahead in chat, as with AI/AJ
