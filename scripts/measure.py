# measure.py: per-batch numbers for the ingest test. Obligations first (did the work get done and
# was it right), limits second. Counts are shown with rates: a batch is a handful of sources.
import sys, os, re, json, glob, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *
L = log(); C, V, H = ideas(), evidence(), hubs(); AG = agreed()
import math
def wilson(k, n, z=1.96):  # small-gaps-need-intervals: every rate gets a 95% interval; a zero gets its upper bound
    if not n: return (0, 0)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (max(0, (c - h) / d), min(1, (c + h) / d))
def rate(k, n):
    if not n: return '-'
    lo, hi = wilson(k, n)
    return f'0 of {n} (<= {hi:.0%})' if k == 0 else f'{k / n:.0%} [{lo:.0%}-{hi:.0%}]'
by = collections.OrderedDict()
for x in L: by.setdefault(x['batch'], []).append(x)
print('OBLIGATIONS')
print('batch  srcs planned  new +idea  attach refine partial merge none hub  gaps  new/src   verified ok/wrong/unclear   wrong rate [95%]')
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
    vs = f"{vs:28} {rate(ver['wrong'], sum(ver.values()))}" if ver else vs
    print(f"{b:6} {len(srcs):4} {planned!s:>7} {c['new']:4} {newi:4} {c['attach']:6} {c['refine']:6} {c['partial']:7} {c['merge']:5} {c['none']:4} {c['hub']:3} {gaps:5} {(newi / len(srcs)) if srcs else 0:8.2f}   {vs}")
vf = sorted(x for x in glob.glob(P('review', 'verify-*.jsonl')) if not re.search(r'\.\d\.jsonl$', x))
if vf:
    print('verifier failures by kind:', dict(collections.Counter(json.loads(l).get('failure') for f in vf for l in open(f) if l.strip() and json.loads(l)['verdict'] == 'wrong' and json.loads(l).get('action') != 'missed')))
re_ag = [s for s, a in AG.items() if a.get('state') == 'agreed' and s in C and C[s].statement != a.get('statement')]
print(f'signed-off statements reworded since sign-off: {len(re_ag)} {re_ag}')
no_src = [s for s, d in C.items() if not d.sources()]
print(f'live ideas {len(C)}, evidence {len(V)}, hubs {len(H)}; ideas without a source: {len(no_src)}; '
      f'ideas not signed off: {sum(1 for s in C if AG.get(s, {}).get("state") != "agreed")}')
# cost-beside-accuracy: tokens per round beside what the round produced and how much of it the verifiers judged wrong.
# rounds.jsonl 'spent' is the orchestrating workflow's cumulative output-token count, so a round's cost is the difference
# from the round before; the first recorded round has no base and is left out.
rf = P('review', 'rounds.jsonl')
if os.path.exists(rf):
    rs = [json.loads(l) for l in open(rf) if l.strip()]
    print('\nCOST (output tokens per round; first round has no base; * = batches between rounds unrecorded, their tokens included)')
    print('round      batches            tokens   sources  decisions  correct/wrong/unclear  wrong rate [95%]        tokens/source  tokens/confirmed-correct')
    print('  (tokens/confirmed-correct = tokens / verdicts "correct"; wrong and unclear are not counted as correct)')
    tot = collections.Counter()
    for prev, r in zip(rs, rs[1:]):
        if not (isinstance(r.get('spent'), int) and isinstance(prev.get('spent'), int)): continue
        tok = r['spent'] - prev['spent']
        srcs = len({x['source'] for b in r['batches'] for x in by.get(b, []) if x.get('source')})
        k = n = ok = un = 0
        for b in r['batches']:
            vf = P('review', f'verify-{b}.jsonl')
            for l in (open(vf) if os.path.exists(vf) else []):
                if not l.strip(): continue
                v = json.loads(l)
                if v.get('action') == 'missed' or v.get('verdict') not in ('correct', 'wrong', 'unclear'): continue
                n += 1; k += v['verdict'] == 'wrong'; ok += v['verdict'] == 'correct'; un += v['verdict'] == 'unclear'
        tot.update(tok=tok, srcs=srcs, n=n, k=k, ok=ok, un=un)
        bn = lambda b: int(re.sub(r'\D', '', b) or 0)
        gap = '*' if bn(r['batches'][0]) != bn(prev['batches'][-1]) + 1 else ' '  # unrecorded work between rounds is in this round's tokens
        bs = ','.join(r['batches']); print(f"{r['round']:9}{gap} {bs[:18]:18} {tok:9,} {srcs:8} {n:10}  {'%d/%d/%d' % (ok, k, un):21} {rate(k, n):22} {tok // srcs if srcs else 0:13,} {tok // ok if ok else '-':>14}")
    if tot['srcs']: print(f"all        {'':18} {tot['tok']:9,} {tot['srcs']:8} {tot['n']:10}  {'%d/%d/%d' % (tot['ok'], tot['k'], tot['un']):21} {rate(tot['k'], tot['n']):22} {tot['tok'] // tot['srcs']:13,} {tot['tok'] // tot['ok'] if tot['ok'] else '-':>14}")

print('\nLIMITS')
s = sorted(len(d.statement.split()) for d in C.values()); b = sorted(d.body_words for d in C.values())
print(f'statement words median {s[len(s)//2]} max {s[-1]} (cap 40); body words median {b[len(b)//2]} max {b[-1]} (cap 250)')
roots = [k for k, d in C.items() if not d.fm.get('parent')]
def depth(k, n=0): p = C[k].fm.get('parent'); return n if not p or p not in C or n > 10 else depth(p, n + 1)
print(f'hierarchy: roots {len(roots)}, children {len(C) - len(roots)}, max depth {max(depth(k) for k in C)}')
hs = collections.Counter(primary_hub(d) for d in C.values())
print('ideas per hub:', dict(sorted(hs.items(), key=lambda x: -x[1])))
print(f'INDEX.md words: {len(open(P("INDEX.md")).read().split()) if os.path.exists(P("INDEX.md")) else "-"}')

# --by-version: the wrong-verdict rate per harness version, with 95% Wilson intervals (small-gaps-need-intervals,
# record-harness-version). A batch's version is its source type, the VERIFY.md hash in its manifest, and whether its
# verdicts are one run or two merged runs. The merge effect is measured on the same batches: run 1 alone, run 2 alone,
# merged. Rates are of judged decisions (missed items excluded); unclear counts in the denominator.
if '--by-version' in sys.argv:
    def tally(f):
        k = n = 0
        for l in open(f):
            if not l.strip(): continue
            v = json.loads(l)
            if v.get('action') == 'missed': continue
            n += 1; k += v.get('verdict') == 'wrong'
        return k, n
    def fmt(k, n): lo, hi = wilson(k, n); return f'{k:5}/{n:<6} {k / n if n else 0:6.1%}  [{lo:5.1%}, {hi:5.1%}]'
    groups = collections.OrderedDict(); merge = collections.defaultdict(lambda: [0, 0])
    for man in sorted(glob.glob(P('runs', 'b*.json')), key=lambda f: int(re.sub(r'\D', '', os.path.basename(f)) or 0)):
        b = os.path.basename(man)[:-5]
        if not re.fullmatch(r'b\d+', b) or not os.path.exists(P('review', f'verify-{b}.jsonl')): continue
        j = json.load(open(man)); h = (j.get('harness') or {}).get('sha256') or {}
        src = '+'.join(sorted({re.sub(r'/[^/]*$', '', s) for s in j.get('sources', [])})) or '-'
        runs = [P('review', f'verify-{b}.{i}.jsonl') for i in (1, 2)]; two = all(os.path.exists(r) for r in runs)
        key = (src, h.get('VERIFY.md') or 'unrecorded', 'two merged' if two else 'one run')
        g = groups.setdefault(key, {'b': [], 'k': 0, 'n': 0}); k, n = tally(P('review', f'verify-{b}.jsonl'))
        g['b'].append(int(b[1:])); g['k'] += k; g['n'] += n
        if two:
            for name, f in (('run 1', runs[0]), ('run 2', runs[1]), ('merged', P('review', f'verify-{b}.jsonl'))):
                k, n = tally(f); merge[(src, name)][0] += k; merge[(src, name)][1] += n
    print('\nWRONG-VERDICT RATE BY HARNESS VERSION (95% Wilson interval)')
    print(f"{'sources':24} {'VERIFY.md':13} {'verifiers':11} {'batches':12} wrong/judged   rate   interval")
    for (src, vh, mode), g in groups.items():
        print(f"{src:24} {vh:13} {mode:11} b{min(g['b'])}-b{max(g['b'])} ({len(g['b'])})".ljust(64) + fmt(g['k'], g['n']))
    print('\nMERGE EFFECT on the same batches (each run alone vs the merged file)')
    for (src, name), (k, n) in sorted(merge.items()): print(f'{src:24} {name:8} {fmt(k, n)}')

# --compare FILE (compare-like-windows, grade-by-world-evidence): did a change to FILE (PROCESS.md, VERIFY.md, EXTRACT.md,
# FIX.md or a script in the manifest) move the wrong-verdict rate? Batches are grouped by FILE's hash in their manifest;
# each change is judged on up to 8 batches either side with the same source type, same verifier mode (one run or two
# merged), by kind of failure, with 95% Wilson intervals and a Newcombe interval on the difference. An interval on the
# difference that spans 0 means no measured effect.
if '--compare' in sys.argv:
    FILE = sys.argv[sys.argv.index('--compare') + 1]; W = 8
    def newcombe(k1, n1, k2, n2):
        l1, u1 = wilson(k1, n1); l2, u2 = wilson(k2, n2); p1, p2 = k1 / n1, k2 / n2
        d = p2 - p1
        return d, d - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2), d + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2)
    rows = []
    for b in by:
        m = re.match(r'b(\d+)$', b)
        if not m: continue
        mf = P('runs', f'{b}.json'); vf = P('review', f'verify-{b}.jsonl')
        if not (os.path.exists(mf) and os.path.exists(vf)): continue
        man = json.load(open(mf)); h = ((man.get('harness') or {}).get('sha256') or {}).get(FILE)
        if not h: continue
        stype = 'repos' if all(s.startswith('sources/repos/') for s in man['sources']) else 'notes' if all(s.startswith('notes/') for s in man['sources']) else 'mixed'
        mode = 'merged' if os.path.exists(P('review', f'verify-{b}.1.jsonl')) and os.path.exists(P('review', f'verify-{b}.2.jsonl')) else 'one'
        tally = collections.Counter()
        for l in open(vf):
            if not l.strip(): continue
            v = json.loads(l)
            if v.get('action') in ('missed', 'hub') or v.get('verdict') not in ('correct', 'wrong', 'unclear'): continue
            tally['n'] += 1
            if v['verdict'] == 'wrong': tally['wrong'] += 1; tally[v.get('failure') or 'other'] += 1
        rows.append((int(m.group(1)), b, h, stype, mode, tally))
    rows.sort()
    print(f'\nCOMPARE {FILE}: wrong-verdict rate before and after each change (up to {W} like batches a side)')
    if FILE in ('VERIFY.md',): print('  note: the verdicts come from the brief that changed, so a shift may be the checker, not the work it judges')
    print('  note: windows are consecutive batches; source order and store size also change across them')
    for i in range(1, len(rows)):
        if rows[i][2] == rows[i - 1][2]: continue
        _, b, h, st, md, _ = rows[i]
        after = [r for r in rows[i:] if r[2] == h and r[3] == st and r[4] == md][:W]
        before = [r for r in rows[:i] if r[2] == rows[i - 1][2] and r[3] == st and r[4] == md][-W:]
        if not before or not after: print(f'  {b} ({rows[i-1][2]} -> {h}): no like batches on one side ({st}, {md})'); continue
        A, Bf = collections.Counter(), collections.Counter()
        for r in before: Bf.update(r[5])
        for r in after: A.update(r[5])
        print(f'  change at {b}: {rows[i-1][2]} -> {h}; {st}, {md}; before {before[0][1]}-{before[-1][1]} ({len(before)}), after {after[0][1]}-{after[-1][1]} ({len(after)})')
        for kind in ['wrong'] + sorted(k for k in set(A) | set(Bf) if k not in ('n', 'wrong')):
            if Bf['n'] and A['n'] and (Bf[kind] or A[kind]):
                d, lo, hi = newcombe(Bf[kind], Bf['n'], A[kind], A['n'])
                flag = 'no measured effect' if lo <= 0 <= hi else ('fell' if hi < 0 else 'rose')
                print(f'    {kind:11} {rate(Bf[kind], Bf["n"]):18} -> {rate(A[kind], A["n"]):18} diff {d:+.1%} [{lo:+.1%}, {hi:+.1%}]  {flag}')
