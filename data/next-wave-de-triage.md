# Next wave triage — KD 57–69 (after the 23-article CS–DD push)

Prepared: 2026-12-03 ~10:25 PKT by proactivity research (stage 1).
Source of truth checked: `data/low-kd-order.json` (191 KD-covered pages),
`data/publish-queue.json` (status per slug), `public/` dirs (live pages),
`data/batch-{cs..dd}.json` (the 23 pending articles).

## Context

- The 23-article CS–DD wave is built and waiting on the user's push.
  Push reminder already delivered 2026-12-03 09:32 PKT; site still 178 pages.
  Do NOT re-run the push from background work (push chunk 1 is dead; only
  re-run in a user-present turn).
- The 04:32 PKT message promised the next wave (KD 57–69) with an overlap
  check before building. This file IS that overlap check.
- Low-KD order indices 174–190 are the last KD-covered pages (191 total).
  After this wave, publishing order falls back to the 559 queued pages
  with no KD data.

## BUILD — 11 pages, in low-KD order

| # | Keyword (slug) | KD | Vol | Note |
|---|---|---|---|---|
| 1 | best hair salon albuquerque (`best-hair-salon-albuquerque`) | 58 | – | No live clash. Live `best-barber-in-albuquerque` is a different trade. |
| 2 | best med spa in albuquerque (`best-med-spa-in-albuquerque`) | 60 | 20 | Build with scope check: live `best-spa-in-albuquerque` exists. Med spa = Botox/fillers/laser; keep the list to medical spas only, not day spas. |
| 3 | best neuropsychologists in albuquerque (`best-neuropsychologists-in-albuquerque`) | 61 | 30 | Build with scope check: live `best-clinical-psychologists-in-albuquerque` + pending psychiatrist exist. Neuropsych is a distinct specialty; verify the top 10 are not just the clinical-psych list again before publishing. |
| 4 | best dog groomers in albuquerque (`best-dog-groomers-in-albuquerque`) | 61 | – | No live clash. Dog boarding (live) and dog training (pending) are different services. |
| 5 | best property management companies in albuquerque (`best-property-management-companies-in-albuquerque`) | 63 | 40 | No live clash. |
| 6 | best casino in albuquerque (`best-casino-in-albuquerque`) | 63 | 30 | No live clash. |
| 7 | best divorce attorney albuquerque (`best-divorce-attorney-albuquerque`) | 64 | 80 | Build THIS one of the pair. Vol 80 vs family law vol 20. |
| 8 | best indian food in albuquerque (`best-indian-food-in-albuquerque`) | 64 | – | No live clash. |
| 9 | best vet in albuquerque (`best-vet-in-albuquerque`) | 65 | – | No live clash. Only pet-adjacent live page is pet stores (different). Aliases cover veterinarian/vets. |
| 10 | best orthodontist in albuquerque (`best-orthodontist-in-albuquerque`) | 67 | 70 | No live clash. Live dentist + family dentist pages are general dentistry; orthodontists are specialists with different practices. |
| 11 | best car detailing in albuquerque (`best-car-detailing-in-albuquerque`) | 68 | – | No live clash. Live car wash is a different service. |

Suggested batch pairing (2 per batch, after DD): DE hair salon + med spa;
DF neuropsychologists + dog groomers; DG property management + casino;
DH divorce attorney + indian food; DI vet + orthodontist; DJ car detailing
(+ first no-KD page to keep the 30+/day pace, since the KD list ends here).

## SKIP — 5 pages, do not build as separate pages

1. **best nail salons in albuquerque** (KD 57) — DUPLICATE of pending
   `best-pedicure-in-albuquerque` (DD). All 10 pedicure businesses are nail
   salons: Princess Spa and Nails, Demi's Nails, Regal Nails, Magic Spa &
   Nails, Goldust Nail Lounge, Kim Nails and Spa, J&J Nail Spa, NT Luxury
   Spa and Nails, Sparkle Nails, The Pink Ribbon (`data/batch-dd.json`).
   Same pattern as optometrist (8/10 same → skipped 2026-12-02).
2. **best tattoo shops albuquerque** (KD 57) — DUPLICATE of pending
   `best-tattoo-artist-in-albuquerque` (CV). All 10 tattoo-artist entries
   are tattoo shops/studios: Stacey's, Archetype, Albuquerque Ink,
   Factory Edge, Por Vida, Happy Tattoo, Ascension, Tattoo Cadre, Era,
   Sachs (`data/batch-cv.json`).
3. **best car repair albuquerque** (KD 58) — DUPLICATE of pending
   `best-auto-repair-shops-in-albuquerque` (CW). Its own queue alias is
   literally "best auto repair albuquerque". Same 10 shops (Zia, Advance
   Team, Reincarnation, Jay Walton, etc., `data/batch-cw.json`).
4. **best roofing company albuquerque** (KD 60) — DUPLICATE of live
   `best-roofing-albuquerque`. Aliases are "best roofing companies
   albuquerque". Exactly the roofers-vs-roofing case the user flagged
   2026-12-02 ("ye same Article han 2 br Q?").
5. **best hvac companies in albuquerque** (KD 60) — ALREADY LIVE (batch CR,
   queue status done). Not a new page.

## PAIR DECISION — divorce vs family law

- `best-divorce-attorney-albuquerque` (KD 64, vol 80) and
  `best-family-law-attorney-in-albuquerque` (KD 69, vol 20) cover the same
  ABQ firms: family law includes divorce, and the top firms will overlap
  heavily. One article per topic (user rule, 2026-12-02).
- **Build divorce attorney only** (4x the volume). Do not build family law
  as a separate page; its keyword can resolve to the divorce page as an
  alias/redirect if needed.

## What this wave is worth

- 11 new pages. With the 23 pending (178 → 201), the site would reach
  **212 pages** once both waves land.
- Nothing in this wave needs the user's decision except the two scope
  checks (med spa, neuropsychologists), which the builder does at build
  time by comparing business lists, same as the optometrist call.
