# theme_metrics.py: countable quality measures of the brain per theme (input to the theme assessment).
#   ./sb theme_metrics      writes review/themes/metrics.json and prints a table
import sys, os, re, json, glob, statistics, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *; import themes_pack as tp
I, V, AG = ideas(), evidence(), agreed()
T = {s: tp.theme_of(d) for s, d in I.items()}
ev = collections.defaultdict(list)
for s, d in V.items():
    for a in d.fm.get('attached_to') or []: ev[a.get('to')].append((d, a.get('as')))
def kind_of(src):
    if src.startswith('sources/runs/'): return 'own-run'
    if src.startswith('sources/repos/') or '/gh-' in src: return 'code'
    if re.search(r'arxiv|doi-org|aclanthology|openreview|proceedings|neurips|icml|acm-org', src): return 'paper'
    return 'blog/vendor/other'
feats = collections.defaultdict(list)
for f in glob.glob(P('consumption', 'projects', '*', 'features', '*.md')):
    d = Doc(f)
    for g in d.fm.get('governed_by') or []:
        if g.get('concept'): feats[g['concept']].append((f.split('/')[-3], g.get('status')))
# verifier history: verdicts on log lines whose concept is an idea of the theme, or evidence attached to one
L = [json.loads(l) for l in open(P('log.jsonl')) if l.strip()]
owner = {}
for s in I: owner[s] = T[s]
for s, d in V.items():
    for a in d.fm.get('attached_to') or []:
        if a.get('to') in T: owner.setdefault(s, T[a['to']])
vh = collections.defaultdict(collections.Counter)
for f in glob.glob(P('review', 'verify-b*.jsonl')):
    if not re.search(r'verify-b\d+\.jsonl$', f): continue
    for l in open(f):
        if not l.strip(): continue
        v = json.loads(l); ln = v.get('log_line')
        c = v.get('concept') or (L[int(ln) - 1].get('concept') if ln and int(ln) <= len(L) else None)
        t = owner.get(c)
        if t: vh[t][v.get('verdict')] += 1
out = {}
for t in tp.THEMES:
    ids = [s for s in I if T[s] == t]
    nf = [sum(1 for d, a in ev[s] if a in ('evidence+', 'evidence-', 'mixed')) for s in ids]
    fm_ = sum(1 for s in ids for d, a in ev[s] if a == 'mixed')
    fa = [sum(1 for d, a in ev[s] if a == 'evidence-') for s in ids]
    fp = [sum(1 for d, a in ev[s] if a == 'evidence+') for s in ids]
    srcs = collections.Counter(kind_of(x) for s in ids for d, a in ev[s] for x in d.sources())
    fstat = collections.Counter(st for s in ids for p, st in feats[s])
    indep = [len(independent_sources(I[s])) for s in ids]
    tot = sum(srcs.values()) or 1
    vt = vh[t]; judged = sum(vt.values()) or 1
    out[t] = {'ideas': len(ids), 'signed': sum(1 for s in ids if AG.get(s, {}).get('state') == 'agreed'),
              'findings_median': statistics.median(nf), 'ideas_zero_findings': sum(1 for x in nf if x == 0),
              'ideas_one_independent_source': sum(1 for x in indep if x <= 1),
              'ideas_contested': sum(1 for p, a in zip(fp, fa) if a and a >= max(1, p / 3)),
              'ideas_without_counterevidence': sum(1 for a in fa if a == 0),
              'mixed_findings': fm_, 'techniques': sum(1 for s in ids for d, a in ev[s] if a == 'technique'),
              'source_mix': {k: round(v / tot, 2) for k, v in srcs.most_common()},
              'own_run_items': sum(1 for s in ids for d, a in ev[s] if any(x.startswith('sources/runs/') for x in d.sources())),
              'ideas_cited_by_features': sum(1 for s in ids if feats[s]), 'feature_status': dict(fstat),
              'verifier_judged': sum(vt.values()), 'verifier_bad_rate': round((vt['wrong'] + vt['unclear']) / judged, 3)}
json.dump(out, open(P('review', 'themes', 'metrics.json'), 'w'), indent=1)
cols = ['ideas', 'signed', 'findings_median', 'ideas_zero_findings', 'ideas_one_independent_source', 'ideas_contested', 'ideas_without_counterevidence', 'own_run_items', 'ideas_cited_by_features', 'verifier_bad_rate']
print('theme'.ljust(24) + ' '.join(c[:12].rjust(12) for c in cols))
for t, m in out.items(): print(t.ljust(24) + ' '.join(str(m[c]).rjust(12) for c in cols))
for t, m in out.items(): print(t, m['source_mix'], m['feature_status'])
