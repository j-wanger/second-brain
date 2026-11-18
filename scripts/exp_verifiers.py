# exp_verifiers.py: score exp-verifier-one-vs-two (sources/runs/exp-verifier-one-vs-two.md).
#   ./sb exp_verifiers <dir>   <dir> holds key.json, run-A..D.jsonl (verifier outputs) and clean.jsonl (production verify-b160)
# Hit: the run marks a planted log line wrong or unclear. Single arm: each run alone. Pair arm: every pair of runs,
# hit if either hits (as batch.py vmerge merges). False alarm: a run calls wrong a line that is not planted and that the
# clean production pass judged correct.
import sys, os, json, itertools, math
d = sys.argv[1]
key = json.load(open(os.path.join(d, 'key.json')))
planted = {k['log_line']: k['kind'] for k in key}
def load(f):
    out = {}
    for l in open(f):
        if l.strip():
            v = json.loads(l)
            if v.get('log_line') is not None and v.get('verdict'): out[int(v['log_line'])] = v['verdict']
    return out
runs = {r: load(os.path.join(d, f'run-{r}.jsonl')) for r in 'ABCD' if os.path.exists(os.path.join(d, f'run-{r}.jsonl'))}
clean = load(os.path.join(d, 'clean.jsonl'))
hit = lambda v: v in ('wrong', 'unclear')
def caught(rs): return {ln for ln in planted if any(hit(runs[r].get(ln)) for r in rs)}
def fa(rs): return {ln for ln, v in clean.items() if v == 'correct' and ln not in planted and any(runs[r].get(ln) == 'wrong' for r in rs)}
def wilson(k, n, z=1.96):
    if not n: return (0, 0)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (round(c - h, 3), round(c + h, 3))
n = len(planted)
single = {r: len(caught([r])) for r in runs}
pairs = {a + b: len(caught([a, b])) for a, b in itertools.combinations(sorted(runs), 2)}
s_mean = sum(single.values()) / len(single) / n
p_mean = sum(pairs.values()) / len(pairs) / n if pairs else None
kinds = sorted(set(planted.values()))
by_kind = {k: {'planted': sum(1 for v in planted.values() if v == k),
               'single_mean': round(sum(len({ln for ln in caught([r]) if planted[ln] == k}) for r in runs) / len(runs), 2),
               'pair_mean': round(sum(len({ln for ln in caught(list(p)) if planted[ln] == k}) for p in pairs) / len(pairs), 2) if pairs else None} for k in kinds}
out = {'planted': n, 'runs': sorted(runs), 'single_caught': single, 'pair_caught': pairs,
       'single_rate_mean': round(s_mean, 3), 'pair_rate_mean': round(p_mean, 3) if p_mean is not None else None,
       'gain': round(p_mean - s_mean, 3) if p_mean is not None else None,
       'single_rate_range': [round(min(single.values()) / n, 3), round(max(single.values()) / n, 3)],
       'pair_rate_range': [round(min(pairs.values()) / n, 3), round(max(pairs.values()) / n, 3)] if pairs else None,
       'wilson95_best_single': wilson(max(single.values()), n), 'wilson95_best_pair': wilson(max(pairs.values()), n) if pairs else None,
       'caught_by_all_four': len(caught(['A']) & caught(['B']) & caught(['C']) & caught(['D'])) if len(runs) == 4 else None,
       'caught_by_none': n - len(caught(list(runs))),
       'false_alarms_single_mean': round(sum(len(fa([r])) for r in runs) / len(runs), 2),
       'false_alarms_pair_mean': round(sum(len(fa(list(p))) for p in pairs) / len(pairs), 2) if pairs else None,
       'clean_correct_lines': sum(1 for v in clean.values() if v == 'correct'), 'by_kind': by_kind}
json.dump(out, open(os.path.join(d, 'result.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
