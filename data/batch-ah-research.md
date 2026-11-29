# Batch AH research — Best Clinical Psychologists + Best Counseling in Albuquerque

Prepared 2026-11-29 (research stage, not yet built into batch-ah.json).
Site is at 59 pages / 577 businesses live (batches M-AF); batch AG
(assisted living + cancer hospital, 61 pages / 591 businesses) is built
locally in data/batch-ag.json and READY, PUSH PENDING the user's go-ahead
— see MEMORY.md. This dossier is the next batch, prepared in the
background so the build can start as soon as AG lands.

## Queue decision — merge the near-duplicate pairs, do NOT publish 4 pages

Next in the Doctors and Health queue after AG (data/publish-queue.json):

- 53. `best clinical psychologists in albuquerque` (queued)
- 54. `best clinical psychology in albuquerque` (queued)
- 55. `best counseling albuquerque` (queued)
- 56. `best counselors in albuquerque` (queued)
- 57. `best critical care specialists in albuquerque` (queued — next batch AI)

53 and 54 are the SAME provider pool: "clinical psychology" is the field,
"clinical psychologists" are its practitioners. 55 and 56 are the same
again: "counseling" is the service, "counselors" are the people who
provide it. Publishing all four would be four near-identical pages.

Precedent: best family practice doctors was SKIPPED as a near-duplicate
of batches P/R, and best implant dentist was SKIPPED as a duplicate of
batch N + the dentist pages. Follow the same rule here:

- Batch AH page 1: `best clinical psychologists in albuquerque`
  Slug: `best-clinical-psychologists-in-albuquerque`
  Keyword 54 (`best clinical psychology in albuquerque`) becomes an
  alias of this page, not a separate page.
- Batch AH page 2: `best counseling albuquerque`
  Slug: `best-counseling-albuquerque`
  Keyword 56 (`best counselors in albuquerque`) becomes an alias of
  this page, not a separate page.

That resolves 4 queued keywords with 2 pages. The two pages stay
distinct by scope: page 1 lists INDIVIDUAL licensed psychologists
(PhD / PsyD, as the earlier doctor batches list individuals); page 2
lists COUNSELING PRACTICES / agencies (as batch AE listed practices,
not solo names where a practice brand exists). Where one person appears
in both pools (e.g. Jennifer Crawford, UNM, listed as both psychologist
and counselor), list them once, on the page that matches their primary
credential — do not duplicate a person across both pages.

## Method (same as earlier batches)

Rank by score = rating x log10(review count + 1), one consistent review
source, recorded with the pull date. DECISION NEEDED AT BUILD: which
source. The AG/AE dossiers say Google. For these two keywords Google
is thin: most solo psychologists and counseling practices have few or
no Google ratings (Bosque is 5.0/5 in the search result below; most
others show no rating at all in search). WebMD has patient ratings for
many psychologists (e.g. Welch 5.0, Warner 5.0, Koinis 5.0, Gilboa 4.5,
Naranjo 4.0) but those are WebMD survey ratings, not Google, and the
batch AC lesson was that review_count must be TOTAL ratings on the
chosen source, not written reviews. Do NOT mix Google for some entries
and WebMD for others. If fewer than 10 providers have a verifiable
rating on the chosen source, publish a genuinely shorter list (batch W
precedent: LASIK 9, neurosurgeon 7) rather than padding with unrated
names, and flag entries under 20 reviews as "Limited reviews" per the
site rule. Medical pages carry the note that rankings are based on
public reviews, not professional endorsement.

## WARNING — do not use places-backend, snippet or aggregator ratings for ranking

Batch AD lesson, repeated in AG/AE: places-backend ratings drift from
live Google (JumpStart 4.9/33 vs live 4.5/8). Every rating + review
count below is a LEAD ONLY, from web search on 2026-11-29. Pull every
figure live from the chosen source at build time and record the pull
date; the order will move.

## Page 1 — Best Clinical Psychologists in Albuquerque (individuals)

Candidate shortlist (15 leads — pick the top 10 by live score).
Sources: WebMD Best Psychologists in Albuquerque, NM
(https://doctor.webmd.com/providers/specialty/psychology/new-mexico/albuquerque)
and web search 2026-11-29. WebMD figures are WebMD ratings, NOT Google.

| Provider | Address | Phone | Website / note | Rating lead |
|---|---|---|---|---|
| Ashley Welch, PsyD | Telehealth only per WebMD | — | WebMD Preferred Provider | 5.0 WebMD — FLAG: telehealth-only, no Albuquerque office (batch J Pillai precedent: flag, likely exclude) |
| Ryan C Warner | 1501 San Pedro Dr SE, 87108 | — | — | 5.0 WebMD |
| Dr. Cheri N Koinis, PhD | — | — | — | 5.0 WebMD |
| Dr. Monica Gilboa, PhD | 505 Elm St NE, 87102 | — | Lovelace UNM Rehab affiliated | 4.5 WebMD |
| Dr. Sergio Naranjo, PhD | 2600 Marble Ave NE, 87106 | — | UNM Hospital affiliated | 4.0 WebMD |
| Dr. Luis Vargas, PhD | 1001 Yale Blvd NE, 87106 | — | UNM Hospital affiliated | WebMD, rating not shown in snippet — pull live |
| Dr. Sarah Steele (Licensed Clinical Psychologist) | 2811 Indian School Rd NE | (505) 720-7029 | albuquerque-psychologist.com — adults + adolescents, depression, anxiety, trauma, couples; Mon-Fri 8:30 AM-5 PM | unknown — pull live |
| John Harlow, PhD | 2811 Indian School Rd NE | (505) 239-3635 | johnharlowphd.com | unknown — pull live |
| Dr. David B. Heard | 2741 Indian School Rd NE | (505) 255-8682 | Shares 2741 Indian School Rd NE + phone with Apex Vibrancy Center (batch AE) — verify this is his own listing, not a shared-suite mix-up | unknown — pull live |
| Stephen Barrilleaux, PhD | 2741 Indian School Rd NE | (505) 255-8682 | Same address + phone as Heard above — verify distinct practitioner | unknown — pull live |
| Philip Reed, PhD | 3200 Carlisle Blvd NE #121 | (505) 889-4538 | Mon-Fri 9 AM-6 PM | unknown — pull live |
| Dr. Karen Davidson | 4004 Carlisle Blvd NE | (505) 891-1583 | — | unknown — pull live |
| Mark Simpson (psychologist) | 3321-B Candelaria Rd NE Suite 409 | (505) 977-9180 | Wed-Fri evenings only — IDENTITY CHECK: WebMD also lists Dr. Mark Stewart Simpson, MD, Psychology — verify whether these are the same person before listing | unknown — pull live |
| Brain and Behavioral Associates (practice) | 4001 Indian School Rd NE Ste 105 | (505) 243-0335 | brainandbehavioral.com, Mon-Fri 8 AM-4 PM — practice, not an individual; use only if the page needs a practice entry | unknown — pull live |
| Dr. Radka T Toscova, PhD | 17 Sandia Heights Dr NE, 87122 | — | — | unknown — pull live |
| Nicholas Wignall (psychologist) | 2806 Tramway Cir NE, 87122 | — | — | unknown — pull live |

Also on WebMD's Albuquerque list, verify at build and do not assume
Albuquerque-based: Dr. Zachary Schmidt PhD 3.5, Dr. Rex Eugene Jung PhD
2.0, Dr. Gayle L Zieman PhD 1.0, Dr. Rick Wilson MD 4.0 (MD, not a
psychologist — scope check), Yvonne Amune PMHNP 5.0 (nurse practitioner,
not a psychologist — scope check). Jennifer Crawford, UNM (2400
University, (505) 272-6130, hsc.unm.edu) is listed as both psychologist
and counselor — see the no-duplication rule above.

## Page 2 — Best Counseling in Albuquerque (practices)

Candidate shortlist (13 leads — pick the top 10 by live score).
Sources: web search 2026-11-29. Only one lead rating surfaced
(Bosque 5.0/5); the rest have no rating in search results — pull live
from Google at build, and expect a short / limited-reviews list.

| Practice | Address | Phone | Website / hours | Rating lead |
|---|---|---|---|---|
| Bosque Mental Health Associates | 5310 Homestead Rd NE Ste 300 | (505) 503-6838 | bosquementalhealth.com — outpatient counseling, master-level therapists; Mon-Fri 9 AM-8 PM, Sat 9 AM-3 PM; price moderate | 5.0 (5) — search result, re-verify live |
| Making Strides Counseling, LLC | 4010 Carlisle Blvd NE Ste G | (720) 515-1022 | makingstridescounseling.com — Mon-Thu 10 AM-3 PM, Fri 9 AM-12 PM; price expensive; NOTE 720 area code — verify NM base, not a Colorado listing | unknown — pull live |
| Restorative Paths Counseling, LLC | 4001 Indian School Rd NE #107 | (505) 526-3307 | restorepaths.com — Mon-Fri 8 AM-6 PM, Sat 9 AM-2 PM | unknown — pull live |
| Southwest Pueblo Consultants And Counseling Services | 2921 Carlisle Blvd NE Ste 101 | (505) 888-9769 | swpccs.com — Mon-Fri 8 AM-5 PM; family + home-based services | unknown — pull live |
| Jeannette Freeman Counseling | 3417 Carlisle Blvd NE | (505) 934-2055 | Psychology Today profile; Tue 12-6, Wed 11-6, Thu 11-5 | unknown — pull live |
| Piece by Piece Counseling LLC | 3321 Candelaria Rd NE #106 | (505) 225-1059 | Tue-Fri 7 AM-4 PM | unknown — pull live |
| Wellbeing Counseling Center | 3636 Menaul Blvd NE #102 | (505) 301-9997 | — | unknown — pull live |
| Mindful Therapy Abq | 3321 Candelaria Rd NE Ste 103 | (505) 585-5317 | Sun 12-3 PM, Tue/Thu 6-9 PM — evening hours, a genuine differentiator | unknown — pull live |
| Consejos Counseling | 2418 Miles Rd SE | (505) 440-1612 | Family therapist | unknown — pull live |
| Ducks in a Row Counseling | 3321-B Candelaria Rd NE Suite 408 | (505) 633-8157 | ducksinarowcounseling.com | unknown — pull live |
| Redpoint Counseling | 2741 Indian School Rd NE | (800) 922-4896 | redpointcounseling.com — toll-free number, verify local office; same building as Heard / Barrilleaux | unknown — pull live |
| Michele Donovan / Talking Circles Therapy | 4004 Carlisle Blvd NE #A2 | (505) 261-9770 | talkingcirclestherapy.com — LCSW | unknown — pull live |
| Chavonne A. McClay / Unabridged Counseling and Coaching | 4004 Carlisle Blvd NE | (505) 226-1137 | unabridgedcounselingandcoaching.com | unknown — pull live |

Shared-address traps to verify at build (same building, different
suites / practitioners — do not merge them, and do not copy one
practice's phone onto another): 2741 Indian School Rd NE (Heard,
Barrilleaux, Redpoint, Apex Vibrancy batch AE); 3321 Candelaria Rd NE
(Piece by Piece #106, Mindful Therapy Ste 103, Ducks in a Row Suite 408,
Mark Simpson Suite 409); 4001 Indian School Rd NE (Brain and Behavioral
Ste 105, Restorative Paths #107); 4004 Carlisle Blvd NE (Karen Davidson,
Donovan #A2, McClay); 2811 Indian School Rd NE (Steele, Harlow).

## Build checklist (same as AG)

- [ ] Live rating + review-count pull for every candidate, one source, pull date recorded
- [ ] Photos: one real photo per business/person, visually verified (solo practitioners often have no verifiable photo — a missing photo stays a placeholder, never a stock photo)
- [ ] Emails: own-site / published contact only, never guessed; expect many nulls for solo practitioners
- [ ] License warnings: check the WebMD "expired 2026" flag pattern from batches L-AC before publishing any doctor entry
- [ ] Queue wiring: mark `best clinical psychologists` + `best counseling` done (batch ah); mark `best clinical psychology` + `best counselors` as aliases of those pages, not separate done pages; next queued after AH is `best critical care specialists in albuquerque`
- [ ] Build + verify locally (61 + 2 = 63 pages) before any push; push needs the user's go-ahead in chat, as with AG
