# Batch AG research — Best Assisted Living + Best Cancer Hospital in Albuquerque

Prepared 2026-11-29 (research stage, not yet built into batch-ag.json).
Site is at 59 pages / 577 businesses (batches M-AF live). Queue: 59 done,
755 queued, 3 skipped.

- Keyword 1: `best assisted living in albuquerque`
  Slug: `best-assisted-living-in-albuquerque`
  Category: Doctors and Health
- Keyword 2: `best cancer hospital in albuquerque`
  Slug: `best-cancer-hospital-in-albuquerque`
  Category: Doctors and Health

Queue status: both `queued` in data/publish-queue.json. The four keywords
ahead of assisted living in the queue are NOT actionable: best dentist
albuquerque journal (stays queued pending the GS Dental merge decision),
best family practice doctors (skipped, near-duplicate of batches P/R),
best implant dentist (skipped, duplicate of batch N + dentist pages),
best 24 hour pharmacy (skipped, no Albuquerque pharmacy verifiably open
24 hours). Assisted living is therefore the next page to build.

Method (same as earlier batches): rank by score = rating x log10(review
count + 1), one consistent review source — Google, as on the live pages
("using public reviews from Google"). Providers with no Google rating are
listed last as "No rating yet".

## WARNING — do not use places-backend, snippet or aggregator ratings for ranking

On batch AD the places backend returned JumpStart 4.9/33, but the
published page (live Google pull) shows 4.5/8. Pull every rating +
review count live from Google Maps at build time, and record the pull
date. Aggregator figures below are leads only — and they already drift:
Avista is 4.6/56 on Ultimate Senior Resource (Nov 2026) but 4.7/56 on
MyLivingChoice; Morada Quintessence is 4.6/123 on USR but 4.6/120 on
MyLivingChoice.

## Page 1 — Best Assisted Living in Albuquerque

Scope: communities offering assisted living in Albuquerque (city limits
only). Memory care offered alongside assisted living is a service field,
not a separate scope. Independent-living-only communities are NOT in
scope; neither are affordable senior apartment blocks, placement
agencies, or small memory-care-only homes unless they advertise
assisted living.

### The 10 large communities (Ultimate Senior Resource, Nov 2026)

Ultimate Senior Resource ranks these 10 by Google rating weighted by
review count, among communities with at least 10 reviews, ratings as of
November 2026 (https://ultimateseniorresource.com/states/new-mexico/albuquerque/assisted-living).
Provisional scores below use score = rating x log10(count + 1) on those
figures — re-verify every figure live at build; the order will move.

| Community | Address | Phone | Google rating (USR, Nov 2026) | Provisional score |
|---|---|---|---|---|
| Morada Quintessence | 7101 Eubank Blvd NE, 87122 | (505) 317-2631 | 4.6 (123) | 9.63 |
| Avista Senior Living Albuquerque | 3920 Juan Tabo Blvd NE, 87111 | (505) 209-3281 | 4.6 (56) | 8.08 |
| The Watermark at Cherry Hills | 6901 San Vicente Ave NE | (505) 445-9200 | 4.5 (112) | 9.24 |
| MorningStar of Albuquerque | 8051 Palomas Ave NE, 87109 | (505) 552-4371 | 4.4 (51) | 7.55 |
| Morada Albuquerque | 1620 Indian School Rd NE | (505) 317-5633 | 4.1 (104) | 8.29 |
| Palmilla Senior Living | 10301 Golf Course Rd NW | unknown — pull live | 4.1 (59) | 7.29 |
| The Woodmark at Uptown | 7201 Prospect Pl NE | (505) 881-0120 | 4.0 (69) | 7.38 |
| Brookdale Tramway Ridge | 4910 Tramway Ridge Dr NE | (505) 271-9600 | unknown — pull live | — |
| Brookdale Valencia | 300 Valencia Dr SE | (505) 260-8100 | unknown — pull live | — |
| Villa Pacifica | address unknown — pull live | unknown — pull live | unknown — pull live | — |

Operators: Brookdale (Tramway Ridge + Valencia), Discovery Management
Group (Morada Albuquerque + Morada Quintessence), Avista, MorningStar,
Villa Pacifica (Pacifica Senior Living), Woodmark (Senior Lifestyle),
Palmilla (Spectrum Retirement Communities), Watermark (Watermark
Retirement Communities). 7 of the 10 also offer memory care; 2 also
offer independent living.

### Strong extra candidate NOT on the USR list — verify at build

| Community | Address | Phone | Website | Google rating (lead only) |
|---|---|---|---|---|
| Amaran Senior Living | 9100 Holly Ave NE, 87122 | (505) 436-1271 (places) / (505) 932-7766 (resident line, seniors.fyi) — verify which is the public contact | https://www.amaranseniorliving.com/ | 4.8 (89) per bestinhood Oct 2026 — provisional score 9.38, would rank near the top |

Amaran is assisted living + memory care, 72 apartments, Montessori-based,
New Mexico's first intergenerational Montessori-designed senior community,
shares a campus with Montessori ONE Academy. Pricing lead (memorycare.com):
assisted living from $4,545/mo, memory care $6,595/mo — verify on its own
site before publishing any price. If its live Google figure holds, it
displaces one of the USR 10 and the page still has a clean top 10.

### Alternates / scope checks (pull live Google figures; include only if they advertise assisted living)

- The Village at Alameda — 8810 Horizon Blvd NE, 87113. Assisted living.
  Caring.com 4.8 (15 reviews). Google figure unknown — pull live.
- La Vida Llena — 10501 Lagrima de Oro Rd NE, 87111. CCRC offering
  assisted living + memory care + independent living + nursing home.
  CareScout score 8.6/10 (proprietary, NOT Google). Verify it has a
  distinct assisted-living Google listing before including.
- Manzano del Sol Village (Good Samaritan Society) — 5201 Roma Ave NE.
  Phone (505) 262-2311. Verify it offers assisted living (largely
  independent living) before including.
- Sandia Senior Suites — 303 San Mateo Blvd NE. Phone (505) 358-4970.
  Own site says assisted living. Google figure unknown — pull live.
- BeeHive Homes of New Mexico — 4811 Hardware Dr NE. Phone
  (505) 221-6400. Places figure 5.0 (12). Small home-style care; low
  review count caps its score (~5.6). Alternate only.
- Albuquerque Grand Senior Living — 1501 Tijeras Ave NE. Phone
  (505) 842-1972. Places figure 4.5 (6). Alternate only.
- Sandia Vista Senior Living — 500 Paisano St NE. 4.8 (148) per
  bestinhood Oct 2026, but described as a retirement community with
  independent-style living — verify assisted living before including;
  default exclude if it is independent living only.

### EXCLUDE — same-name / wrong-scope traps

- NestBeyond (6000 Uptown Blvd NE Ste 490) — a senior-care placement
  agency, NOT a community. Exclude.
- Vineyard 55 Plus Community (6118 Edith Blvd NE) — 55+ independent
  community, not assisted living. Exclude.
- El Paseo Apartments (301 El Pueblo Rd NW) and Ed Romero Terrace
  (8100 Central Ave SE) — affordable senior apartment blocks, not
  assisted living. Exclude.
- Bear Canyon Estates (4440 Morris St NE) — independent living per
  A Place for Mom / Caring.com, even though one aggregator lists
  assisted living too. Default exclude unless its own site advertises
  assisted living.
- Atria Vista del Rio — the OLD name for Morada Albuquerque (same
  address, 1620 Indian School Rd NE). List ONCE as Morada Albuquerque.
- Brookdale Place of Albuquerque (4900 Tramway Ridge Dr NE) — same
  community as Brookdale Tramway Ridge (4910 Tramway Ridge). List once.
- Tender Heart Assisted Living (4308 Tulane Dr NE), Haven Care
  (3500 Comanche Rd NE), Wellesley Care Home (3209 Wellesley Ct NE) —
  small memory-care / residential care homes. Include only if they
  advertise assisted living and have a verifiable Google listing.
- Rio Rancho communities (e.g. MorningStar of Rio Rancho) — outside
  Albuquerque city limits. Exclude.

### Phone conflict to resolve at build

Morada Albuquerque: Ultimate Senior Resource lists (505) 317-5633,
the places result lists (505) 242-3370 (likely the old Atria number).
Verify the current public number on the community's own site / Google
listing; do not publish both.

### Honest-drawback material (from real reviews — verify, do not invent)

- Morada Quintessence: a significant minority of Google reviews report
  slow response to call buttons, missed medications, night understaffing,
  safety incidents and billing disputes, against a majority praising clean
  facilities, warm staff, good food and activities (MyLivingChoice
  summary of its Google reviews, Nov 2026).
- Avista: a handful of reviews raise understaffing, missing belongings
  and billing/accounting problems, mostly tied to periods under corporate
  (Brookdale) ownership (MyLivingChoice summary).
- Bear Canyon (if ever in scope): recent reviews raise staffing changes,
  maintenance responsiveness, rent increases and one security incident.

### Pricing context for the FAQ (state-level figures, not per-community prices)

- New Mexico statewide median for assisted living: $5,950/month
  (CareScout Cost of Care Survey 2025, via Ultimate Senior Resource).
- Albuquerque average: about $5,450/month (Genworth Cost of Care Survey,
  via seniorcarehomes.com).
- MorningStar of Albuquerque: estimated from $4,500/mo (CareScout).
- Each community quotes its own rates; do not present a state figure as
  a community's price.

## Page 2 — Best Cancer Hospital in Albuquerque

THIN POOL WARNING: only four distinct cancer hospitals / cancer centers
are verifiable in Albuquerque. Do NOT pad the list with general hospitals
that merely have an oncology department, or with individual oncologists
(they belong on doctor pages). LASIK (9) / neurosurgeon (7) precedent
applies: publish the verified count and say so. If the build step finds
the pool is really 4, the page is a 4-entry page.

| Facility | Address | Phone | Website | Google rating (lead only — re-verify live) |
|---|---|---|---|---|
| UNM Comprehensive Cancer Center | 1201 Camino de Salud NE, 87102 | (505) 272-4946 | https://unmhealth.org/cancer/ | unknown — pull live |
| Lovelace Cancer Center | 4650 Jefferson Ln NE, 87109 (radiation oncology); medical oncology at 715 Dr Martin Luther King Jr Ave NE; main oncology at 601 Dr MLK Jr Ave NE | (505) 727-7900 (radiation) / (505) 727-3040 (medical oncology) | https://lovelace.com/location/entity522/ | unknown — pull live; list the center ONCE, not once per address |
| Presbyterian Kaseman Hospital | 8300 Constitution Ave NE | (505) 291-2000 | https://www.phs.org/kaseman-hospital | 3.2 (62) places figure — re-verify live |
| New Mexico Cancer Center | 4901 Lang Ave NE, 87109 | (505) 842-8171 | https://nmcancercenter.org/ | 4.9 (58) places figure — re-verify live |

Notes:
- UNM Comprehensive Cancer Center is New Mexico's only NCI-designated
  Comprehensive Cancer Center (one of 57 in the US) and the state's
  official cancer center — the natural #1 context, but ranking is still
  by the stated Google score formula, not by designation.
- UNM Cancer Research Facility (2325 Camino de Salud) is a research
  facility, not a treatment hospital — exclude.
- Lovelace's three oncology addresses are one center; list once with
  the Jefferson Ln address as primary and the others as service locations.
- Presbyterian Hospital main campus and Lovelace Medical Center are
  general hospitals with oncology services, not cancer hospitals —
  default exclude; include only if the build step verifies a distinct
  cancer-hospital Google listing for them.
- Emails: hospital contact emails are rarely published per facility;
  expect mostly null — do not guess addresses (same rule as all batches).

## Open items for the build step (main agent)

1. Pull live Google rating + review count for all assisted-living
   candidates (the USR 10 + Amaran + alternates), rank by
   rating x log10(count+1), keep the top 10. Re-verify every figure
   above live — do not trust snippets or aggregators.
2. Same for the cancer-hospital candidates; publish the verified count
   (likely 4) and say so on the page.
3. Real review quotes per entry (Google, 1-2 each), 80-120 word
   write-ups with one honest drawback, services/amenities, care levels
   (assisted living / memory care / independent living / respite),
   pricing only where the community's own site publishes it.
4. Emails (emails-batch-ag.json): find a real contact email per
   community, null where none is published. Do not guess addresses.
   Senior-living communities often publish only a phone/form — expect
   many nulls (same as the AF apartments page, 0/10).
5. Photos: one real photo per community (own site / Google listing).
   No-crop rule applies automatically via build.py (biz-photo--full).
   PIPELINE LESSON (batch AF): wire every found photo's image_url into
   batch-ag.json — manifest entries alone do not show a photo.
6. Medical note: both pages carry the standard note that rankings are
   based on public reviews, not professional endorsement.
7. Then: build batch-ag.json + articles-batch-ag.json, rebuild, upload
   new photos to R2, push, verify live pages + sitemap, and update
   data/publish-queue.json (mark both done, batch ag) — publish-queue.md
   is stale (still says 55 done) and should be regenerated from the JSON.

## Sources (checked 2026-11-29)

- https://ultimateseniorresource.com/states/new-mexico/albuquerque/assisted-living
  (10 communities, Google ratings as of Nov 2026, updated Nov 5 2026)
- browser.search "best assisted living Albuquerque New Mexico reviews
  Google rating", "top rated assisted living facilities Albuquerque NM
  senior living", "Brookdale Pacifica Atria MorningStar assisted living
  Albuquerque", "assisted living Albuquerque The Village / La Vida Llena /
  Bear Canyon / Amaran reviews", "Morada Quintessence Avista Senior
  Living Albuquerque Google rating reviews", "Amaran Senior Living
  Albuquerque 9100 Holly Ave phone website", "best cancer hospital
  Albuquerque UNM Comprehensive Cancer Center Presbyterian reviews",
  "New Mexico Cancer Center Albuquerque Lovelace cancer care hospital
  address" — place records with addresses, phones, hours, categories
  and (where shown) ratings, as tabulated above.
- https://www.bestinhood.com/albuquerque/personal-services/best-retirement-homes-in-albuquerque/
  (Oct 2026: Sandia Vista 4.8/148, Morada Quintessence 4.6/123,
  Amaran 4.8/89, Watermark 4.5/112)
- https://www.mylivingchoice.com/property/morada-quintessence and
  /property/avista-senior-living-albuquerque (Google figures + review
  summaries, incl. the care-lapse and understaffing drawback material)
- https://www.carescout.com/assisted-living/new-mexico/albuquerque/morning-star-of-albuquerque
  (MorningStar, 8051 Palomas Ave NE, from $4,500/mo)
- https://www.amaranseniorliving.com/ and
  https://www.amaranseniorliving.com/senior-living-at-amaran/
  (Amaran: Montessori-based, 72 apartments, intergenerational campus)
- https://unmhealth.org/cancer/ and
  https://unmhealth.org/cancer/appointments/find-us.html (UNM CCC,
  1201 Camino de Salud NE, (505) 272-4946, NCI-designated)
- https://lovelace.com/services/oncology/ (Lovelace Cancer Center
  locations) and https://nmcancercenter.org/ (4901 Lang Ave NE)
- data/publish-queue.json (both keywords queued; 59 done / 755 queued /
  3 skipped; journal keyword pending GS Dental decision)
