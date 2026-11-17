# measure.py: per-batch numbers for the ingest test. Obligations first (did the work get done and
# was it right), limits second. Counts are shown with rates: a batch is a handful of sources.
import sys, os, re, json, glob, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *
L = log(); C, V, H = ideas(), evidence(), hubs(); AG = agreed()
by = collections.OrderedDict()
for x in L: by.setdefault(x['batch'], []).append(x)
print('OBLIGATIONS')
print('batch  srcs planned  new +idea  attach refine partial merge none hub  gaps  new/src   verified ok/wrong/unclear')
for b, xs in by.items():
    srcs = {x['source'] for x in xs if x.get('source')}
    man = P('runs', f'{b}.json'); planned = len(json.load(open(man))['sources']) if os.path.exists(man) else '-'
    c = collections.Counter(x['action'] for x in xs)
    newi = sum(1 for x in xs if x['action'] in ('new', 'partial') and x.get('concept') in C)
    gaps = sum(1 for x in xs if x.get('store_gap'))
    vf = P('review', f'verify-{b}.jsonl')
    vl = [json.loads(l) for l in open(vf) if l.strip()] if os.path.exists(vf) else None
    ver = collections.Counter(v['verdict'] for v in vl if v.get('action') != 'missed') if vl else None
    vs = f"{ver['correct']}/{ver['wrong']}/{ver['unclear']} +{sum(1 for v in vl if v.get('action') == 'missed')} missed" if ver else '-'
    print(f"{b:6} {len(srcs):4} {planned!s:>7} {c['new']:4} {newi:4} {c['attach']:6} {c['refine']:6} {c['partial']:7} {c['merge']:5} {c['none']:4} {c['hub']:3} {gaps:5} {(newi / len(srcs)) if srcs else 0:8.2f}   {vs}")
vf = sorted(x for x in glob.glob(P('review', 'verify-*.jsonl')) if not re.search(r'\.\d\.jsonl$', x))
if vf:
    print('verifier failures by kind:', dict(collections.Counter(json.loads(l).get('failure') for f in vf for l in open(f) if l.strip() and json.loads(l)['verdict'] == 'wrong' and json.loads(l).get('action') != 'missed')))
re_ag = [s for s, a in AG.items() if a.get('state') == 'agreed' and s in C and C[s].statement != a.get('statement')]
print(f'signed-off statements reworded since sign-off: {len(re_ag)} {re_ag}')
no_src = [s for s, d in C.items() if not d.sources()]
print(f'live ideas {len(C)}, evidence {len(V)}, hubs {len(H)}; ideas without a source: {len(no_src)}; '
      f'ideas not signed off: {sum(1 for s in C if AG.get(s, {}).get("state") != "agreed")}')
print('\nLIMITS')
s = sorted(len(d.statement.split()) for d in C.values()); b = sorted(d.body_words for d in C.values())
print(f'statement words median {s[len(s)//2]} max {s[-1]} (cap 40); body words median {b[len(b)//2]} max {b[-1]} (cap 250)')
roots = [k for k, d in C.items() if not d.fm.get('parent')]
def depth(k, n=0): p = C[k].fm.get('parent'); return n if not p or p not in C or n > 10 else depth(p, n + 1)
print(f'hierarchy: roots {len(roots)}, children {len(C) - len(roots)}, max depth {max(depth(k) for k in C)}')
hs = collections.Counter(primary_hub(d) for d in C.values())
print('ideas per hub:', dict(sorted(hs.items(), key=lambda x: -x[1])))
print(f'INDEX.md words: {len(open(P("INDEX.md")).read().split()) if os.path.exists(P("INDEX.md")) else "-"}')
