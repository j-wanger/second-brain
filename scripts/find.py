# find.py: keyword candidate search over ideas and evidence (BM25 on name, aliases, statement,
# implementation lines). A deterministic first pass; the agent still reads candidates in full.
# Usage: ./sb find "text describing the concept" [-n 8]
import sys, os, re, math, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *
q = ' '.join(a for a in sys.argv[1:] if not a.startswith('-n'))
n = int(sys.argv[sys.argv.index('-n') + 1]) if '-n' in sys.argv else 8
STOP = set('a an the of to in on for and or is are be it its by as at with from that this not no than when which what can do does into only one more each'.split())
tok = lambda s: [w for w in re.findall(r'[a-z0-9]+', s.lower()) if w not in STOP and len(w) > 2]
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
for (kind, s), (t, d) in sorted(docs.items(), key=lambda kv: -score(kv[1][0]))[:n]:
    sc = score(t)
    if sc <= 0: break
    print(f'{sc:5.1f} {kind:8} {s}: {d.statement[:160]}')
