# test_lint_theme_gate.py: owner answer theme-cite-gate = a (2026-11-25): themes no longer gate ideas or evidence. Runs real
# lint on a disposable copy of the committed store plus the working lint.py: an agreed idea its theme does not cite is not an
# error; a theme link to an item that does not exist still is (link integrity is not an admission gate).
#   python3 scripts/tests/test_lint_theme_gate.py
import os, sys, json, shutil, subprocess, tempfile, re, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
T = tempfile.mkdtemp(prefix='sb-themegate-', dir=os.environ.get('TMPDIR'))
subprocess.run(['tar', '-x', '-C', T], input=subprocess.run(['git', 'archive', 'HEAD'], cwd=ROOT, capture_output=True).stdout, check=True)
for f in glob.glob(os.path.join(ROOT, 'scripts', '*.py')): shutil.copy(f, os.path.join(T, 'scripts', os.path.basename(f)))  # the working scripts, on the committed store
lint = lambda: subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', os.path.join(T, 'scripts', 'lint.py')], cwd=T, capture_output=True, text=True, env={**os.environ, 'SB_ROOT': T})
res = []
def check(name, cond, got=''): res.append(bool(cond)); print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else f'\n     {got}'))
ag = json.load(open(os.path.join(T, 'consumption', 'agreed.json')))
th = open(os.path.join(T, 'themes', 'agent-boundaries.md')).read()
uncited = 'controls-follow-cost-level'
check('fixture: an agreed idea its theme does not cite', ag.get(uncited, {}).get('state') == 'agreed' and f'[[{uncited}]]' not in th)
r0 = lint(); out = r0.stdout
check('an agreed idea its theme does not cite is not a lint error: lint exits 0, with neither removed gate message', r0.returncode == 0 and 'is not cited' not in out and 'shown only through its limits' not in out and 'lint: 0 errors' in out, (r0.returncode, out[-300:], r0.stderr[-300:]))
open(os.path.join(T, 'themes', 'agent-boundaries.md'), 'w').write(th.replace('\n## ', '\nSee [[no-such-item-anywhere]].\n\n## ', 1))
out = lint()
check('a theme link to a missing item is still an error', out.returncode != 0 and '[[no-such-item-anywhere]] is not a live idea or evidence item' in out.stdout, out.stdout[-400:])
shutil.rmtree(T, ignore_errors=True)
print(f'{sum(res)}/{len(res)} cases pass'); sys.exit(0 if all(res) else 1)
