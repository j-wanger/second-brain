# test_batch.py: focused tests for scripts/batch.py gates (Codex review 2026-11-24, items 1, 3 and 7).
#   python3 scripts/tests/test_batch.py      exit 1 if any case fails
# Each case runs a copy of batch.py and store.py in a throwaway git repo under $TMPDIR, with stub lint/index/fitcap/
# signals/fixgap scripts whose results the case sets (STUB_LINT_RC, STUB_UNANSWERED), so no case touches the real store.
import os, sys, json, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); SCRIPTS = os.path.dirname(HERE)
ENV = {**os.environ, 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@t', 'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@t'}
STUBS = {
    'lint': "import os, sys\nrc = int(os.environ.get('STUB_LINT_RC', '0'))\nprint('ERROR x: stub error' if rc else '', f'\\nlint: {rc} errors')\nsys.exit(rc)\n",
    'index': '', 'fitcap': '', 'signals': "print('signals: ok')\n",
    'fixgap': "import os, sys, json\nu = int(os.environ.get('STUB_UNANSWERED', '0'))\nprint(json.dumps({'unanswered': u, 'unclear_waiting_for_owner': 0}))\nsys.exit(1 if u else 0)\n",
}
results = []

def repo(log):
    T = tempfile.mkdtemp(prefix='sb-batchtest-', dir=os.environ.get('TMPDIR'))
    os.makedirs(os.path.join(T, 'scripts')); os.makedirs(os.path.join(T, 'review')); os.makedirs(os.path.join(T, 'runs'))
    for f in ('batch.py', 'store.py'): shutil.copy(os.path.join(SCRIPTS, f), os.path.join(T, 'scripts', f))
    for n, src in STUBS.items(): open(os.path.join(T, 'scripts', n + '.py'), 'w').write(src)
    open(os.path.join(T, 'log.jsonl'), 'w').write(''.join(json.dumps(x) + '\n' for x in log))
    git(T, 'init', '-q', '-b', 'main'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'init')
    return T
def git(T, *a): return subprocess.run(['git', *a], cwd=T, capture_output=True, text=True, env=ENV)
def batch(T, *a, **env):
    return subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', os.path.join(T, 'scripts', 'batch.py'), *a],
                          cwd=T, capture_output=True, text=True, env={**ENV, 'SB_ROOT': T, **env})
def runfile(T, B, k, lines):
    open(os.path.join(T, 'review', f'verify-{B}.{k}.jsonl'), 'w').write(''.join((l if isinstance(l, str) else json.dumps(l)) + '\n' for l in lines))
def check(name, cond, r=None):
    results.append((name, bool(cond)))
    print(('ok   ' if cond else 'FAIL ') + name + ('' if cond or r is None else f'\n     exit {r.returncode}\n     {r.stdout[-600:]}\n     {r.stderr[-600:]}'))

LOG = [{'batch': 'bX', 'action': 'new', 'concept': 'a'}, {'batch': 'bX', 'action': 'none'},
       {'batch': 'bX', 'action': 'attach', 'concept': 'a'}, {'batch': 'bY', 'action': 'refine', 'concept': 'b'}]
OK1 = [{'log_line': 1, 'verdict': 'correct'}, {'log_line': 3, 'verdict': 'wrong', 'failure': 'support'}]

# --- item 1: vmerge accepts only two parsing runs that together judge every material log line
T = repo(LOG)
runfile(T, 'bX', 1, []); runfile(T, 'bX', 2, [])
r = batch(T, 'vmerge', 'bX'); check('vmerge refuses two empty run files', r.returncode != 0 and 'no verdicts' in r.stdout, r)
check('vmerge writes no merged file when refused', not os.path.exists(os.path.join(T, 'review', 'verify-bX.jsonl')))
os.remove(os.path.join(T, 'review', 'verify-bX.2.jsonl')); runfile(T, 'bX', 1, OK1)
r = batch(T, 'vmerge', 'bX'); check('vmerge refuses a single run file without --single', r.returncode != 0 and 'missing review/verify-bX.2.jsonl' in r.stdout, r)
r = batch(T, 'vmerge', 'bX', '--single')
out = json.loads(r.stdout.strip().split('\n')[-1]) if r.returncode == 0 else {}
check('vmerge --single merges one run and records single mode', r.returncode == 0 and out.get('runs') == '1 (single mode)', r)
runfile(T, 'bX', 2, [{'log_line': 1, 'verdict': 'correct'}, '{"log_line": 3}'])
r = batch(T, 'vmerge', 'bX'); check('vmerge refuses a line without a verdict', r.returncode != 0 and 'without valid JSON or a verdict' in r.stdout, r)
runfile(T, 'bX', 2, [{'log_line': 1, 'verdict': 'correct'}, 'not json'])
r = batch(T, 'vmerge', 'bX'); check('vmerge refuses an unparseable line', r.returncode != 0, r)
runfile(T, 'bX', 1, [{'log_line': 1, 'verdict': 'correct'}]); runfile(T, 'bX', 2, [{'log_line': 1, 'verdict': 'wrong'}])
r = batch(T, 'vmerge', 'bX'); check('vmerge refuses when a material line is judged by no run', r.returncode != 0 and 'not judged by this run: [3]' in r.stdout, r)
runfile(T, 'bX', 1, [{'log_line': 1, 'verdict': 'correct'}]); runfile(T, 'bX', 2, [{'log_line': 3, 'verdict': 'correct'}])
r = batch(T, 'vmerge', 'bX'); check('vmerge refuses complementary partial coverage (each run must judge every line)', r.returncode != 0 and 'verify-bX.1.jsonl: 1 of 2 material log lines not judged by this run' in r.stdout, r)
runfile(T, 'bX', 1, [{'log_line': 1, 'verdict': 'banana'}, {'log_line': 3, 'verdict': 'correct'}]); runfile(T, 'bX', 2, [{'log_line': 1, 'verdict': 'correct'}, {'log_line': 3, 'verdict': 'correct'}])
r = batch(T, 'vmerge', 'bX'); check('vmerge refuses an unknown verdict', r.returncode != 0 and 'unknown verdicts' in r.stdout and 'banana' in r.stdout, r)
runfile(T, 'bX', 1, [{'log_line': 'x', 'verdict': 'correct'}, {'log_line': 1, 'verdict': 'correct'}, {'log_line': 3, 'verdict': 'correct'}])
r = batch(T, 'vmerge', 'bX'); check('vmerge refuses a judgment without a numeric log_line', r.returncode != 0 and 'without a numeric log_line' in r.stdout, r)
runfile(T, 'bX', 1, [{'log_line': 1, 'verdict': 'correct'}, {'log_line': 3, 'verdict': 'correct'}]); runfile(T, 'bX', 2, [{'log_line': 3, 'verdict': 'correct'}, {'log_line': 1, 'verdict': 'wrong'}])
r = batch(T, 'vmerge', 'bX')
merged = [json.loads(l) for l in open(os.path.join(T, 'review', 'verify-bX.jsonl'))] if r.returncode == 0 else []
check('vmerge accepts two runs that each cover every material line', r.returncode == 0 and {v['log_line']: v['verdict'] for v in merged} == {1: 'wrong', 3: 'correct'}, r)
r = batch(T, 'vcount', 'bX'); check('vcount counts a covering merged file', r.returncode == 0 and json.loads(r.stdout)['wrong'] == 1, r)
open(os.path.join(T, 'review', 'verify-bX.jsonl'), 'w').write('')
r = batch(T, 'vcount', 'bX'); check('vcount fails on a merged file that judges no material line', r.returncode != 0, r)
r = batch(T, 'vcount', 'bZ'); check('vcount fails on a missing merged file', r.returncode != 0, r)
shutil.rmtree(T, ignore_errors=True)

# --- item 3: merge keeps lane branches and exits nonzero when lint fails on the merged store
def lane_repo():
    T = repo(LOG)
    git(T, 'checkout', '-qb', 'lane-bL')
    os.makedirs(os.path.join(T, 'concepts')); open(os.path.join(T, 'concepts', 'c.md'), 'w').write('x\n')
    json.dump({'batch': 'bL', 'outcome': {'status': 'complete'}}, open(os.path.join(T, 'runs', 'bL.json'), 'w'))
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bL: ingest'); git(T, 'checkout', '-q', 'main')
    return T, git(T, 'rev-parse', 'HEAD').stdout.strip()
T, base = lane_repo()
r = batch(T, 'merge', 'bL', STUB_LINT_RC='1')
out = json.loads(r.stdout.strip().split('\n')[-1]) if r.stdout.strip() else {}
check('merge exits nonzero when lint fails', r.returncode != 0, r)
check('merge keeps the lane branch when lint fails', git(T, 'rev-parse', '--verify', '-q', 'lane-bL').returncode == 0, r)
check('merge prints the rollback to the pre-merge commit', base in out.get('rollback', '') and out.get('lint_ok') is False, r)
shutil.rmtree(T, ignore_errors=True)
T, base = lane_repo()
r = batch(T, 'merge', 'bL')
check('merge exits 0 and removes the lane branch when lint passes', r.returncode == 0 and git(T, 'rev-parse', '--verify', '-q', 'lane-bL').returncode != 0, r)
shutil.rmtree(T, ignore_errors=True)

# --- item 7: audit checks commits, verifier coverage, merged file, fixgap and lint
T = repo(LOG)
git(T, 'commit', '-q', '--allow-empty', '-m', 'bX: ingest 1 sources')
runfile(T, 'bX', 1, OK1); runfile(T, 'bX', 2, OK1)
open(os.path.join(T, 'review', 'verify-bX.jsonl'), 'w').write(''.join(json.dumps(v) + '\n' for v in OK1))
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'f-bX: verifier bX fixes')
r = batch(T, 'audit', 'bX'); out = json.loads(r.stdout) if r.stdout.strip() else {}
check('audit passes a complete batch', r.returncode == 0 and out.get('ok') is True, r)
r = batch(T, 'audit', 'bX', STUB_UNANSWERED='2'); out = json.loads(r.stdout) if r.stdout.strip() else {}
check('audit fails on unanswered verifier judgments', r.returncode != 0 and out.get('failed') == ['fixgap'], r)
r = batch(T, 'audit', 'bX', STUB_LINT_RC='1'); out = json.loads(r.stdout) if r.stdout.strip() else {}
check('audit fails on lint errors', r.returncode != 0 and out.get('failed') == ['lint'], r)
r = batch(T, 'audit', 'bY'); out = json.loads(r.stdout) if r.stdout.strip() else {}
check('audit fails a batch with no ingest commit, runs, merged file or fix commit',
      r.returncode != 0 and set(out.get('failed', [])) == {'ingest_commit', 'verifier_runs', 'merged_verify_file', 'fix_commit'}, r)
os.remove(os.path.join(T, 'review', 'verify-bX.2.jsonl'))
r = batch(T, 'audit', 'bX'); out = json.loads(r.stdout) if r.stdout.strip() else {}
check('audit fails when one verifier run is missing', r.returncode != 0 and out.get('failed') == ['verifier_runs'], r)
shutil.rmtree(T, ignore_errors=True)

print(f'{sum(ok for _, ok in results)}/{len(results)} cases pass')
sys.exit(0 if all(ok for _, ok in results) else 1)
