# test_lint_coverage.py: lint's feature-governance check consumes effective coverage (scripts/coverage.py), on a disposable
# copy of the committed store, so no live sign-off is created. With no records, a feature governed by an unsigned idea warns;
# an agreed decision (stored as decision:<theme>/<n>, with its current text) makes the ideas it covers eligible; a direct
# record on older text still warns as reworded, even when its decision is agreed; a drifted decision covers nothing.
#   python3 scripts/tests/test_lint_coverage.py
import os, sys, json, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
T = tempfile.mkdtemp(prefix='sb-lintcov-', dir=os.environ.get('TMPDIR'))
arch = subprocess.run(['git', 'archive', 'HEAD'], cwd=ROOT, capture_output=True); subprocess.run(['tar', '-x', '-C', T], input=arch.stdout, check=True)
def run(py, *a, env=None):
    return subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', *([os.path.join(ROOT, 'scripts', py)] if py else []), *a],
                          cwd=T, capture_output=True, text=True, env={**os.environ, 'SB_ROOT': T, **(env or {})})
F, A, B = 'consumption/projects/second-brain/features/process-audits.md', 'keep-agent-operated-processes-as-code', 'compare-like-windows'
stmt = run(None, '-c', f"import sys, json; sys.path.insert(0, {os.path.join(ROOT, 'scripts')!r}); import coverage; c = coverage.Coverage(); "
           f"print(json.dumps({{'dA': c.home_decision({A!r}), 'dB': c.home_decision({B!r}), 'sA': c.decisions[c.home_decision({A!r})]['statement'], 'textB': c.items[{B!r}]['statement']}}))")
info = json.loads(stmt.stdout.strip().split('\n')[-1])
agf = os.path.join(T, 'consumption', 'agreed.json'); base = json.load(open(agf))
def lint_warns(ag):
    json.dump(ag, open(agf, 'w')); out = run('lint.py').stdout
    return [l for l in out.split('\n') if F in l and (A in l or B in l)]
res = []
def check(name, cond, got=None): res.append(bool(cond)); print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else f'\n     {got}'))
w = lint_warns(base)
check('no record: both governing ideas warn as not signed off', any(A in l and 'not signed off' in l for l in w) and any(B in l and 'not signed off' in l for l in w), w)
w = lint_warns({**base, 'decision:' + info['dA']: {'state': 'agreed', 'statement': info['sA']}})
check("an agreed decision with its current text makes the idea it covers eligible (no warning for it)", not any(A in l for l in w) and any(B in l for l in w), w)
w = lint_warns({**base, 'decision:' + info['dA']: {'state': 'agreed', 'statement': info['sA'] + ' (older wording)'}})
check('a drifted decision covers nothing: the warning stays', any(A in l and 'not signed off' in l for l in w), w)
w = lint_warns({**base, B: {'state': 'agreed', 'statement': info['textB'] + ' (older wording)'}, 'decision:' + info['dB']: {'state': 'agreed', 'statement': '(any)'}})
check('a direct record on older text warns as reworded, not as current agreement', any(B in l and 'reworded since sign-off' in l for l in w), w)
shutil.rmtree(T, ignore_errors=True)
print(f'{sum(res)}/{len(res)} cases pass'); sys.exit(0 if all(res) else 1)
