# Publish queue: thebestalbuquerque.com

- Raw keywords in the list: **2060** (matches the user's Google Sheet albuquerque_refined_keywords, verified 2026-11-29 — identical lists)
- Canonical pages after dedup: **814**
- Already published (done): **216**
- Still to publish (queued): **871**
- Skipped: **19**

## Pages per category

| Category | Total | Done | Queued |
|---|---:|---:|---:|
| Doctors and Health | 124 | 67 | 51 |
| Legal Services | 63 | 10 | 51 |
| Home Services | 119 | 15 | 102 |
| Cars and Dealerships | 55 | 7 | 47 |
| Trucks and Commercial Vehicles | 33 | 4 | 28 |
| Restaurants and Hotels | 305 | 69 | 231 |
| Real Estate | 32 | 4 | 28 |
| Financial Services | 37 | 2 | 35 |
| Beauty and Wellness | 77 | 11 | 64 |
| Shopping and Gifts | 69 | 8 | 61 |
| Education | 46 | 4 | 42 |
| Business Services | 47 | 3 | 44 |
| Pets and Animals | 32 | 5 | 27 |
| Events and Entertainment | 32 | 7 | 25 |
| Other Services | 35 | 0 | 35 |

## First 10 queued pages (publishing order)

1. **best dentist albuquerque journal** (`best-dentist-albuquerque-journal`) — Doctors and Health
2. **best clinical psychology in albuquerque** (`best-clinical-psychology-in-albuquerque`) — Doctors and Health
3. **best counseling albuquerque** (`best-counseling-albuquerque`) — Doctors and Health
4. **best counselors in albuquerque** (`best-counselors-in-albuquerque`) — Doctors and Health
5. **best critical care specialists in albuquerque** (`best-critical-care-specialists-in-albuquerque`) — Doctors and Health
6. **best dental care albuquerque** (`best-dental-care-albuquerque`) — Doctors and Health
7. **best dental implants albuquerque** (`best-dental-implants-albuquerque`) — Doctors and Health
8. **best dental in albuquerque** (`best-dental-in-albuquerque`) — Doctors and Health
9. **best dental office albuquerque** (`best-dental-office-albuquerque`) — Doctors and Health
10. **best dental practice albuquerque** (`best-dental-practice-albuquerque`) — Doctors and Health

## Notes

- Near-duplicate keywords map to one canonical page; the other phrasings are kept as aliases.
- Every one of the 2060 sheet keywords resolves to a canonical page (keyword or alias) — verified 2026-11-29, 0 uncovered. The last 10 stragglers (question forms, apostrophe variants, typos like resturants, Lee's Chinese, Mother's Day brunch) were added as aliases.
- The 20 done pages keep their existing live slugs (two keep a `reviews` suffix and two keep an `nm` suffix from the original build). Queued pages use clean slugs with no `reviews`, year, or trailing `nm`.
- Order inside each category: published pages first, then high-intent queued pages (doctors, lawyers, dentists, plumbers, dealers, roofers, electricians), then the rest alphabetically.
- "best dentist albuquerque journal" stays queued pending the user's GS Dental merge decision — do NOT research it as a standalone page.
- Publishing order is now LOWEST KD FIRST (user instruction 2026-11-29): the ranked order lives in data/low-kd-order.json (191 queued pages with KD from the sheet; 559 queued pages have no KD data and follow after).
