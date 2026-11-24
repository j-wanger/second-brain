# fixgap.py: verifier judgments that no fix line answers (feature fix-lane, idea completeness-query-before-work).
#   ./sb fixgap [B ...]     all batches with a review/verify-<B>.jsonl when none given; exit 1 if any gap
# A wrong line (log_line N) is answered by a log line of batch f-<B>, f-<B><suffix> or m-<B> whose why cites N
# ("log N", "log 21259, 21260", "log lines 22220-22241" ranges included). A missed item is answered by such a line on
# its concept. Also answered: a fix line on the same concept and source as the judged line, or (missed items, which
# name their target only in the verdict text) a fix line on an idea or evidence slug the verdict names. Unclear lines are listed separately: they wait for the owner, not the fix lane.
import sys, os, re, json, glob, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *
L = [json.loads(l) for l in open(P('log.jsonl')) if l.strip()]
fix = collections.defaultdict(list)
for x in L:
    m = re.match(r'(?:f-fix-|f-m-|f-|m-)(b\d+)|f(\d+)$', x.get('batch') or '')  # f-b12, f-fix-b159, f-m-b40, m-b111, early f5
    if m: fix[m.group(1) or 'b' + m.group(2)].append(x)
    if re.match(r'[fm]', x.get('batch') or ''):  # a fix lane named otherwise (f-old) says which verifier it answers
        for b in set(re.findall(r'verifier (b\d+)', x.get('why') or '')) - ({m.group(1) or 'b' + m.group(2)} if m else set()): fix[b].append(x)
def cited(why):
    out = set()
    for seg in re.findall(r'logs?(?: lines?)?\s+([\d,\s\-–and]+)', why or ''):
        for a, b in re.findall(r'(\d+)\s*[-–]\s*(\d+)', seg): out |= set(range(int(a), int(b) + 1))
        out |= {int(n) for n in re.findall(r'\d+', seg)}
    return out
hist = collections.defaultdict(set)  # fixes recorded only in an item's History line ("- <date> f-b150: ... log 20036 ...")
for D in (ideas(), evidence()):
    for d in D.values():
        for h in d.lines('History'):
            m = re.match(r'- \S+ (?:f-fix-|f-m-|f-|m-)(b\d+)\w*:|- \S+ f(\d+):', h)
            if m: hist[m.group(1) or 'b' + m.group(2)] |= cited(h)
bs = sys.argv[1:] or sorted({re.match(r'verify-(b\d+)\.jsonl$', os.path.basename(f)).group(1)
                              for f in glob.glob(P('review', 'verify-b*.jsonl')) if re.match(r'verify-b\d+\.jsonl$', os.path.basename(f))}, key=lambda b: int(b[1:]))
# judgments already checked by hand (review/runs/fixgap-judged.jsonl): fixed or moot count as answered
done = set()
jf, cf = P('review', 'runs', 'fixgap-judged.jsonl'), P('review', 'runs', 'fixgap-candidates.jsonl')
if os.path.exists(jf) and os.path.exists(cf):
    for c, j in zip(open(cf), open(jf)):
        c, j = json.loads(c), json.loads(j)
        if j.get('status') in ('fixed', 'moot'): done.add((c['batch'], c['log_line'], c['should_be']))
gaps, unclear, judged = [], [], 0
VDIR = os.environ.get('SB_VERIFY_DIR') or P('review')  # a fix lane's worktree reads the verifier files of the main store
for B in bs:
    f = os.path.join(VDIR, f'verify-{B}.jsonl')
    K = re.sub(r'^(fix-|m-)', '', B)  # a fix or merge-repair commit's verifier (fix-bN, m-bN): its fix lines (f-fix-bN, f-m-bN) are keyed bN
    if not os.path.exists(f): continue
    nums = (set().union(*[cited(x.get('why')) for x in fix[K]]) if fix[K] else set()) | hist[K]
    concepts = {x.get('concept') for x in fix[K]}
    for l in open(f):
        if not l.strip(): continue
        v = json.loads(l); vd = v.get('verdict')
        if vd == 'unclear':
            # answered by any log line whose why cites "verifier <B> (log N)" (an owner ruling or a fix)
            ln0 = v.get('log_line')
            if not (ln0 is not None and any(f'verifier {B} (log {ln0}' in str(x.get('why', '')) for x in L)): unclear.append((B, ln0, v.get('concept')))
            continue
        if vd not in ('wrong', 'missed') and not (v.get('missed') or vd == 'miss'): continue
        judged += 1
        ln = v.get('log_line')
        orig = L[int(ln) - 1] if ln is not None and int(ln) <= len(L) else {}
        named = set(re.findall(r'[a-z0-9]+(?:-[a-z0-9]+)+', str(v.get('should_be', '')) + ' ' + str(v.get('why', ''))))
        ok = ((ln is not None and int(ln) in nums)
              or any(x.get('concept') == (v.get('concept') or orig.get('concept')) and x.get('source') == orig.get('source') for x in fix[K] if orig)
              or (ln is None and bool((concepts - {None}) & (named | {v.get('concept')}))))
        if not ok and (B, ln, str(v.get('should_be', ''))[:160]) not in done: gaps.append({'batch': B, 'log_line': ln, 'concept': v.get('concept'), 'verdict': vd, 'should_be': str(v.get('should_be', ''))[:160]})
print(json.dumps({'batches': len(bs), 'wrong_or_missed': judged, 'unanswered': len(gaps), 'unclear_waiting_for_owner': len(unclear)}))
for g in gaps: print('GAP', json.dumps(g, ensure_ascii=False))
sys.exit(1 if gaps else 0)
