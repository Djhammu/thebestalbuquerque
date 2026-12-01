# Publish queue: thebestalbuquerque.com

- Raw keywords in the list: **2060** (matches the user's Google Sheet albuquerque_refined_keywords, verified 2026-11-29 — identical lists)
- Canonical pages after dedup: **814**
- Already published (done): **120**
- Still to publish (queued): **981**
- Skipped: **5**

## Pages per category

| Category | Total | Done | Queued |
|---|---:|---:|---:|
| Doctors and Health | 124 | 57 | 64 |
| Legal Services | 63 | 5 | 58 |
| Home Services | 119 | 5 | 114 |
| Cars and Dealerships | 55 | 4 | 51 |
| Trucks and Commercial Vehicles | 33 | 4 | 28 |
| Restaurants and Hotels | 305 | 30 | 274 |
| Real Estate | 32 | 2 | 30 |
| Financial Services | 37 | 1 | 36 |
| Beauty and Wellness | 77 | 2 | 75 |
| Shopping and Gifts | 69 | 6 | 63 |
| Education | 46 | 0 | 46 |
| Business Services | 47 | 1 | 46 |
| Pets and Animals | 32 | 1 | 31 |
| Events and Entertainment | 32 | 2 | 30 |
| Other Services | 35 | 0 | 35 |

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
