# test_lint_manifest.py: lint --batch accepts a log line citing a note outside the preregistered sources only when the
# manifest lists it as a dependency source and a retrospective amendment proves, by git, that a file declaring that exact
# path existed at the batch's start commit (or an ancestor) and that the note existed there. The preregistered sources
# list is never rewritten. Real lint on a disposable git copy of the committed store.
#   python3 scripts/tests/test_lint_manifest.py
import os, sys, json, shutil, subprocess, tempfile, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
ENV = {**os.environ, 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@t', 'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@t'}
T = tempfile.mkdtemp(prefix='sb-lintman-', dir=os.environ.get('TMPDIR'))
subprocess.run(['tar', '-x', '-C', T], input=subprocess.run(['git', 'archive', 'HEAD'], cwd=ROOT, capture_output=True).stdout, check=True)
for f in glob.glob(os.path.join(ROOT, 'scripts', '*.py')): shutil.copy(f, os.path.join(T, 'scripts', os.path.basename(f)))
git = lambda *a: subprocess.run(['git', *a], cwd=T, capture_output=True, text=True, env=ENV)
head = lambda: git('rev-parse', 'HEAD').stdout.strip()
SRC, DEP, OTHER = 'sources/owner/2026-11-25-answer-limits-detail-same-item-answered-5275e6b93a79.md', 'sources/repos/DevMortimer__pi-warden.md', 'sources/repos/NousResearch__hermes-agent.md'
open(os.path.join(T, 'review', 'bZ-context.md'), 'w').write(f'Context: the answer acts on {DEP}.\n')
git('init', '-q', '-b', 'main'); git('add', '-A'); git('commit', '-qm', 'store with the context file'); C0 = head()
open(os.path.join(T, 'review', 'late-context.md'), 'w').write(f'Late: {OTHER}.\n'); git('add', '-A'); git('commit', '-qm', 'declared after start'); C1 = head()
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bZ', 'source': SRC, 'concept': None, 'action': 'none', 'why': 'test'}) + '\n'
                                               + json.dumps({'batch': 'bZ', 'source': DEP, 'concept': None, 'action': 'none', 'why': 'test'}) + '\n')
res = []
def check(name, cond, got=''): res.append(bool(cond)); print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else f'\n     {got}'))
def lint(man):
    json.dump(man, open(os.path.join(T, 'runs', 'bZ.json'), 'w'))
    r = subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', os.path.join(T, 'scripts', 'lint.py'), '--batch', 'bZ'], cwd=T, capture_output=True, text=True, env={**ENV, 'SB_ROOT': T})
    return r
base = {'batch': 'bZ', 'sources': [SRC], 'start_commit': C0}
am = lambda **o: {'retrospective': True, 'reason': 'the owner answer acts on this note', 'preregistered_in': {'commit': C0, 'path': 'review/bZ-context.md'}, 'added': {'dependency_sources': [DEP]}, **o}
def ok(m):
    r = lint(m); return r.returncode == 0 and not [l for l in r.stdout.split('\n') if 'runs/bZ.json' in l], r
def bad(m, diag):
    r = lint(m); return r.returncode != 0 and any('runs/bZ.json' in l and diag in l for l in r.stdout.split('\n')), r
def chk(name, pair): good, r = pair; check(name, good, f'exit {r.returncode}\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}')
NOTIN, NOAM = 'which is not in the manifest', 'has no valid amendment'
chk('a cited note outside the manifest: lint exits nonzero with the manifest diagnostic', bad(base, NOTIN))
chk('listed as a dependency without an amendment: nonzero, no-valid-amendment diagnostic', bad({**base, 'dependency_sources': [DEP]}, NOAM))
chk('a valid retrospective amendment, proven by git at the start commit: lint exits 0', ok({**base, 'dependency_sources': [DEP], 'amendments': [am()]}))
chk('a fabricated declaration path: rejected', bad({**base, 'dependency_sources': [DEP], 'amendments': [am(preregistered_in={'commit': C0, 'path': 'review/no-such-file.md'})]}, NOAM))
chk('a declaration added only after the start commit: rejected', bad({**base, 'dependency_sources': [DEP], 'amendments': [am(preregistered_in={'commit': C1, 'path': 'review/bZ-context.md'})]}, NOAM))
chk('a dependency the declaration does not name: rejected', bad({**base, 'dependency_sources': [OTHER], 'amendments': [am(added={'dependency_sources': [OTHER]})]}, NOAM))
for nm, x in (('short commit', am(preregistered_in={'commit': C0[:12], 'path': 'review/bZ-context.md'})), ('plain-string reference', am(preregistered_in='review/bZ-context.md')),
              ('not retrospective', am(retrospective=False)), ('no reason', am(reason=''))):
    chk(f'malformed amendment ({nm}): rejected', bad({**base, 'dependency_sources': [DEP], 'amendments': [x]}, NOAM))
shutil.rmtree(T, ignore_errors=True)
print(f'{sum(res)}/{len(res)} cases pass'); sys.exit(0 if all(res) else 1)
