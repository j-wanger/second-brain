# integrity.py: store integrity checks from the theme assessment (review/themes/assessment.md, item 1).
#   ./sb integrity            print counts and write review/themes/integrity.json (cases listed)
#   used by lint.py as warnings (not errors: none has had its precision measured yet; see check-content-rules)
# I1 both-ways: one evidence item attached to the same idea as both evidence+ and evidence-
# I2 same-source: two or more findings on one idea whose Sources lines cite the same source file
# I3 empty idea: a live idea with no attached evidence, finding or technique (backfill candidate: ./sb find its statement)
# I4 catch-all: an idea holding more than 3x its theme's median findings and at least 30. Consolidation input only, low
#    precision: of the 5 largest checked (b169, b170), 2 were misfiled (about 1 in 5 items moved), 3 were large because well
#    evidenced (about 1 in 30 moved).
import sys, os, json, statistics, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *; import themes_pack as tp
def check(I=None, V=None):
    I = I or ideas(); V = V or evidence(); out = []
    by = collections.defaultdict(list)
    for s, d in V.items():
        if not d.live: continue
        roles = collections.defaultdict(set)
        for a in d.fm.get('attached_to') or []: roles[a.get('to')].add(a.get('as')); by[a.get('to')].append((s, d, a.get('as')))
        for to, r in roles.items():
            if {'evidence+', 'evidence-'} <= r: out.append(('I1', to, s, 'attached both for and against'))
    nf = {}
    for s, d in I.items():
        if not d.live: continue
        items = by[s]
        nf[s] = sum(1 for _, _, a in items if a in ('evidence+', 'evidence-', 'mixed'))
        if not items: out.append(('I3', s, None, 'no evidence, finding or technique attached'))
        src = collections.defaultdict(list)
        for e, d2, a in items:
            if a in ('evidence+', 'evidence-', 'mixed'):
                for x in set(d2.sources()): src[x].append(e)
        for x, es in src.items():
            if len(set(es)) >= 2: out.append(('I2', s, ','.join(sorted(set(es))), f'{len(set(es))} findings cite {x}'))
    th = collections.defaultdict(list)
    for s, d in I.items():
        if d.live: th[tp.theme_of(d)].append(nf.get(s, 0))
    med = {t: statistics.median(v) for t, v in th.items() if v}
    for s, d in I.items():
        if d.live and nf.get(s, 0) >= 30 and nf[s] > 3 * max(1, med.get(tp.theme_of(d), 1)):
            out.append(('I4', s, None, f'{nf[s]} findings, theme median {med.get(tp.theme_of(d))}'))
    return out
if __name__ == '__main__':
    v = check(); c = collections.Counter(r for r, *_ in v)
    json.dump([{'check': r, 'idea': i, 'items': e, 'detail': x} for r, i, e, x in v], open(P('review', 'themes', 'integrity.json'), 'w'), indent=1)
    print(json.dumps(dict(c)))
    for r in ('I4',): [print(r, i, x) for rr, i, e, x in v if rr == r]
