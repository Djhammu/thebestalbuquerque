# Batch AE research — Best Acupuncture in Albuquerque

Prepared 2026-11-29 (research stage, not yet built into batch-ae.json).
Keyword: `best acupuncture in albuquerque`
Slug: `best-acupuncture-in-albuquerque`
Queue status: `queued` in data/publish-queue.json (aliases: best
acupuncture albuquerque). No batch-ae.json, articles-batch-ae.json or
emails-batch-ae.json exists yet. Previous batch AD (ABA therapy) is live
— 55 pages, 537 businesses.

Method (same as earlier batches): rank by score = rating x log10(review
count + 1), one consistent review source — Google, as on the live ABA
page ("using public reviews from Google"). Providers with no Google
rating are listed last as "No rating yet".

## WARNING — do not use places-backend ratings for this batch

On batch AD the places backend returned JumpStart 4.9/33, but the
published page (live Google pull) shows 4.5/8. The places ratings are
NOT reliable here. Pull every rating + review count live from Google
Maps at build time, and record the pull date.

## Candidate shortlist (15 verified Albuquerque practices — pick the top 10 by live Google score)

| Provider | Address | Phone | Hours (as listed) | Google rating |
|---|---|---|---|---|
| Nob Hill Community Acupuncture | 4118 Central Ave SE, Albuquerque, NM | (505) 232-2870 | Mon-Thu 9:00 AM-7:00 PM | 4.9 (40) — from search snippet, re-verify live |
| Natural Therapies — Pamela Cornish, DOM (in practice since 1987) | 312 Manzano St NE, Albuquerque, NM | (505) 672-7535 | Tue/Thu/Fri 8:30 AM-5:00 PM | 5.0 (2) — from search snippet, re-verify live |
| Acupuncture & Natural Herbs — Dr. Li Li, DOM (38 yrs) | 5310 Homestead Rd NE, Albuquerque, NM | (505) 508-0486 | Mon-Fri 9:00 AM-5:00 PM | 5.0 (1) — from search snippet, re-verify live |
| Apex Vibrancy Center | 2741 Indian School Rd NE Ste 101, Albuquerque, NM | (505) 255-8682 | Tue-Fri 9:00 AM-5:00 PM; Sat 8:00 AM-1:00 PM | unknown — pull live |
| Desert Oasis Acupuncture | 2920 Carlisle Blvd NE Ste C3, Albuquerque, NM | (505) 219-4310 | Mon 10:00 AM-5:30 PM; Tue 9-5; Wed 9-6; Thu 9-5; Fri 9-5 | unknown — pull live |
| Chaco Acupuncture | 2921 Carlisle Blvd NE #120, Albuquerque, NM | (505) 321-3135 | Mon-Sat 9:30 AM-7:30 PM | unknown — pull live |
| John Heuertz, DOM | 4010 Carlisle Blvd NE, Albuquerque, NM | (505) 220-2321 | unknown | unknown — pull live |
| Laurel Schillke (acupuncturist) | 2917 Carlisle Blvd NE #112, Albuquerque, NM | (505) 883-5389 | unknown | unknown — pull live |
| Dayspring Wellness | 3150 Carlisle Blvd NE, Albuquerque, NM | (505) 242-0711 | unknown | unknown — pull live |
| Acupuncture & Chinese Herbs | 3401 Carlisle Blvd NE, Albuquerque, NM | (505) 363-1428 | unknown | unknown — pull live |
| Lisabeth Detwiler (Zentral ABQ) | 120 Morningside Dr NE, Albuquerque, NM | (505) 266-0881 | unknown | unknown — pull live |
| Good Earth Medicine | 123 Richmond Dr SE, Albuquerque, NM | (505) 226-3066 | Mon 9-5; Tue 1-5; Wed 9-5; Thu 9-4; Fri 9-5 | unknown — pull live |
| Donald G. Cornwell | 202 Morningside Dr SE, Albuquerque, NM | (505) 268-6870 | Mon-Fri 9:00 AM-5:00 PM | unknown — pull live |
| Acupuncture and Herb Clinic | 6208 Montgomery Blvd NE #F, Albuquerque, NM | (505) 888-6208 | Tue 9-5; Wed 10-4; Thu 9:45-11:30 AM; Fri 9-5; Sat 10-3 | unknown — pull live |
| Acupuncture & Herbal Clinic — Dr. Linda Sullivan | 5341 Wyoming Blvd NE, Albuquerque, NM | (505) 822-1490 | Tue 10-6; Wed 1-4; Thu 10-6; Sat 12-5 | unknown — pull live |

Websites where known: drlisacupuncture.com (Li), apexvibrancycenter.com,
desertoasisacupuncture.com, nobhillca.com, pamelacornish.com (Cornish),
zentralabq.com/about (Detwiler), goodearthmedicine.com,
acupunctureherbalmd.com, drlindasullivan.com, nmsnt.org (Cornwell),
simplementesalud.com is NOT acupuncture (family medicine clinic at the
same 202 Morningside address — do not list it).

Notes for the build:
- Nob Hill Community Acupuncture is group/community acupuncture, price
  level inexpensive — a genuine differentiator for the write-up.
- Dr. Li Li (38 years) and Pamela Cornish (since 1987) are the senior
  practitioners; Apex is price level expensive; Desert Oasis moderate.
- Several entries are solo practitioners (Heuertz, Schillke, Detwiler,
  Cornwell, Sullivan, Cornish, Li) vs clinics (Nob Hill CA, Apex, Desert
  Oasis, Chaco, Good Earth, Acupuncture and Herb Clinic). Earlier doctor
  batches list individuals; business batches list businesses. For this
  keyword, list each practice once under its business/practice name.
- Dr. Paul Rossignol (UNM address, (505) 277-3136) is listed as an
  acupuncturist but at a university address with no clinic — verify
  before including; default exclude.

## Open items for the build step (main agent)

1. Pull live Google rating + review count for all 15 candidates, rank
   by rating x log10(count+1), keep the top 10. Re-verify the three
   snippet ratings above live — do not trust snippets.
2. If fewer than 10 verify with real Google ratings, publish the
   verified count and say so (LASIK/neurosurgeon precedent); do not pad
   with unverified names. If a provider has no Google rating, "No rating
   yet", sort last.
3. Real review quotes per provider (Google, 1-2 each), 80-120 word
   write-ups with one honest drawback, services/specialties, insurance
   if published.
4. Emails (emails-batch-ae.json): find a real contact email per
   provider, null where none is published. Do not guess addresses.
5. Photos: one real photo per provider (own site / Google listing).
   No-crop rule applies automatically via build.py (biz-photo--full).
6. Then: build batch-ae.json + articles-batch-ae.json, rebuild, upload
   new photos to R2, push, verify live page + sitemap.

## Sources (checked 2026-11-29)

- browser.search "best acupuncture Albuquerque New Mexico reviews Google
  rating" and "best acupuncturist Albuquerque ThreeBestRated Yelp top
  rated" and "acupuncture clinic Albuquerque Northeast Heights Nob Hill
  reviews" — place records with addresses, phones, hours, categories
  and (where shown) ratings, as tabulated above.
- data/publish-queue.json (keyword queued, slug
  best-acupuncture-in-albuquerque).
