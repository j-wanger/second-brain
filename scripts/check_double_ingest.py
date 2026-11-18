# check_double_ingest.py: same repository ingested twice (an older research note and a repo study note).
#   ./sb check_double_ingest   writes review/runs/double-ingest/result.json and pairs.json
import sys, os, re, json, glob, random
sys.path.insert(0, os.path.dirname(__file__)); from store import *
NI = os.path.join(NOTES, 'notes', 'items')
studies = sorted(glob.glob(P('sources', 'repos', '*.md')))
pairs = {}
for f in studies:
    d = os.path.basename(f)[:-3]
    if '## Items' not in open(f).read(): continue
    old = 'notes/items/gh-' + d.replace('__', '-').lower().replace('_', '-').replace('.', '-') + '.md'
    if os.path.exists(os.path.join(NOTES, old)): pairs['sources/repos/' + d + '.md'] = old
E = evidence(); I = ideas()
items = list(E.values()) + list(I.values())
both = [x.slug for x in items for s, o in pairs.items() if s in x.sources() and o in x.sources()]
words = lambda t: set(w for w in re.findall(r'[a-z]+', t.lower()) if len(w) >= 4)
from_study = [e for e in E.values() if any(s.startswith('sources/repos/') for s in e.sources())]
rivals = []
for s, o in pairs.items():
    A = [e for e in E.values() if s in e.sources() and o not in e.sources()]
    B = [e for e in E.values() if o in e.sources() and s not in e.sources()]
    for a in A:
        ta = {x.get('to') for x in a.fm.get('attached_to') or []}
        for b in B:
            if not ta & {x.get('to') for x in b.fm.get('attached_to') or []}: continue
            wa, wb = words(a.statement), words(b.statement)
            j = len(wa & wb) / len(wa | wb) if wa | wb else 0
            if j >= 0.35: rivals.append({'study_item': a.slug, 'old_item': b.slug, 'jaccard': round(j, 2), 'repo': s, 'a': a.statement, 'b': b.statement})
rivals.sort(key=lambda r: -r['jaccard'])
in_rival = {r['study_item'] for r in rivals}
studied = sum(1 for f in studies if '## Items' in open(f).read())
res = {'studied_repos_with_items': studied, 'with_older_note': len(pairs), 'share_with_older_note': round(len(pairs) / studied, 3),
       'items_citing_both_notes': len(set(both)), 'evidence_from_study_notes': len(from_study),
       'rival_pairs': len(rivals), 'study_items_in_a_rival_pair': len(in_rival), 'share_of_study_evidence_in_rival_pair': round(len(in_rival) / len(from_study), 3) if from_study else None}
os.makedirs(P('review', 'runs', 'double-ingest'), exist_ok=True)
json.dump(res, open(P('review', 'runs', 'double-ingest', 'result.json'), 'w'), indent=1)
random.seed(18); sample = random.sample(rivals, min(20, len(rivals)))
json.dump({'rivals': rivals, 'sample20': sample}, open(P('review', 'runs', 'double-ingest', 'pairs.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(res))
