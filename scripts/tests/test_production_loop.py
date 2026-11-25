# test_production_loop.py: routing of failure-signal classes after owner answer severity-exception-for-harness-trials = b,
# and the signed-history cache key.  python3 scripts/tests/test_production_loop.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from production_loop import route, confirmed_signals, history_key
res = []
def check(name, cond): res.append(bool(cond)); print(('ok   ' if cond else 'FAIL ') + name)
check('one ordinary level C failure is a note', route('C', 1, False) == 'note' and route('C', 1, True) == 'note')
check('one level A or B failure requires a credibility check until a signal is confirmed', route('A', 1, False) == 'credibility_check' and route('B', 1, False) == 'credibility_check')
check('a confirmed credible A or B signal requires containment and a trial, also with two or more batches', all(route(l, n, True) == 'requires_containment_trial' for l in 'AB' for n in (1, 2, 50)))
check('two independent occurrences without a confirmation make a trial candidate (rate compared later)', all(route(l, 2, False) == 'trial' for l in 'ABC'))
row = lambda **o: {'class': 'rework:support', 'signal': 's1', 'credible': True, 'by': 'owner', 'why': 'irreversible loss', 'at': '2026-12-01', **o}
check('a confirmation counts for its exact current signal id only', confirmed_signals([row()], {'s1', 's2'}) == {'s1'})
check('a confirmation for a signal that does not exist now does not count', confirmed_signals([row(signal='gone')], {'s1'}) == set())
check('a later credible:false withdraws an earlier confirmation', confirmed_signals([row(), row(credible=False, at='2026-12-02')], {'s1'}) == set())
check('incomplete rows do not count (no who, why or when; credible not literally true)', all(confirmed_signals([row(**{k: v})], {'s1'}) == set() for k, v in (('by', ''), ('why', ''), ('at', ''), ('credible', 'yes'))))
a = history_key({'x': [(1.0, 'old')]}, {'x': {('new', 2.0)}}); b = history_key({'x': [(1.0, 'other')]}, {'x': {('new', 2.0)}}); c = history_key({'x': [(1.0, 'old')]}, {'x': {('new', 3.0)}})
check('cache key: a same-count replacement of a signed text or an acceptance time gives a new key', a != b and a != c and a == history_key({'x': [(1.0, 'old')]}, {'x': {('new', 2.0)}}))
print(f'{sum(res)}/{len(res)} cases pass'); sys.exit(0 if all(res) else 1)
