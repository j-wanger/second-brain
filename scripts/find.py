# find.py: keyword candidate search over ideas and evidence (BM25 on name, aliases, statement,
# implementation lines). A deterministic first pass; the agent still reads candidates in full.
# Usage: ./sb find "text describing the concept" [-n 8]
import sys, os, re, math, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *
q = ' '.join(a for a in sys.argv[1:] if not a.startswith('-n'))
n = int(sys.argv[sys.argv.index('-n') + 1]) if '-n' in sys.argv else 8
STOP = set('a an the of to in on for and or is are be it its by as at with from that this not no than when which what can do does into only one more each'.split())
def stem(w):  # light suffix stripping, so "maker" meets "made" and "checks" meets "checker"
    for suf in ('ations', 'ation', 'ings', 'ing', 'ers', 'er', 'ies', 'ied', 'ed', 'es', 's', 'e'):
        if len(w) > len(suf) + 3 and w.endswith(suf): return w[:-len(suf)]
    return w
tok = lambda s: [stem(w) for w in re.findall(r'[a-z0-9]+', s.lower()) if w not in STOP and len(w) > 2]
docs = {}
for kind, D in (('idea', ideas()), ('evidence', evidence())):
    for s, d in D.items():
        txt = ' '.join([s.replace('-', ' '), str(d.fm.get('name', '')), ' '.join(map(str, d.fm.get('aliases') or [])), d.statement * 2,
                        ' '.join(d.lines('Implementations') + d.lines('Sources'))])
        docs[(kind, s)] = (tok(txt), d)
N = len(docs); avg = sum(len(t) for t, _ in docs.values()) / N
df = collections.Counter(w for t, _ in docs.values() for w in set(t))
def score(t):
    tf = collections.Counter(t); s = 0
    for w in set(tok(q)):
        if w in tf: s += math.log(1 + (N - df[w] + .5) / (df[w] + .5)) * tf[w] * 2.2 / (tf[w] + 1.2 * (.25 + .75 * len(t) / avg))
    return s
# ideas and evidence are ranked separately: 8,000 evidence items would otherwise crowd out the ideas
ranked = sorted(docs.items(), key=lambda kv: -score(kv[1][0]))
for kind, k in (('idea', n), ('evidence', n)):
    print(f'## {kind}s')
    for (kd, s), (t, d) in [x for x in ranked if x[0][0] == kind][:k]:
        sc = score(t)
        if sc <= 0: break
        to = '' if kind == 'idea' else ' -> ' + ', '.join(a.get('to', '') for a in d.fm.get('attached_to') or [])
        print(f'{sc:5.1f} {s}{to}: {d.statement[:150]}')
top_ev = [d for (kd, s), (tt, d) in [x for x in ranked if x[0][0] == 'evidence'][:3 * n] if score(tt) > 0]
via = collections.Counter(a.get('to') for d in top_ev for a in d.fm.get('attached_to') or [])
if via: print('## ideas the top evidence attaches to: ' + ', '.join(f'{k} ({v})' for k, v in via.most_common(6)))
