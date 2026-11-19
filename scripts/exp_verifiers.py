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
import glob as _g
runs = {os.path.basename(f)[4:-6]: load(f) for f in sorted(_g.glob(os.path.join(d, 'run-*.jsonl')))}  # any run-<name>.jsonl
if not runs: sys.exit(f'no run-*.jsonl in {d}')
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
pairs = {(a, b): len(caught([a, b])) for a, b in itertools.combinations(sorted(runs), 2)}
s_mean = sum(single.values()) / len(single) / n
p_mean = sum(pairs.values()) / len(pairs) / n if pairs else None
kinds = sorted(set(planted.values()))
by_kind = {k: {'planted': sum(1 for v in planted.values() if v == k),
               'single_mean': round(sum(len({ln for ln in caught([r]) if planted[ln] == k}) for r in runs) / len(runs), 2),
               'pair_mean': round(sum(len({ln for ln in caught(list(p)) if planted[ln] == k}) for p in pairs) / len(pairs), 2) if pairs else None} for k in kinds}
out = {'planted': n, 'runs': sorted(runs), 'single_caught': single, 'pair_caught': {'+'.join(k): v for k, v in pairs.items()},
       'single_rate_mean': round(s_mean, 3), 'pair_rate_mean': round(p_mean, 3) if p_mean is not None else None,
       'gain': round(p_mean - s_mean, 3) if p_mean is not None else None,
       'single_rate_range': [round(min(single.values()) / n, 3), round(max(single.values()) / n, 3)],
       'pair_rate_range': [round(min(pairs.values()) / n, 3), round(max(pairs.values()) / n, 3)] if pairs else None,
       'wilson95_best_single': wilson(max(single.values()), n), 'wilson95_best_pair': wilson(max(pairs.values()), n) if pairs else None,
       'caught_by_all_runs': len(set.intersection(*[caught([r]) for r in runs])),
       'caught_by_none': n - len(caught(list(runs))),
       'false_alarms_single_mean': round(sum(len(fa([r])) for r in runs) / len(runs), 2),
       'false_alarms_pair_mean': round(sum(len(fa(list(p))) for p in pairs) / len(pairs), 2) if pairs else None,
       'clean_correct_lines': sum(1 for v in clean.values() if v == 'correct'), 'by_kind': by_kind}
# control (added after preregistration, reported separately): a run that flags many lines hits planted lines by chance.
# Base rate = share of unplanted lines the run flags; clean-ok plants = planted lines whose original decision production judged correct.
ok_planted = {ln for ln in planted if clean.get(ln) == 'correct'}
unpl = [ln for ln in clean if ln not in planted]
def base(rs): return sum(1 for ln in unpl if any(hit(runs[r].get(ln)) for r in rs)) / len(unpl) if unpl else None
out['control'] = {'note': 'not preregistered', 'unplanted_lines': len(unpl), 'clean_ok_planted': len(ok_planted),
    'single_base_rate_mean': round(sum(base([r]) for r in runs) / len(runs), 3),
    'pair_base_rate_mean': round(sum(base(list(p)) for p in itertools.combinations(sorted(runs), 2)) / len(pairs), 3) if pairs else None,
    'single_catch_on_clean_ok_mean': round(sum(len(caught([r]) & ok_planted) for r in runs) / len(runs) / len(ok_planted), 3) if ok_planted else None,
    'pair_catch_on_clean_ok_mean': round(sum(len(caught(list(p)) & ok_planted) for p in itertools.combinations(sorted(runs), 2)) / len(pairs) / len(ok_planted), 3) if ok_planted and pairs else None}
json.dump(out, open(os.path.join(d, 'result.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
