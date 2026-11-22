import json,sys,collections,os
S=os.path.dirname(os.path.abspath(__file__)); OFF=79
key=json.load(open(f'{S}/key/key.json')); allowed=set(json.load(open(f'{S}/key/allowed.json')))
plant={k['log_line']-OFF:k for k in key}; clean={a-OFF for a in allowed}-set(plant)
res={'planted':len(plant),'clean_lines':len(clean),'runs':{}}
for r in (sys.argv[1:] or ['R1','R2']):
    f=f'{S}/{r}/review/verify-b148.jsonl'
    if not os.path.exists(f): res['runs'][r]='missing'; continue
    V={}
    for l in open(f):
        if l.strip():
            v=json.loads(l)
            if isinstance(v.get('log_line'),int) and v.get('action')!='missed': V[v['log_line']]=v
    caught={ln for ln in plant if V.get(ln,{}).get('verdict') in ('wrong','unclear')}
    bykind=collections.Counter(plant[ln]['kind'] for ln in caught)
    flags=sorted(ln for ln in clean if V.get(ln,{}).get('verdict')=='wrong')
    res['runs'][r]={'judged':len(V),'caught':len(caught),'rate':round(len(caught)/len(plant),3),'by_kind':dict(bykind),
        'missed':sorted(ln+OFF for ln in plant if ln not in caught),'unjudged_plants':sorted(ln+OFF for ln in plant if ln not in V),
        'clean_flagged':len(flags),'clean_flag_share':round(len(flags)/len(clean),3),'clean_flag_lines':[ln+OFF for ln in flags]}
    res['_caught_'+r]=sorted(caught)
R=[r for r in res['runs'] if isinstance(res['runs'][r],dict)]
if len(R)==2:
    res['mean_rate']=round(sum(res['runs'][r]['rate'] for r in R)/2,3)
    res['pair_caught']=len(set(res['_caught_'+R[0]])|set(res['_caught_'+R[1]]))
for k in [k for k in res if k.startswith('_')]: del res[k]
print(json.dumps(res,indent=1))
