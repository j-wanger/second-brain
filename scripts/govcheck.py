# govcheck.py: does the governing-level pass keep the ideas real project features cite?
#   CONS_DIR=consolidation2 ./sb govcheck
# Reads the pass-2 plan (review/<CONS_DIR>/plan.json, from ./sb consolidate_plan), the features of every consumer
# project (governed_by) and review/nana-pi-map2.json (a second, independent mapping of nana-pi's features).
import sys, os, json, glob, re
sys.path.insert(0, os.path.dirname(__file__)); from store import *
D = P('review', os.environ.get('CONS_DIR', 'consolidation2'))
plan = json.load(open(os.path.join(D, 'plan.json')))
leaving = {p['idea']: p for p in plan['unsigned'] + plan['signed_for_owner']}
live = ideas()
feat = {}  # (project, feature) -> set of ideas
for f in glob.glob(P('consumption', 'projects', '*', 'features', '*.md')):
    d = Doc(f); proj = d.fm.get('project') or f.split('/')[-3]
    feat[(proj, d.slug)] = {g.get('concept') for g in d.fm.get('governed_by') or [] if g.get('concept')}
agree, agree_by = [], {}
for m2p in glob.glob(P('review', '*-map2.json')):  # a second, independent mapping per project
    proj = os.path.basename(m2p)[:-len('-map2.json')]
    for k, v in json.load(open(m2p)).items():
        a = feat.get((proj, k), set()); b = {x for x in v if x}
        if a or b: agree.append(len(a & b) / len(a | b)); agree_by.setdefault(proj, []).append(len(a & b) / len(a | b))
        feat[(proj, k)] = a | b  # union of both mappers
cited = {}
for (proj, fs), ids in feat.items():
    for i in ids: cited.setdefault(i, set()).add(f'{proj}/{fs}')
cited_live = {i for i in cited if i in live}
lost, moved = [], []
for i in sorted(cited_live):
    p = leaving.get(i)
    if not p: continue
    into = p.get('into')
    same_feature = into and any(into in feat[k] for k in feat if f'{k[0]}/{k[1]}' in cited[i])
    (moved if same_feature else lost).append({'idea': i, 'decision': p['decision'], 'into': into, 'features': sorted(cited[i]), 'why': p.get('why', '')[:200]})
surv = set(live) - set(leaving)
out = {'features': len(feat), 'features_by_project': {pr: sum(1 for k in feat if k[0] == pr) for pr in sorted({k[0] for k in feat})},
       'mapper_agreement_jaccard_mean': round(sum(agree) / len(agree), 2) if agree else None, 'agreement_by_project': {k: round(sum(v) / len(v), 2) for k, v in agree_by.items()},
       'ideas_cited': len(cited_live), 'cited_and_kept': len(cited_live - set(leaving)),
       'cited_but_leaving_into_a_cited_idea': len(moved), 'cited_and_lost': len(lost),
       'ideas_after_pass2': len(surv), 'surviving_ideas_cited': len(surv & cited_live),
       'lost': lost, 'moved': moved}
json.dump(out, open(os.path.join(D, 'govcheck.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in out.items() if k not in ('lost', 'moved')}))
for x in lost: print('LOST', x['idea'], x['decision'], '->', x['into'], '|', ', '.join(x['features']))
