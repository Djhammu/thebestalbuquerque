# Batch AM research — Best Psychologist + Best Roofing in Albuquerque

Prepared 2026-11-30 (research stage, not yet built into batch-am.json).
Site is at 63 pages / 611 businesses live (batches M-AH). Batches AI
(donuts + happy hour) and AJ (jewelry stores + tamales) are built
locally, 67 pages, sitemap 83 — PUSH PENDING the user's go-ahead.
Batch AK (thrift stores + coffee) is researched in
data/batch-ak-research.md and batch AL (elementary schools + salads)
in data/batch-al-research.md; AK builds first once AI + AJ land, AL
after AK. This dossier is the batch after AL, prepared in the
background so the build can start as soon as AL is built, per the
user's 2026-11-29 instruction to speed the work up.

## Queue decision — next two unbuilt in the low-KD order

From data/low-kd-order.json (sorted by KD, then volume), after AL:

- `best psychologist in albuquerque` (KD 0, vol 60, canonical) — next unbuilt
- `best roofing albuquerque` (KD 0, vol 60, canonical) — next unbuilt after it

Batch AM page 1: `best psychologist in albuquerque`
Slug: `best-psychologist-in-albuquerque`, category Doctors and Health.
Batch AM page 2: `best roofing albuquerque`
Slug: `best-roofing-albuquerque`, category Home Services.

Both are canonical KD 0. Next queued after AM (either pairing):
ice cream (KD 0, vol 60) / rheumatologist (KD 0, vol 50) — both
canonical KD 0, both still queued.

## Method (same as earlier batches)

Rank by score = rating x log10(review count + 1), ONE consistent
review source (Google, as in AH/AI/AJ/AK/AL), pull date recorded.
Every figure below is a LEAD ONLY from web search on 2026-11-30 —
pull every rating + review count live from Google at build time;
the order will move.

## WARNING — do not use WebMD, aggregator or directory scores for ranking

- Psychologist: WebMD lists 552 Albuquerque psychologists with
  only 125 reviews TOTAL across all of them, so WebMD ratings
  (Ashley Welch 5.0, Ryan C Warner 5.0, Mark H Pedrotty 5.0,
  Cheri N Koinis 5.0, Monica Gilboa 4.5, Sergio Naranjo 4.0,
  Daniel J Gallegos Jr 3.0) are written-review counts, NOT Google
  totals, and must NOT be used for ranking. Same for Trustindex /
  Zocdoc figures below. Pull every Google rating + count live at
  build. Expect many psychologists to have very few Google
  reviews — flag entries under 20 reviews as "Limited reviews"
  per the site rule, and if fewer than 10 have a verifiable Google
  rating, publish a genuinely shorter list (batch W precedent)
  rather than padding with unrated names.
- Roofing: The Roofing Brief TRB scores, ServiceAgent scores and
  Local Laurels awards are composite / award measures, NOT the
  site formula. Their Google figures (Ridgeview 5.0/273,
  INVigorate 4.9/276, All Seasons 4.7/113, Zia 4.7/48) are leads
  only — re-pull live from Google at build; aggregator figures
  already disagree with each other (INVigorate 4.8/282 on TRB vs
  4.9/276 on Google via ServiceAgent), which proves the re-pull
  rule. Same lesson as batches AD/AG/AE/AJ/AK/AL.
- Psychologist page carries the medical note: rankings are based
  on public reviews, not professional endorsement. Verify
  credentials against the NM Board of Psychologist Examiners /
  Doximity at build; WebMD "expired" flags were systematic
  staleness in batches L-AC, so do not publish a license warning
  from WebMD alone.
- Identity check at build: do NOT merge people who share a
  surname — Gallegos appears as Daniel J Gallegos Jr (PhD,
  1523 Columbia Dr NE), Caitlin S Gallegos, and Christine L R
  Gallegos (Faith Works Counseling founder); they are different
  people. Schmidt appears as Zachary Schmidt PhD (psychology,
  1501 San Pedro Dr SE) — do not confuse with the Schmidt who
  left UNM in the excluded-doctors list.

## Page 1 — Best Psychologist in Albuquerque

Candidate shortlist (18 leads — pick the top 10 by live Google score).
Sources: WebMD Best Psychologists in Albuquerque
(https://doctor.webmd.com/providers/specialty/psychology/new-mexico/albuquerque),
Doximity, RankedPsychologists NM (2026-11-24),
UNM Psychology Clinic, Trustindex; web search 2026-11-30.
No Google ratings in any source — pull all live from Google at build.

| Psychologist / practice | Address / note |
|---|---|
| Ashley Welch, PsyD | Telehealth only; WebMD 5.0, Preferred Provider award, accepting new patients |
| Ryan C Warner | 1501 San Pedro Dr SE, 87108; WebMD 5.0 |
| Mark H Pedrotty, MD | 1127 University Blvd NE, 87102; WebMD 5.0, Psychology |
| Cheri N Koinis, PhD | 1 University of New Mexico, 87131; WebMD 5.0, "Best therapist" review |
| Monica Gilboa, PhD | 505 Elm St NE, 87102; WebMD 4.5, Lovelace UNM Rehabilitation Hospital |
| Sergio Naranjo, PhD | 2600 Marble Ave NE, 87106; WebMD 4.0, UNM Hospital |
| Luis Vargas, PhD | 1001 Yale Blvd NE, 87106; UNM Hospital |
| Daniel J Gallegos Jr, PhD | 1523 Columbia Dr NE, 87106; WebMD 3.0 (few written reviews, strong quote) |
| Nicholas (Nick) Wignall | 2806 Tramway Cir NE, 87122; CBT for insomnia/anxiety/OCD, author, nickwignall.com |
| Jonathan Kurtyka, PhD | 5951 Jefferson St NE Ste C, 87109 |
| Jane Meredith Wootton, PhD | 2900 Louisiana Blvd NE Ste 160, 87110 |
| Sandra Montoya, PhD | 3900 Juan Tabo Blvd NE, 87111; 34 yrs experience |
| Insight Neurocognitive & Behavioral Center | Trustindex lead 4.8/17 (aggregator, re-pull); neuropsychology focus |
| UNM Psychology Clinic | 1820 Sigma Chi Rd NE, 87106; general clinic, adult therapy + assessment — FLAG: university clinic, decide at build whether a clinic belongs beside individual psychologists |
| Creative Counseling & Consulting Inc | 11000 Spain Rd NE Bldg E, 87111; (505) 323-9004 |
| Faith Works Counseling | Dr Christine L R Gallegos founder; faithworks.today, 1-844-692-3099 |
| Third Wave Psychotherapy of NM | thirdwavetherapynm.com; assessment-led practice |
| Yvonne Amune, PMHNP | 500 4th St NW, 87102; WebMD 5.0 — FLAG: nurse practitioner (psychiatric), not a psychologist; include only if the page scope is stated to cover psychiatric prescribers, otherwise leave out |

SCOPE CHECKS at build: psychiatrists (MDs practising psychiatry,
e.g. Rick Wilson MD, Opeyemi Ojo) and counsellors / therapists
without a psychology doctorate are NOT psychologists — keep the
scope to licensed psychologists (PhD / PsyD) plus clearly flagged
practices, and state the scope in the intro. Telehealth-only
providers (Welch) get a "Best for" tag, not exclusion.

## Page 2 — Best Roofing in Albuquerque

Candidate shortlist (18 leads — pick the top 10 by live Google score).
Sources: The Roofing Brief best roofers Albuquerque (Sep 2026,
https://theroofingbrief.com/best-roofers-albuquerque-nm/),
ServiceAgent roofing directory (2026-10-21,
https://serviceagent.ai/directory/new-mexico/albuquerque/roofing/),
Local Laurels 2027 winners (announced 2026-11-04,
https://locallaurels.com/2027/albuquerque/roofing-contractors/),
Expertise.com 16 best roofers; web search 2026-11-30. Figures
below are aggregator leads — re-pull from Google at build.

| Roofing company | Rating lead | Note |
|---|---|---|
| Ridgeview Roofing & Restoration | 5.0/273 Google (ServiceAgent) | Top pick on ServiceAgent, 2500 Central Ave SW C103, 87104 |
| INVigorate Roofing LLC | 4.9/276 Google (ServiceAgent); 4.8/282 (TRB) | GAF Master Elite, best overall on TRB (80.5) |
| National Roofing | pull live | ServiceAgent #3 |
| All Seasons Roofing Albuquerque | 4.7/113 (Local Laurels) | 2027 award winner |
| Paramount Roofing | pull live | 219 Claremont Ave NW, 87107; ServiceAgent #5 |
| Cabezon Roofing, LLC | 4.9/69 (TRB) | GAF Master Elite, best for parapet flat roofs |
| TBC General Contracting, LLC | 5.0/40 (TRB) | GAF Master Elite, GAF or Owens Corning systems |
| EverGuard Roofing, LLC | 4.6/64 (TRB); in business since 2001 | GAF Master Elite, longest local record of the TRB five |
| #1 Triple J Roofing, LLC | 4.9/72 (TRB) | CID licence on public record, in business since 2020 |
| Zia Roofing & Gutters | 4.7/48 (Local Laurels) | 2027 award winner |
| Sunwest Roofing LLC | 4.4/18 (Local Laurels) | 2027 award winner — under 20 reviews, "Limited reviews" flag if listed |
| Doyle Roof Masters Inc | 4.5/68 (Local Laurels) | Most-reviewed on the FourBest shortlist |
| Territorial Roofing Co Inc | pull live | ServiceAgent #11 |
| Whitlock Enterprises LLC | pull live | 8800 2nd St NW, 87114; Owens Corning Platinum Preferred, 20+ yrs |
| Gonzales and Sons Roofing Inc | pull live | 418 Old Coors Dr SW, 87121; third-generation, gutters too |
| RMC Roofing LLC | pull live | 87114; SunRun Solar partner |
| Superior Roofing & Solar of New Mexico | pull live | 2501 San Pedro Dr NE, 87110 |
| Alvarado Roofing, Inc | pull live | Since 1983 |

Also named in sources, decide at build: Capital Construction &
Development (4.7/33), Elevation Roofing (4.8/41), Fiddler Roofing
(4.9/18), RoofCARE Albuquerque (4.6/34), Vargas Roofing (5.0/38
HomeAdvisor tile), Belding Industries (3.9/247 — high count, low
rating; score will decide). Verify NM CID licence for each
finalist at build where the licence number is public (Triple J
precedent); do not publish a licence claim that cannot be verified.

"Best for" tags should separate residential re-roof (Ridgeview,
INVigorate, All Seasons), flat / parapet roofs (Cabezon),
manufacturer-certified systems (TBC, EverGuard, Whitlock) and
solar-ready roofers (RMC, Superior).

## Build checklist (same as AH/AI/AJ/AK/AL)

- [ ] Live Google rating + review-count pull for every candidate, pull date recorded
- [ ] Photos: one real photo per business, visually verified; psychologist photos the practice/office, roofing photos a finished roof / crew at work
- [ ] Emails: own-site / published contact only, never guessed; expect many nulls for individual psychologists
- [ ] Multi-location decisions: none flagged yet for AM — check at build (roofing companies with a second yard/office)
- [ ] Scope checks: psychiatrists / counsellors out of psychologist unless scope stated; tile-only or gutter-only outfits flagged on roofing
- [ ] Queue wiring: mark `best psychologist in albuquerque` + `best roofing albuquerque` done (batch am); next queued after AM is ice cream / rheumatologist
- [ ] Build + verify locally (71 + 2 = 73 pages) before any push; push needs the user's go-ahead in chat, as with AI/AJ
