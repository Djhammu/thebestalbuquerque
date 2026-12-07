# Next wave triage — DK onward (after the CU–DJ push)

Prepared: 2026-12-04 ~12:35 PKT by proactivity research (stage 1).
Source of truth checked: `data/low-kd-order.json` (191 KD pages),
`data/publish-queue.json` (status per slug), `public/` dirs (locally built pages),
`data/batch-{cu..dj}.json` (the 30 pages in the stalled push), live HTTP checks
of thebestalbuquerque.com at ~12:30 PKT 2026-12-04.

## Context

- The CU–DJ push is STILL stalled: 15 of its pages return 404 live
  (winery, seo services, movers, preschools, microblading, pizza, therapist,
  rv parks, pedicure, med spa, neuropsychologists, property management,
  indian food, vet, orthodontist). The other 15 are live. Only the user can
  unblock it ("push kar do" + fast approval of each fresh card; the old 9th
  chunk card is dead). Do NOT re-run the push from background work.
- The KD list is effectively exhausted for clean builds. Of the 191 KD pages,
  all but 46 are built, and nearly all 46 remaining are decided skips,
  duplicates, or pending decisions (below). The next wave after DK is drawn
  from the 894 not-done canonical pages with no KD data — pick by category
  balance and search intent, NOT by alphabetical queue order (queue order
  inside a category is alphabetical and its `batch=` field is STALE — e.g.
  personal injury lawyers says batch=ap but batch-ap.json is the motorcycle
  accident lawyer page; psychologist says batch=am but batch-am.json is
  roofing. Never trust the queue `batch=` field; check the batch JSONs).
- Counts of not-done canonical pages by category: Restaurants and Hotels 238,
  Home Services 104, Beauty and Wellness 67, Shopping and Gifts 61, Doctors
  and Health 57, Legal Services 53, Cars and Dealerships 48, Business
  Services 44, Education 42, Financial Services 35, Other Services 35,
  Trucks and Commercial Vehicles 29, Real Estate 28, Pets and Animals 27,
  Events and Entertainment 26.

## BUILD-CHECK — remaining KD pages, builder must do the overlap call first

Each of these is probably a near-duplicate of a live page. Build ONLY if the
top-10 business list is not ~100% contained in the live page (same rule as
the optometrist call, 2026-12-02). Check the live page's list, then decide.

| # | Keyword (KD / vol) | Live page to compare against |
|---|---|---|
| 1 | best steak in albuquerque (KD 4, vol 80) | best-steakhouse-in-albuquerque (live 200) + best-chicken-fried-steak-in-albuquerque |
| 1a | **STEAK VERDICT 2026-12-04 ~13:30 PKT — LEANS BUILDABLE (builder to confirm with live Google data):** web lists of "best steak" in ABQ (OpenTable steak + Restaurantji "best Albuquerque steaks") name Ruth's Chris Steak House (6640 Indian School Rd NE), Char, Vintage 423, Seasons Rotisserie & Grill, Savoy Bar and Grill and Trombino's — none of which are on the live steakhouse top 10. 6–8 of the steakhouse 10 (Fogo, Texas Roadhouse, Vernon's, Monte Carlo, LongHorn, Outback, High Noon, Antiquity, Black Angus) also appear on steak lists, so overlap is high but NOT ~100%: at least 3–4 new names with strong ratings/review counts are plausible top-10 entrants. Build ONLY if the Google-ranked top 10 differs by 3+ names from the steakhouse page; otherwise skip as a duplicate. Do NOT use OpenTable/Restaurantji ratings as Google figures — they are only for the overlap call. |
| 2 | best brunch albuquerque (KD 46, vol 60) | best-sunday-brunch-albuquerque (live 200) |
| 2a | **BRUNCH VERDICT 2026-12-06 ~18:35 PKT — LEANS BUILDABLE, borderline (builder to confirm with live Google data):** live best-sunday-brunch top 10 is Frontier, 66 Diner, Vic's Daily Cafe, Owl Cafe, Sunnyside Up, Monroe's, Central Grill and Coffee House, Church Street Cafe, The Grove, Weck's. Web brunch listings name places NOT on that list: The Shop Breakfast and Lunch (4.7/161), The Daily Grind (4.5/199), The Chancla ABQ, Smothered Brunch — only Sunnyside Up recurs. That is 4 plausible new names. Caution: "best brunch" and "best sunday brunch" are near-synonyms and most ABQ brunch happens on Sunday, so the Google-ranked list may converge more than web listings suggest; the 3+ new-names test decides. Build ONLY if the Google-ranked top 10 differs by 3+ names from the Sunday-brunch page; otherwise skip as a duplicate. Do NOT use web-list ratings as Google figures — they are only for the overlap call. Row 13 (best brunch places, KD 46, vol 10) is the SAME intent — build at most one brunch page, never both. |
| 3 | best breakfast places in albuquerque (KD 37, vol 40) | best-breakfast-albuquerque (live 200) |
| 3a | **BREAKFAST PLACES VERDICT 2026-12-06 ~18:35 PKT — LEANS BUILDABLE, borderline (builder to confirm with live Google data):** live best-breakfast top 10 is Frontier, El Modelo, 66 Diner, Vic's Daily Cafe, The Original Cocina Azul, Mac's La Sierra, Owl Cafe, Sunnyside Up, Barelas Coffee House, Monroe's. Web breakfast listings name places NOT on that list: The Daily Grind (4.5/199), The Shop Breakfast and Lunch (4.7/161), The Chancla ABQ, Village Inn — only Sunnyside Up recurs. That is 4 plausible new names. Caution: "best breakfast places" and "best breakfast" are near-synonyms, so the Google-ranked list may converge more than web listings suggest; the 3+ new-names test decides. Build ONLY if the Google-ranked top 10 differs by 3+ names from the breakfast page; otherwise skip as a duplicate. Row 14 (best breakfast spots, KD 49) is the SAME intent — build at most one of breakfast / breakfast places / breakfast spots, never more. Do NOT use web-list ratings as Google figures — they are only for the overlap call. |
| 4 | best coffee shops albuquerque (KD 0, vol 40) | best-coffee-in-albuquerque (live 200) |
| 4a | **COFFEE SHOPS VERDICT 2026-12-04 ~14:30 PKT — LEANS BUILDABLE (builder to confirm with live Google data):** live best-coffee top 10 is Zendo, Little Bear, Cutbow, Java Joe's, Michael Thomas, Amalie, Bike In, Blackbird, Humble, Trifecta. Web "best coffee shops" lists (Visit Albuquerque, My Coffee Explorer, Albuquerque Insider, Corner Coffee Store, CoffeeStuds) name many shops NOT on that list: The Brew, Sueños Coffee Co., Castle Coffee, Café es Amor, New Mexico Piñon Coffee, Meraki, Red Rock Roasters, Slow Burn Coffee Roasters, LazyDaze, Remedy Coffee ABQ, Espresso Fino, Curious Toast Cafe, Moka Joe's, Golden Crown Panaderia, Kashmir Coffee Lounge. Overlap is real (Zendo, Little Bear, Cutbow, Humble, Trifecta, Bike In recur) but NOT ~100%: 6+ plausible new names exist. Build ONLY if the Google-ranked top 10 differs by 3+ names from the coffee page; otherwise skip as a duplicate. Do NOT use web-list mentions as Google figures — they are only for the overlap call. |
| 5 | best burgers in albuquerque (KD 45, vol 80) | best-hamburger-in-albuquerque (live) |
| 5a | **BURGERS VERDICT 2026-12-04 ~15:30 PKT — LEANS BUILDABLE (builder to confirm with live Google data):** live best-hamburger top 10 is Dog House Drive In, Whataburger, Grassburger, Laguna Burger, Burger King, Twisters Burgers and Burritos, Freddy's, Bob's Burgers, Urban Hotdog Company, Rex's Hamburgers. Web "best burgers" lists (PlanetBurger, DecorHint, Albuquerque Bites, All American Atlas, Family Destinations Guide, DoorDash) name many shops NOT on that list: 66 Diner, Blake's Lotaburger, 5 Star Burgers, Holy Burger, The Grill, Nob Hill Bar & Grill, Frontier Restaurant, Range Cafe, Fork & Fig, Stackers Burger Co., Duran Central Pharmacy, Owl Café, Lucky Goose, Phat Stax Burgers, The Grove Cafe, The Standard Diner, Cowgirl BBQ, Library Bar & Grill. Only Laguna Burger, Bob's Burgers and Freddy's recur, so overlap is NOT ~100%: 6+ plausible new names exist, and Blake's Lotaburger is a major ABQ chain likely to rank high on Google. Build ONLY if the Google-ranked top 10 differs by 3+ names from the hamburger page; otherwise skip as a duplicate. Do NOT use web-list mentions as Google figures — they are only for the overlap call. Note: the green-chile-cheeseburger page is dish-specific, not the same intent. |
| 6 | best massage albuquerque (KD 47, vol 20) | best-massage-therapist-albuquerque (live 200, batch CQ) |
| 6a | **MASSAGE VERDICT 2026-12-04 ~17:35 PKT - LEANS BUILDABLE (builder to confirm with live Google data):** live best-massage-therapist top 10 is Oriental Health Spa, Placidity, Happy ZenMassage, Loves Healing Touch, Pegasus, Asian Massage Spa, Downtown Massage, Massage Envy, Desert Dream, LUMEN. Web best massage / best spas lists (BestInHood Oct 2026, ThreeBestRated, Best of the Southwest) name many NOT on that list: Betty's Bath and Day Spa (4.6/1,193 - alone likely to top a Google-ranked list), MOC Head Spa (4.8/644), Dynasty Day and Med Spa (4.9/318), Tamaya Mist Spa, The Back Porch Day Spa, The Remedy Day Spa, Green Reed Spa at Sandia, Hacienda Spa at Los Poblanos, The Spa at Chaco, Natural Elements, Le Reve. Only Loves Healing Touch and Downtown Massage recur, so overlap is NOT ~100%: 6+ plausible new names. Intent differs too: best massage searchers want spas/places, not individual therapists. Build ONLY if the Google-ranked top 10 differs by 3+ names from the massage-therapist page; otherwise skip as a duplicate. Do NOT use web-list ratings as Google figures - they are only for the overlap call. |
| 7 | best golf courses albuquerque (KD 15, vol 20) | best-public-golf-courses-in-albuquerque (live 200) |
| 7a | **GOLF COURSES VERDICT 2026-12-04 ~16:30 PKT — LEANS BUILDABLE (builder to confirm with live Google data):** live best-public-golf-courses top 9 is Sandia, Arroyo del Oso, Paradise Hills, Ladera, Los Altos, Puerto del Sol, Isleta, UNM Championship, UNM North. Web "best golf courses" lists (Visit Albuquerque, The Course Rankings Bernalillo County, R1 Real Estate Pros, Albuquerque Insider) name courses NOT on that list: Paa-Ko Ridge Golf Club (Sandia Park, Golf Digest top-20 public in the US), Twin Warriors Golf Club, Santa Ana Golf Club, plus private clubs Albuquerque Country Club, Tanoan Country Club and Canyon Club at Four Hills. That is 6 plausible new names, and Paa-Ko alone would likely top a Google-ranked list. Build ONLY if the Google-ranked top 10 differs by 3+ names from the public-golf-courses page; otherwise skip as a duplicate. Caution: Paa-Ko is in Sandia Park (East Mountain, Bernalillo County), not Albuquerque city limits — the builder must check it has an Albuquerque-area Google profile before including it, and private clubs may have thin/no Google ratings. Do NOT use web-list mentions as Google figures — they are only for the overlap call. Row 18 (best golf course, singular, KD 54) is the SAME intent — build at most one golf-courses page, never both. |
| 8 | best burrito albuquerque (KD 0, vol 20) | best-breakfast-burrito-albuquerque (live) |
| 8a | **BURRITO VERDICT 2026-12-06 ~18:35 PKT — LEANS BUILDABLE, borderline (builder to confirm with live Google data):** live best-breakfast-burrito top 10 is Frontier, El Modelo, Sadie's, The ORIGINAL Cocina Azul, Golden Pride, Barelas Coffee House, Monroe's, Weck's, Garcia's Kitchen, Range Cafe Wyoming. Web burrito listings name places NOT on that list: Stripes Burritos, Bandido Hideout, El Sabor De Juarez, Barbacoa El Primo, Twisters — only Frontier recurs. That is 4-5 plausible new names. Caution: in ABQ most burrito searchers mean breakfast burritos, so a general-burrito Google list may be dominated by the breakfast-burrito names; the 3+ new-names test decides. Build ONLY if the Google-ranked top 10 differs by 3+ names from the breakfast-burrito page; otherwise skip as a duplicate. Do NOT use web-list ratings as Google figures — they are only for the overlap call. |
| 9 | best street tacos in albuquerque (KD 42) | best-tacos-in-albuquerque (live 200) |
| 9a | **STREET TACOS VERDICT 2026-12-06 ~18:35 PKT — LEANS BUILDABLE, strongest of this batch (builder to confirm with live Google data):** live best-tacos top 10 is El Modelo, La Guelaguetza, El Paisa Taqueria, Taqueria Mexico, La Reforma, La Salita, RioTacos, Miches, Don Choche, Torres Birria. Web street-taco listings name places NONE of which are on that list: Barbacoa El Primo, Tacos El Muchacho Alegre, Sanchez Tacos Number 3, Tacos la Mordida, Taco Mex Garcia, Los Alebrijes, Perico's Tacos and Burritos. That is 7 plausible new names, and street tacos are a distinct subset (food trucks and small taquerias) rather than a re-rank of the tacos list. Build ONLY if the Google-ranked top 10 differs by 3+ names from the tacos page; otherwise skip as a duplicate. Do NOT use web-list mentions as Google figures — they are only for the overlap call. |
| 10 | best date night restaurants in albuquerque (KD 38) | best-romantic-restaurants-albuquerque (live 200) |
| 10a | **DATE NIGHT VERDICT 2026-12-04 ~17:35 PKT - LEANS BUILDABLE (builder to confirm with live Google data):** live best-romantic-restaurants top 10 is Vernon's Speakeasy, Seasons 52, Los Poblanos, Ruth's Chris, The Grove, M'Tucci's, Farina, High Noon, Triana, Farm and Table. Web best date night lists (Albuquerque Insider, Bottger, TravelRegrets) name many NOT on that list: Mesa Provisions, The Artichoke Cafe, Campo at Los Poblanos, D.H. Lescombes Winery and Bistro, Antiquity Restaurant, Mas Tapas y Vino, Frenchish, Scalo, Savoy Bar and Grill, Ranchers Club, El Pinto, Jinja, Ten 3, Seared, Apothecary Lounge. Only Farm and Table, High Noon, Triana and Seasons 52 recur, so overlap is NOT ~100%: 5+ plausible new names. Build ONLY if the Google-ranked top 10 differs by 3+ names from the romantic page; otherwise skip as a duplicate. Caution: date-night and romantic are near-synonyms in intent, so the Google-ranked list may converge more than the web lists suggest - the 3+ new-names test is the deciding check. Do NOT use web-list mentions as Google figures. |
| 11 | best local food in albuquerque (KD 3) | best-places-to-eat-in-albuquerque (live 200, vol 350) |
| 11a | **LOCAL FOOD VERDICT 2026-12-06 ~19:35 PKT — LEANS BUILDABLE, borderline (builder to confirm with live Google data):** live best-places-to-eat top 10 is Fogo de Chão, Frontier, Twin Peaks, Texas Roadhouse, El Modelo, Pappadeaux, El Pinto, 66 Diner, Sadie's, Mac's La Sierra. Web local-food listings name places NOT on that list: Cocina Azul, Cervantes, El Patio, Barbacoa El Primo — only Frontier recurs. That is 4 plausible new names. Caution: "local food" is a vague, generic intent that largely means the same as "places to eat", so a Google-ranked list may converge on Frontier / El Modelo / Sadie's; the 3+ new-names test decides. Build ONLY if the Google-ranked top 10 differs by 3+ names from the places-to-eat page; otherwise skip as a duplicate. Do NOT use web-list ratings as Google figures — they are only for the overlap call. |
| 12 | best places to eat in albuquerque old town (KD 3) | best-restaurants-old-town-albuquerque (live 200) |
| 12a | **OLD TOWN VERDICT 2026-12-06 ~19:35 PKT — LEANS BUILDABLE, borderline (builder to confirm with live Google data):** live best-restaurants-old-town top 10 is Cocina Azul, Church Street Cafe, Los Compadres, D.H. Lescombes, High Noon, Antiquity, Sixty-Six Acres, Duran Central Pharmacy, Tablao Flamenco, Ben Michaels. Web Old Town listings name places NOT on that list: Gobble This (308 San Felipe St NW, Salvadoran, 5.0/60), Seared Bistro (119 San Pasquale Ave SW, 4.9/50), Central Grill and Coffee House (2056 Central Ave SW, 4.9/214) — only Antiquity, High Noon and Church Street recur. That is exactly 3 plausible new names, so it only just meets the 3+ test. Caution: Old Town is a small area with a finite restaurant set, so the Google list may converge; also verify Central Grill is Old Town (it sits just south-west of it). Build ONLY if the Google-ranked top 10 differs by 3+ names from the restaurants-old-town page; otherwise skip as a duplicate. Do NOT use web-list ratings as Google figures — they are only for the overlap call. |
| 13 | best brunch places in albuquerque (KD 46, vol 10) | best-sunday-brunch-albuquerque (live 200) — SAME INTENT as row 2 (brunch), build at most one; see row 2a. |
| 14 | best breakfast spots albuquerque (KD 49) | best-breakfast-albuquerque (live 200) — SAME INTENT as rows 3/3a (breakfast places), build at most one of the three; see row 3a. |
| 15 | best burger places in albuquerque (KD 55) | best-hamburger-in-albuquerque (live) — SAME INTENT as row 5 (burgers), build at most one; see row 5a. |
| 16 | best pizza place in albuquerque (KD 56, vol 10) | best-pizza-albuquerque (live locally, 404 live — in stalled push) — SAME INTENT as the pizza page already built in the CU-DJ push; do NOT build a second pizza page. |
| 17 | best barber shop in albuquerque (KD 42) | best-barber-in-albuquerque (live) |
| 17a | **BARBER SHOP VERDICT 2026-12-06 ~19:35 PKT — LEANS BUILDABLE (builder to confirm with live Google data):** live best-barber top 10 is Legends, Fade Station, Top Tier, Ace, Fate, Jesse's, Goodfellas, Fonzy's, Shaves And Fades, Marz. Web barber-shop lists (WiseBarber, MensHaircuts, Fresha) name many NOT on that list: The Chemist Barbershop, EDo's Barber Shop, VIP Barber Lounge, Fade Factory Barbershop, The Barbers Shop, Zeke's Classic Edge — only Fate, Marz, Fonzy's, Ace, Fade Station and Goodfellas recur. That is 6 plausible new names. Build ONLY if the Google-ranked top 10 differs by 3+ names from the barber page; otherwise skip as a duplicate. Do NOT use web-list mentions as Google figures — they are only for the overlap call. |
| 18 | best golf course in albuquerque (KD 54, vol 20) | best-public-golf-courses-in-albuquerque (live 200) — SAME INTENT as row 7 (golf courses), build at most one; see row 7a. |
| 19 | best breweries with food in albuquerque (KD 36) | best-breweries-in-albuquerque (live) |
| 19a | **BREWERIES WITH FOOD VERDICT 2026-12-04 ~17:35 PKT - LEANS BUILDABLE (builder to confirm with live Google data):** live best-breweries top 10 is La Reforma, Nexus, Quarter Celtic, Bombs Away, Marble, Brew Lab 101, Ex Novo, La Cumbre, The 377, Bow and Arrow. Web breweries with food / with a kitchen lists (Chef Denise, Today in ABQ updated 2026-12-02, Albuquerque Insider, Visit Albuquerque) name many NOT on that list: Canteen Brewhouse, Rio Bravo Brewing, Bosque Brewing, Starr Brothers Brewing, Dripline Brewery, Steel Bender Brewyard, Ponderosa Brewing, Boxing Bear Brewing, Tractor Brewing Nob Hill, JUNO Brewery, Hops Brewery, Turtle Mountain, Kaktus, Flix Brewhouse, Brekki Brekki. Only Nexus, La Reforma, Quarter Celtic, Marble and The 377 recur, so overlap is NOT ~100%: 6+ plausible new names, and this is a filtered subset (kitchen on premises) with distinct intent, not a re-rank of the same list. Build ONLY if the Google-ranked top 10 differs by 3+ names from the breweries page; otherwise skip as a duplicate. Do NOT use web-list mentions as Google figures - they are only for the overlap call. |

## SKIP — decided, do not build as separate pages

- best psychologist in albuquerque (KD 0) — deleted 2026-12-03, kept clinical psychologists.
- best personal injury lawyers albuquerque (KD 0) — deleted 2026-12-03, kept motorcycle accident lawyer.
- best food / best food places / best dinner restaurants / best lunch in albuquerque (KD 1/1/1/4) — deleted 2026-12-03, kept best places to eat (vol 350, KD 1).
- best nail salons (KD 57), best tattoo shops (KD 57), best car repair (KD 58), best roofing company (KD 60) — duplicates triaged 2026-12-03 (pedicure / tattoo artist / auto repair / roofing).
- best optometrist albuquerque (KD 55) — skipped 2026-12-02, 8/10 same as eye doctor page.
- best family law attorney in albuquerque (KD 69) — pair decision 2026-12-03: build divorce attorney only (vol 80 vs 20).
- best roofers in albuquerque (KD 38) — page deleted, roofing kept (live-verified 404, 2026-12-03).
- best green chili burger / best green chile cheeseburger (KD 0/1) — same as live best-green-chili-cheeseburger-in-albuquerque.
- best steak house in albuquerque (KD 1, vol 20) — same as live best-steakhouse-in-albuquerque.
- best mexico roofers albuquerque (KD 33) — typo keyword ("mexico" for "new mexico"), no such intent.
- best personal injury lawyersin albuquerque (KD 41) — typo keyword ("lawyersin"), skip.
- best schools / charter school / private school / private elementary schools / middle school (KD 1/1/54/22/0) — same no-Google-ratings problem as elementary/high schools; see pending decisions.

## PENDING DECISIONS — needs the user, do not build meanwhile

- best elementary schools in albuquerque (KD 0, vol 80) + best high schools in albuquerque (KD 0, vol 50): NO Google ratings exist for any ABQ school (verified 2026-12-01). Publish with Places figures honestly labelled, or skip — user has not decided.
- best dentist albuquerque journal: GS Dental merge decision pending (user, 2026-11-29).
- WebP conversion (319 photos, 23 MB to 11 MB) — script ready, decision pending.
- Google Search Console TXT verification — still needs the user to paste the verification value.

## What this wave is worth

- Push spot-checked 2026-12-06 ~18:32 PKT (13:32 UTC, non-www URLs): ALL 15 CU-DJ pages still return 404 (winery, seo services, movers, preschools, microblading, pizza, therapist, rv parks, pedicure, med spa, neuropsychologists, property management, indian food, vet, orthodontist). Nothing changed since the 16:29 PKT push reminder today — do not re-nag the user.
- Realistically 4–7 of the 19 BUILD-CHECK items will survive the overlap call
  (most likely survivors: steak — LEANS BUILDABLE, see row 1a — coffee
  shops — LEANS BUILDABLE, see row 4a — and burgers — LEANS BUILDABLE, see
  row 5a, added 2026-12-04 ~15:30 PKT — plus golf courses — LEANS BUILDABLE,
  see row 7a, added 2026-12-04 ~16:30 PKT — plus massage — LEANS BUILDABLE,
  see row 6a — date night — LEANS BUILDABLE, see row 10a — and breweries
  with food — LEANS BUILDABLE, see row 19a, all three added 2026-12-04
  ~17:35 PKT — plus brunch — LEANS BUILDABLE borderline, see row 2a —
  breakfast places — LEANS BUILDABLE borderline, see row 3a — burrito —
  LEANS BUILDABLE borderline, see row 8a — and street tacos — LEANS
  BUILDABLE, strongest of the batch, see row 9a, all four added 2026-12-06
  ~18:35 PKT — plus local food — LEANS BUILDABLE borderline, see row 11a —
  Old Town — LEANS BUILDABLE borderline, see row 12a — and barber shop —
  LEANS BUILDABLE, see row 17a, all three added 2026-12-06 ~19:35 PKT).
  **All 19 BUILD-CHECK rows now have a verdict — none lack one.** The DK wave
  is now 14 leans buildable, but brunch / breakfast places / burrito / local
  food / Old Town are borderline near-synonyms of live pages, so expect the
  DK wave to be small in practice. Rows 13, 14, 15, 16 and 18 are same-intent
  duplicates of decided rows (brunch, breakfast places, burgers, pizza in the
  stalled push, golf courses) — build at most one per intent, never both.
- After that, the pipeline's next real growth is the 894 no-KD pages. The
  builder should pick the next 10–12 from high-intent, low-overlap
  categories (Home Services 104 queued, Beauty and Wellness 67, Shopping
  and Gifts 61, Legal 53, Cars 48) and triage each against live pages the
  same way before building, to keep the 30+/day pace without duplicates.
