# Publish queue: thebestalbuquerque.com

- Raw keywords in the list: **2060** (matches the user's Google Sheet albuquerque_refined_keywords, verified 2026-11-29 — identical lists)
- Canonical pages after dedup: **814**
- Already published (done): **76**
- Still to publish (queued): **735**
- Skipped: **3**

## Pages per category

| Category | Total | Done | Queued |
|---|---:|---:|---:|
| Doctors and Health | 110 | 51 | 56 |
| Legal Services | 47 | 1 | 46 |
| Home Services | 92 | 2 | 90 |
| Cars and Dealerships | 43 | 2 | 41 |
| Trucks and Commercial Vehicles | 5 | 3 | 2 |
| Restaurants and Hotels | 291 | 11 | 280 |
| Real Estate | 14 | 1 | 13 |
| Financial Services | 30 | 0 | 30 |
| Beauty and Wellness | 61 | 1 | 60 |
| Shopping and Gifts | 39 | 3 | 36 |
| Education | 31 | 0 | 31 |
| Business Services | 24 | 0 | 24 |
| Pets and Animals | 10 | 0 | 10 |
| Events and Entertainment | 14 | 1 | 13 |
| Other Services | 3 | 0 | 3 |

## First 10 queued pages (publishing order)

1. **best dentist albuquerque journal** (`best-dentist-albuquerque-journal`) — Doctors and Health
2. **best clinical psychologists in albuquerque** (`best-clinical-psychologists-in-albuquerque`) — Doctors and Health
3. **best clinical psychology in albuquerque** (`best-clinical-psychology-in-albuquerque`) — Doctors and Health
4. **best counseling albuquerque** (`best-counseling-albuquerque`) — Doctors and Health
5. **best counselors in albuquerque** (`best-counselors-in-albuquerque`) — Doctors and Health
6. **best critical care specialists in albuquerque** (`best-critical-care-specialists-in-albuquerque`) — Doctors and Health
7. **best dental care albuquerque** (`best-dental-care-albuquerque`) — Doctors and Health
8. **best dental implants albuquerque** (`best-dental-implants-albuquerque`) — Doctors and Health
9. **best dental in albuquerque** (`best-dental-in-albuquerque`) — Doctors and Health
10. **best dental office albuquerque** (`best-dental-office-albuquerque`) — Doctors and Health

## Notes

- Near-duplicate keywords map to one canonical page; the other phrasings are kept as aliases.
- Every one of the 2060 sheet keywords resolves to a canonical page (keyword or alias) — verified 2026-11-29, 0 uncovered. The last 10 stragglers (question forms, apostrophe variants, typos like resturants, Lee's Chinese, Mother's Day brunch) were added as aliases.
- The 20 done pages keep their existing live slugs (two keep a `reviews` suffix and two keep an `nm` suffix from the original build). Queued pages use clean slugs with no `reviews`, year, or trailing `nm`.
- Order inside each category: published pages first, then high-intent queued pages (doctors, lawyers, dentists, plumbers, dealers, roofers, electricians), then the rest alphabetically.
- "best dentist albuquerque journal" stays queued pending the user's GS Dental merge decision — do NOT research it as a standalone page.
- Publishing order is now LOWEST KD FIRST (user instruction 2026-11-29): the ranked order lives in data/low-kd-order.json (191 queued pages with KD from the sheet; 559 queued pages have no KD data and follow after).
