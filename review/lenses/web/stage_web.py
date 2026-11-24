# stage_web.py: turn the passing items of a web research workflow into sources/web notes and extraction files.
# usage: python3 review/lenses/web/stage_web.py <workflow-output.json> <batch> [<batch2>] --target-field decision|idea --method "<text>"
# Items must already have passed the independent quote re-fetch and the claim check (the workflow's "passing" list).
# A page that already has a note in sources/web/ is skipped and reported (its items would collide with an ingested note).
import json, re, os, sys, argparse, collections
sys.path.insert(0, 'scripts')
ap = argparse.ArgumentParser(); ap.add_argument('result'); ap.add_argument('batches', nargs='+')
ap.add_argument('--target-field', default='decision'); ap.add_argument('--method', required=True); ap.add_argument('--fetched', default='2026-11-24')
a = ap.parse_args()
d = json.load(open(a.result)); d = d.get('result', d)
items = d['passing']
def slug(u):
    m = re.search(r'arxiv\.org/(?:abs|html|pdf)/(\d{4}\.\d{4,5})', u)
    return 'arxiv-' + m.group(1).replace('.', '-') if m else re.sub(r'[^a-z0-9]+', '-', re.sub(r'^https?://(www\.)?', '', u.lower())).strip('-')[:80]
cands = {}
try:
    import decisions as dc
    D = dc.load(); cands = {i: list((x.get('ideas') or []))[:8] for i, x in D.items()}
except Exception: pass
by = collections.OrderedDict()
for x in items: by.setdefault(x['url'], []).append(x)
notes, skipped = [], []
for u, L in by.items():
    s = slug(u); f = f'sources/web/{s}.md'
    if os.path.exists(f): skipped.append(f); continue
    x0 = L[0]; tf = a.target_field
    lines = ['---', f'url: {u}', f'title: {json.dumps(x0["title"])}', f'publisher: {json.dumps(x0["publisher"])}', f'published: {json.dumps(x0["published"])}',
             f'fetched: {a.fetched}', f'source_type: {x0["source_type"]}', f'method: {a.method}', '---', f'Web source: {x0["title"]} ({x0["publisher"]}, {x0["published"]}).', '', '## Items', '']
    out = []
    for i, x in enumerate(L, 1):
        tgt = x.get(tf, ''); why = x.get('why') or x.get('independence', '')
        lines += [f'### {i}. {x["kind"]}: {x["heading"]}', f'url: {u}'] + ['> ' + q.replace('\n', ' ') for q in x['quotes']] + [f'limits: {x["limits"]}', f'{tf}: {tgt} ({x["bears"]}): {why}', '']
        c = [tgt] if tf == 'idea' else cands.get(tgt.split(' ')[0], [])
        out.append({'kind': x['kind'], 'text': x['heading'], 'quote': x['quotes'][0].replace('\n', ' '), 'limits': x['limits'], 'note_item': i, 'lens': 'web', 'candidates': c, 'decision': f'{tf} {tgt} ({x["bears"]}): {why}'})
    open(f, 'w').write('\n'.join(lines)); notes.append((f, s, out))
k = -(-len(notes) // len(a.batches))
for bi, B in enumerate(a.batches):
    part = notes[bi * k:(bi + 1) * k]; os.makedirs(f'extract/{B}', exist_ok=True)
    for f, s, out in part:
        json.dump({'source': f, 'in_scope': True, 'summary': f'{B}: web source note; quotes re-fetched verbatim by an independent checker; each item names its target ({a.target_field}).', 'items': out, 'none_reason': None}, open(f'extract/{B}/{s}.json', 'w'), indent=1)
    open(f'review/lenses/web/{B}.srcs', 'w').write(' '.join(f for f, _, _ in part))
    print(B, len(part), 'notes')
print('items', len(items), 'notes', len(notes), 'skipped (page already a note):', skipped)
