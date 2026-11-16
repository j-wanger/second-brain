# measure.py: growth and consumability numbers for the ingest test. Usage: python3 measure.py
import json,glob,re,collections
L=[json.loads(l) for l in open('log.jsonl') if l.strip()]
by=collections.OrderedDict()
for x in L: by.setdefault(x['batch'],collections.Counter())[x['action']]+=1
live=[f for f in glob.glob('concepts/*.md') if 'merged_into:' not in open(f).read()]
def stmt(f):
    t=open(f).read().split('---',2)[2].strip().split('\n## ')[0]; return len(t.split())
def body(f): return len(open(f).read().split('---',2)[2].split())
print('batch      new ref par mrg none  gaps')
for b,c in by.items():
    g=sum(1 for x in L if x['batch']==b and x.get('store_gap'))
    print(f"{b:10} {c['new']:3} {c['refine']:3} {c['partial']:3} {c['merge']:3} {c['none']:4} {g:5}")
s=sorted(stmt(f) for f in live); b=sorted(body(f) for f in live)
print(f"live concepts {len(live)}, hubs {len(glob.glob('hubs/*.md'))}")
if s: print(f"statement words median {s[len(s)//2]} max {s[-1]} (cap 40); body words median {b[len(b)//2]} max {b[-1]} (cap 250)")
print(f"sources per concept: {collections.Counter(len(re.findall(r'^- ', open(f).read().split('## Implementations')[1].split('## History')[0], re.M)) for f in live)}")
