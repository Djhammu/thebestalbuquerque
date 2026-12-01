import json

q = json.load(open('data/publish-queue.json'))
for cat, items in q['categories'].items():
    for it in items:
        if it['slug'] in ('best-jewelry-stores-albuquerque', 'best-tamales-in-albuquerque'):
            it['status'] = 'done'
            it['batch'] = 'batch-aj'
            print('marked done:', it['keyword'], cat)
counts = {'done': 0, 'queued': 0, 'skipped': 0}
for cat, items in q['categories'].items():
    for it in items:
        counts[it['status']] = counts.get(it['status'], 0) + 1
q['summary'] = counts
print('summary:', counts, 'total:', sum(counts.values()))
json.dump(q, open('data/publish-queue.json', 'w'), indent=2)

s = counts
lines = []
lines.append('# Publish queue: thebestalbuquerque.com')
lines.append('')
lines.append('- Raw keywords in the list: **2060** (matches the user\'s Google Sheet albuquerque_refined_keywords, verified 2026-11-29 — identical lists)')
lines.append('- Canonical pages after dedup: **814**')
lines.append('- Already published (done): **%d**' % s['done'])
lines.append('- Still to publish (queued): **%d**' % s['queued'])
lines.append('- Skipped: **%d**' % s['skipped'])
lines.append('')
lines.append('## Pages per category')
lines.append('')
lines.append('| Category | Total | Done | Queued |')
lines.append('|---|---:|---:|---:|')
for cat, items in q['categories'].items():
    d = sum(1 for i in items if i['status'] == 'done')
    qq = sum(1 for i in items if i['status'] == 'queued')
    lines.append('| %s | %d | %d | %d |' % (cat, len(items), d, qq))
lines.append('')
lines.append('## First 10 queued pages (publishing order)')
lines.append('')
n = 0
for cat, items in q['categories'].items():
    for it in items:
        if it['status'] == 'queued':
            n += 1
            lines.append('%d. **%s** (`%s`) — %s' % (n, it['keyword'], it['slug'], cat))
            if n == 10:
                break
    if n == 10:
        break
lines.append('')
lines.append('## Notes')
lines.append('')
lines.append('- Near-duplicate keywords map to one canonical page; the other phrasings are kept as aliases.')
lines.append('- Every one of the 2060 sheet keywords resolves to a canonical page (keyword or alias) — verified 2026-11-29, 0 uncovered. The last 10 stragglers (question forms, apostrophe variants, typos like resturants, Lee\'s Chinese, Mother\'s Day brunch) were added as aliases.')
lines.append('- The 20 done pages keep their existing live slugs (two keep a `reviews` suffix and two keep an `nm` suffix from the original build). Queued pages use clean slugs with no `reviews`, year, or trailing `nm`.')
lines.append('- Order inside each category: published pages first, then high-intent queued pages (doctors, lawyers, dentists, plumbers, dealers, roofers, electricians), then the rest alphabetically.')
lines.append('- "best dentist albuquerque journal" stays queued pending the user\'s GS Dental merge decision — do NOT research it as a standalone page.')
lines.append('- Publishing order is now LOWEST KD FIRST (user instruction 2026-11-29): the ranked order lives in data/low-kd-order.json (191 queued pages with KD from the sheet; 559 queued pages have no KD data and follow after).')
open('data/publish-queue.md', 'w').write('\n'.join(lines) + '\n')
print('regenerated publish-queue.md')
