import json,sys,collections,itertools
from math import comb
def cdf(k,n,p): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1))
def bis(f):
    lo,hi=0.0,1.0
    for _ in range(200):
        m=(lo+hi)/2
        if f(m): hi=m
        else: lo=m
    return (lo+hi)/2
V=sys.argv[1]
P={'A':'/Users/jwang/second-brain/review/verify-b22.jsonl','B':V+'/clean1/review/verify-b22.jsonl','C':V+'/clean2/review/verify-b22.jsonl','M':V+'/mutant/review/verify-b22.jsonl'}
R={};MS={}
out=[]
for k,p in P.items():
    rows=[json.loads(l) for l in open(p) if l.strip()]
    MS[k]=[r for r in rows if r['action']=='missed']
    j=[r for r in rows if r['action']!='missed']
    d={r['log_line']:r for r in j}
    assert len(d)==len(j),(k,'dup')
    R[k]=d
    out.append(f"{k}: {len(j)} judged, {len(MS[k])} missed entries, verdicts {dict(collections.Counter(r['verdict'] for r in j))}")
common=set(R['A'])&set(R['B'])&set(R['C'])
out.append(f"\n## 1. Repeat agreement\nLines judged by all three: {len(common)} (A-only/B-only/C-only sets: "+", ".join(f"{k}:{sorted(set(R[k])-common)}" for k in 'ABC')+")")
same=sum(len({R[k][l]['verdict'] for k in 'ABC'})==1 for l in common)
out.append(f"All three same verdict: {same}/{len(common)} = {same/len(common):.3f}")
cats=['correct','wrong','unclear']
def kappa(x,y):
    n=len(x);po=sum(a==b for a,b in zip(x,y))/n
    pe=sum((x.count(c)/n)*(y.count(c)/n) for c in cats)
    return po,(po-pe)/(1-pe)
for a,b in itertools.combinations('ABC',2):
    ls=sorted(set(R[a])&set(R[b]))
    po,k=kappa([R[a][l]['verdict'] for l in ls],[R[b][l]['verdict'] for l in ls])
    out.append(f"{a}-{b}: n={len(ls)} agreement {po:.3f}, kappa {k:.3f}")
wr=[l for l in common if any(R[k][l]['verdict']=='wrong' for k in 'ABC')]
cnt=collections.Counter(sum(R[k][l]['verdict']=='wrong' for k in 'ABC') for l in wr)
out.append(f"Lines any run called wrong: {len(wr)}; called wrong by 1/2/3 runs: {cnt[1]}/{cnt[2]}/{cnt[3]}")
for l in sorted(wr): out.append(f"  {l}: "+" ".join(f"{k}={R[k][l]['verdict']}/{R[k][l]['failure']}" for k in 'ABC'))
out.append("Missed entries: "+"; ".join(f"{k}: "+",".join(str(m['log_line'])+':'+str(m['concept']) for m in MS[k]) for k in 'ABCM'))
key=json.load(open(V+'/answer-key.json'))
out.append("\n## 2. Catch rate (M vs planted key)")
pk=collections.defaultdict(collections.Counter);caught=0
for e in key:
    r=R['M'].get(e['log_line'])
    v=r['verdict'] if r else 'absent'
    res={'wrong':'caught-wrong','unclear':'caught-unclear'}.get(v,'missed')
    caught+=res!='missed';pk[e['kind']][res]+=1
    out.append(f"  #{e['n']} {e['kind']} line {e['log_line']}: M={v} failure={r and r['failure']} -> {res}; A={R['A'].get(e['log_line'],{}).get('verdict')}")
for k,c in pk.items(): out.append(f"  {k}: {dict(c)}")
n=len(key);lo=bis(lambda p: 1-cdf(caught-1,n,p)>=.025) if caught else 0.0;hi=bis(lambda p: cdf(caught,n,p)<=.025) if caught<n else 1.0
tw=sum(c['caught-wrong'] for c in pk.values());tu=sum(c['caught-unclear'] for c in pk.values())
out.append(f"Overall: caught {caught}/{n} (wrong {tw}, unclear {tu}, missed {n-caught}); rate {caught/n:.2f}, Clopper-Pearson 95% [{lo:.3f}, {hi:.3f}]; baseline 0/10")
out.append("\n## 3. False alarms (unplanted lines, M vs A)")
pl={e['log_line'] for e in key}
ls=sorted((set(R['M'])&set(R['A']))-pl)
fa=[l for l in ls if R['M'][l]['verdict']=='wrong' and R['A'][l]['verdict']=='correct']
fu=[l for l in ls if R['M'][l]['verdict']=='unclear' and R['A'][l]['verdict']=='correct']
ag=sum(R['M'][l]['verdict']==R['A'][l]['verdict'] for l in ls)
out.append(f"Unplanted lines in both: {len(ls)}; same verdict {ag} ({ag/len(ls):.3f}); wrong-in-M/correct-in-A: {len(fa)} {fa}; unclear-in-M/correct-in-A: {len(fu)}")
po,k=kappa([R['A'][l]['verdict'] for l in ls],[R['M'][l]['verdict'] for l in ls]);out.append(f"A-M kappa on unplanted: {k:.3f}")
ct=collections.Counter((R['A'][l]['verdict'],R['M'][l]['verdict']) for l in ls);out.append(f"A->M transitions: {dict(ct)}")
for l in fa: out.append(f"  {l} {R['M'][l]['concept']} failure={R['M'][l]['failure']}")
print("\n".join(out))
