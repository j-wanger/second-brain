# test_batch.py: focused tests for scripts/batch.py gates (Codex review 2026-11-24, items 1, 3 and 7; validate-before-main 2026-11-25).
#   python3 scripts/tests/test_batch.py      exit 1 if any case fails
# Each case runs a copy of batch.py and store.py in a throwaway git repo under $TMPDIR, with stub lint/index/fitcap/
# signals/fixgap scripts whose results the case sets (STUB_LINT_RC, STUB_UNANSWERED), so no case touches the real store.
import os, sys, json, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); SCRIPTS = os.path.dirname(HERE)
ENV = {**os.environ, 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@t', 'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@t'}
STUBS = {
    'lint': "import os, sys\nrc = int(os.environ.get('STUB_LINT_RC', '0'))\nexp = os.environ.get('STUB_LINT_EXPECT')\nif exp is not None:\n    f = os.path.join(os.environ['SB_ROOT'], 'concepts', 'c.md'); got = open(f).read() if os.path.exists(f) else None\n    open(os.environ['STUB_LINT_LOG'], 'a').write(repr(got) + '\\n'); rc = rc or int(got != exp)\nif os.environ.get('STUB_LINT_FAIL_BATCH') and '--batch' in sys.argv: rc = 1\nrej = os.environ.get('STUB_LINT_REJECT')\nif rej is not None:\n    f = os.path.join(os.environ['SB_ROOT'], 'concepts', 'c.md'); rc = rc or int(os.path.exists(f) and open(f).read() == rej)\nprint('ERROR x: stub error' if rc else '', f'\\nlint: {rc} errors')\nsys.exit(rc)\n",
    'index': "import os\nopen(os.path.join(os.environ['SB_ROOT'], 'INDEX.md'), 'a').write('i\\n')\nv = os.environ.get('STUB_INDEX_WRITES_C')\nif v: open(os.path.join(os.environ['SB_ROOT'], 'concepts', 'c.md'), 'w').write(v)\n",
    'fitcap': "import os, subprocess\nm = os.environ.get('STUB_MOVE_MAIN')\nif m: subprocess.run(['git', '-C', os.environ['STUB_ROOT'], 'update-ref', 'refs/heads/main', m], check=True)\n",
    'signals': "print('signals: ok')\n",
    'fixgap': "import os, sys, json\nu = int(os.environ.get('STUB_UNANSWERED', '0'))\nprint(json.dumps({'unanswered': u, 'unclear_waiting_for_owner': 0}))\nsys.exit(1 if u else 0)\n",
}
results = []

def repo(log):
    T = tempfile.mkdtemp(prefix='sb-batchtest-', dir=os.environ.get('TMPDIR'))
    os.makedirs(os.path.join(T, 'scripts')); os.makedirs(os.path.join(T, 'review')); os.makedirs(os.path.join(T, 'runs'))
    for f in ('batch.py', 'store.py', 'completion.py', 'coverage.py', 'decisions.py'): shutil.copy(os.path.join(SCRIPTS, f), os.path.join(T, 'scripts', f))
    for n, src in STUBS.items(): open(os.path.join(T, 'scripts', n + '.py'), 'w').write(src)
    open(os.path.join(T, 'log.jsonl'), 'w').write(''.join(json.dumps(x) + '\n' for x in log))
    json.dump(['bX', 'bY', 'bZ'], open(os.path.join(T, 'runs', 'legacy-binding.json'), 'w'))  # explicit legacy ids for the fixture
    json.dump(['bS', 'b191'], open(os.path.join(T, 'runs', 'retrieval-exempt.json'), 'w'))  # binding/completion fixtures exempt from retrieval packets, explicitly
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
    print(('ok   ' if cond else 'FAIL ') + name + ('' if cond or r is None else f'\n     exit {r.returncode}\n     {r.stdout[-6000:]}\n     {r.stderr[-600:]}'))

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
    open(os.path.join(T, 'notes.txt'), 'w').write('tracked, outside the store paths\n'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'notes')
    git(T, 'checkout', '-qb', 'lane-bL')
    os.makedirs(os.path.join(T, 'concepts')); open(os.path.join(T, 'concepts', 'c.md'), 'w').write('x\n')
    json.dump({'batch': 'bL', 'outcome': {'status': 'complete'}}, open(os.path.join(T, 'runs', 'bL.json'), 'w'))
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bL: ingest'); git(T, 'checkout', '-q', 'main')
    return T, git(T, 'rev-parse', 'HEAD').stdout.strip()
def head(T, ref='HEAD'): return git(T, 'rev-parse', ref).stdout.strip()
def last_json(r):
    try: return json.loads(r.stdout.strip().split('\n')[-1])
    except (ValueError, IndexError): return {}
T, base = lane_repo()
r = batch(T, 'merge', 'bL', STUB_LINT_RC='1'); out = last_json(r)
check('merge exits nonzero when lint fails', r.returncode != 0, r)
check('merge keeps the lane branch when lint fails', git(T, 'rev-parse', '--verify', '-q', 'lane-bL').returncode == 0, r)
check('a failing candidate leaves main exactly at the pre-merge commit', head(T, 'main') == base and out.get('main_unchanged') is True and out.get('lint_ok') is False, r)
check('after a failing candidate, main is checked out and the candidate branch is kept for repair',
      git(T, 'symbolic-ref', '--short', 'HEAD').stdout.strip() == 'main' and git(T, 'rev-parse', '--verify', '-q', out.get('candidate_kept', '-')).returncode == 0, r)
shutil.rmtree(T, ignore_errors=True)
T, base = lane_repo()
r = batch(T, 'merge', 'bL'); out = last_json(r)
check('merge exits 0 and removes the lane branch when lint passes', r.returncode == 0 and git(T, 'rev-parse', '--verify', '-q', 'lane-bL').returncode != 0, r)
check('a passing merge moves main to exactly the validated candidate commit', out.get('candidate_commit') and head(T, 'main') == out['candidate_commit'] and head(T, 'main') != base, r)
check('a passing merge deletes the candidate branch and leaves main checked out',
      git(T, 'rev-parse', '--verify', '-q', out.get('candidate', '-')).returncode != 0 and git(T, 'symbolic-ref', '--short', 'HEAD').stdout.strip() == 'main', r)
shutil.rmtree(T, ignore_errors=True)
# main moves while the candidate is being built (the stub fitcap advances the live main): the stale candidate is refused
T, base = lane_repo()
git(T, 'commit', '-q', '--allow-empty', '-m', 'other work'); other = head(T); git(T, 'reset', '-q', '--hard', base)
r = batch(T, 'merge', 'bL', STUB_MOVE_MAIN=other, STUB_ROOT=T); out = last_json(r)
check('a candidate built against an old main is refused and main keeps the newer commit', r.returncode != 0 and head(T, 'main') == other and 'stale' in out.get('why', ''), r)
shutil.rmtree(T, ignore_errors=True)
# r10 #1: what lint checked is exactly what main receives. A pre-commit hook in the live repository rewrites the file;
# and in a second case the content changes before the commit (the stub index writes it), so lint must see the committed bytes
T, base = lane_repo(); LOGF = os.path.join(T, '..', os.path.basename(T) + '-lint.log')
hook = os.path.join(T, '.git', 'hooks', 'pre-commit'); open(hook, 'w').write('#!/bin/sh\nprintf "UNVALIDATED\\n" > concepts/c.md 2>/dev/null; git add concepts/c.md 2>/dev/null; exit 0\n'); os.chmod(hook, 0o755)
r = batch(T, 'merge', 'bL', STUB_LINT_EXPECT='x\n', STUB_LINT_LOG=LOGF); out = last_json(r)
checked = open(LOGF).read().split('\n')[-2] if os.path.exists(LOGF) else None
promoted = git(T, 'show', 'main:concepts/c.md').stdout
check('the content lint checked equals the content promoted to main (a live-repo commit hook cannot alter it)',
      r.returncode == 0 and checked == repr(promoted) and promoted == 'x\n' and out.get('validated_tree') == git(T, 'rev-parse', 'main^{tree}').stdout.strip(), r)
shutil.rmtree(T, ignore_errors=True); os.path.exists(LOGF) and os.remove(LOGF)
T, base = lane_repo(); LOGF = os.path.join(T, '..', os.path.basename(T) + '-lint.log')
r = batch(T, 'merge', 'bL', STUB_LINT_EXPECT='x\n', STUB_LINT_LOG=LOGF, STUB_INDEX_WRITES_C='UNVALIDATED\n'); out = last_json(r)
check('content changed before the commit is what lint checks: it fails and main is unchanged',
      r.returncode != 0 and head(T, 'main') == base and open(LOGF).read().strip().endswith(repr('UNVALIDATED\n')), r)
shutil.rmtree(T, ignore_errors=True); os.path.exists(LOGF) and os.remove(LOGF)
# r10 #2: a retry never resets a kept candidate; the repaired candidate can be validated and promoted with merge-resume
T, base = lane_repo()
r1 = batch(T, 'merge', 'bL', STUB_LINT_RC='1'); c1 = last_json(r1).get('candidate_kept', '-')
git(T, 'checkout', '-q', c1); open(os.path.join(T, 'concepts', 'repair.md'), 'w').write('repair\n'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'repair'); repaired = head(T)
git(T, 'checkout', '-q', 'main')
r2 = batch(T, 'merge', 'bL', STUB_LINT_RC='1'); c2 = last_json(r2).get('candidate_kept', '-')
check('a retry keeps the earlier candidate and its committed repair (new unique candidate ref)',
      r2.returncode != 0 and c1 != c2 and head(T, c1) == repaired and git(T, 'cat-file', '-e', f'{c1}:concepts/repair.md').returncode == 0, r2)
r3 = batch(T, 'merge-resume', c1); out = last_json(r3)
check('merge-resume validates the repaired candidate and moves main to exactly that commit',
      r3.returncode == 0 and head(T, 'main') == repaired and os.path.exists(os.path.join(T, 'concepts', 'repair.md')) and git(T, 'rev-parse', '--verify', '-q', c1).returncode != 0, r3)
shutil.rmtree(T, ignore_errors=True)
# r10 #3: unrelated untracked work in the live checkout is never swept into main; this round's verifier file is carried
T, base = lane_repo()
os.makedirs(os.path.join(T, 'evidence'), exist_ok=True); open(os.path.join(T, 'evidence', 'unrelated-draft.md'), 'w').write('draft\n')
open(os.path.join(T, 'review', 'verify-bL.jsonl'), 'w').write('{}\n'); open(os.path.join(T, 'review', 'unrelated.txt'), 'w').write('keep out\n')
r = batch(T, 'merge', 'bL'); out = last_json(r)
in_main = lambda f: git(T, 'cat-file', '-e', f'main:{f}').returncode == 0
check('an unrelated untracked draft stays out of main and stays on disk',
      r.returncode == 0 and not in_main('evidence/unrelated-draft.md') and os.path.exists(os.path.join(T, 'evidence', 'unrelated-draft.md')) and not in_main('review/unrelated.txt'), r)
check("this round's verifier file is committed to main and the checkout is clean afterwards",
      in_main('review/verify-bL.jsonl') and in_main('concepts/c.md') and not git(T, 'status', '--porcelain', '--untracked-files=no').stdout.strip(), r)
shutil.rmtree(T, ignore_errors=True)
# an untracked file at a path the merge writes, with different content, refuses before main moves
T, base = lane_repo()
open(os.path.join(T, 'concepts_dummy'), 'w').write(''); os.makedirs(os.path.join(T, 'concepts'), exist_ok=True); open(os.path.join(T, 'concepts', 'c.md'), 'w').write('local draft\n')
r = batch(T, 'merge', 'bL'); out = last_json(r)
check('an untracked file that differs from what the merge writes at its path refuses, main unchanged, file kept',
      r.returncode != 0 and head(T, 'main') == base and open(os.path.join(T, 'concepts', 'c.md')).read() == 'local draft\n', r)
shutil.rmtree(T, ignore_errors=True)
# r11 #1: merge-resume run from the repaired candidate branch refuses (the destination is never inferred from HEAD)
T, base = lane_repo()
c1 = last_json(batch(T, 'merge', 'bL', STUB_LINT_RC='1')).get('candidate_kept', '-')
git(T, 'checkout', '-q', c1); open(os.path.join(T, 'concepts', 'repair.md'), 'w').write('repair\n'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'repair'); repaired = head(T)
r = batch(T, 'merge-resume', c1)
check('merge-resume from the candidate branch refuses, names the checkout to use, and leaves main and the candidate alone',
      r.returncode != 0 and 'git checkout main' in (r.stdout + r.stderr) and head(T, 'main') == base and head(T, c1) == repaired, r)
git(T, 'checkout', '-q', 'main'); r = batch(T, 'merge-resume', c1)
check('the same resume from main then promotes exactly the repaired commit', r.returncode == 0 and head(T, 'main') == repaired, r)
shutil.rmtree(T, ignore_errors=True)
# --into names another destination; it must be the checked-out branch
T, base = lane_repo()
git(T, 'branch', 'release', base)
r = batch(T, 'merge', 'bL', '--into', 'release')
check('--into a branch that is not checked out refuses and changes nothing', r.returncode != 0 and head(T, 'release') == base and head(T, 'main') == base, r)
git(T, 'checkout', '-q', 'release'); r = batch(T, 'merge', 'bL', '--into', 'release'); out = last_json(r)
check('--into the checked-out branch promotes that branch only', r.returncode == 0 and head(T, 'release') == out.get('validated_commit') and head(T, 'main') == base, r)
shutil.rmtree(T, ignore_errors=True)
# r11 #2: the ref is promoted but the checkout cannot follow (index locked): a nonzero PARTIAL result, recovery state kept
T, base = lane_repo()
open(os.path.join(T, '.git', 'index.lock'), 'w').write('')
r = batch(T, 'merge', 'bL'); out = last_json(r)
check('a checkout failure after promotion exits nonzero as PARTIAL, says main moved, and keeps candidate and lane',
      r.returncode != 0 and 'PARTIAL' in (r.stdout + r.stderr) and out.get('main_unchanged') is False and head(T, 'main') == out.get('validated_commit')
      and git(T, 'rev-parse', '--verify', '-q', out.get('candidate_kept') or '-').returncode == 0 and git(T, 'rev-parse', '--verify', '-q', 'lane-bL').returncode == 0, r)
os.remove(os.path.join(T, '.git', 'index.lock'))
rec = git(T, 'read-tree', '-m', '-u', base, out.get('validated_commit', 'HEAD'))
check('the printed recovery brings the checkout to the promoted commit', rec.returncode == 0 and os.path.exists(os.path.join(T, 'concepts', 'c.md')) and not git(T, 'status', '--porcelain', '--untracked-files=no').stdout.strip(), rec)
shutil.rmtree(T, ignore_errors=True)
# r11 #3: export attributes cannot hide a file from validation (the tree is written out from its blobs)
T, base = lane_repo()
open(os.path.join(T, '.gitattributes'), 'w').write('concepts/c.md export-ignore\n'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'attrs'); base = head(T)
r = batch(T, 'merge', 'bL', STUB_LINT_REJECT='x\n'); out = last_json(r)
check('an export-ignore attribute does not hide the committed file from lint: the bad content is seen and main is unchanged',
      r.returncode != 0 and head(T, 'main') == base and out.get('lint_ok') is False, r)
shutil.rmtree(T, ignore_errors=True)
# --- revision binding (snapshot-v1): the review target is pinned at close; runs and the merged file must match it
def bound_repo():
    T = repo([{'batch': 'b0', 'action': 'none'}])
    json.dump({'batch': 'bS', 'binding': 'snapshot-v1', 'sources': [], 'start_commit': head(T)}, open(os.path.join(T, 'runs', 'bS.json'), 'w'))
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bS: preregister'); pre = head(T)
    os.makedirs(os.path.join(T, 'concepts')); open(os.path.join(T, 'concepts', 'a.md'), 'w').write('a v1\n')
    open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bS', 'action': 'new', 'concept': 'a'}) + '\n' + json.dumps({'batch': 'bS', 'action': 'attach', 'concept': 'a'}) + '\n')
    r = batch(T, 'close', 'bS', 'report'); snap = json.loads(r.stdout.strip().split('\n')[-1]).get('snapshot') if r.stdout.strip() else None
    return T, pre, snap
def sruns(T, s1, s2, sb2=None):
    l = lambda s, sb=None: [{'log_line': 2, 'verdict': 'wrong', 'failure': 'use', 'should_be': sb or 'fix A', 'snapshot': s, 'concept': 'a', 'action': 'new'}, {'log_line': 3, 'verdict': 'correct', 'snapshot': s, 'concept': 'a', 'action': 'attach'}]
    runfile(T, 'bS', 1, [{k: v for k, v in x.items() if v is not None} for x in l(s1)]); runfile(T, 'bS', 2, [{k: v for k, v in x.items() if v is not None} for x in l(s2, sb2)])
def audit_rb(T):
    r = batch(T, 'audit', 'bS'); out = json.loads(r.stdout) if r.stdout.strip() else {}
    return r, out.get('checks', {}).get('revision_binding', {})
T, pre, snap = bound_repo()
tg = (lambda f: json.load(open(f)) if os.path.exists(f) else {})(os.path.join(T, 'review', 'targets', 'bS.json'))
check('binding: close pins the review target (full hash, version 1) and commits it', snap and tg.get('snapshot') == snap and tg.get('version') == 1 and git(T, 'cat-file', '-e', 'HEAD:review/targets/bS.json').returncode == 0)
sruns(T, None, None); r = batch(T, 'vmerge', 'bS')
check('binding: vmerge refuses runs that do not name the commit they judged', r.returncode != 0 and 'name no snapshot' in r.stdout, r)
open(os.path.join(T, 'concepts', 'a.md'), 'w').write('a v2, changed after close\n'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'change a'); later = head(T)
sruns(T, snap, later); r = batch(T, 'vmerge', 'bS')
check('binding: vmerge refuses runs that judged different commits', r.returncode != 0 and 'judged different commits' in r.stdout, r)
sruns(T, later, later); r = batch(T, 'vmerge', 'bS')
check('binding (r12 #1): runs on a later commit inside the post-ingest, pre-fix window are refused: not the pinned target', r.returncode != 0 and 'pinned review target v1' in r.stdout, r)
sruns(T, pre, pre); r = batch(T, 'vmerge', 'bS')
check('binding: vmerge refuses a snapshot from before the ingest', r.returncode != 0, r)
sruns(T, snap[:12], snap[:12]); r = batch(T, 'vmerge', 'bS')
check('binding: vmerge refuses an abbreviated hash', r.returncode != 0, r)
sruns(T, snap, snap, sb2='fix B'); r = batch(T, 'vmerge', 'bS')
merged = [json.loads(l) for l in open(os.path.join(T, 'review', 'verify-bS.jsonl'))] if r.returncode == 0 else []
check('binding: vmerge binds verdicts to the pinned snapshot (file and blob as of that commit)',
      r.returncode == 0 and json.loads(r.stdout).get('binding') == 'snapshot-v1' and all(v.get('judged', {}).get('commit') == snap and v['judged'].get('blob') == head(T, f'{snap}:concepts/a.md') for v in merged), r)
check("vmerge keeps both runs' different should_be", any(v.get('should_be_by_run') in ({'1': 'fix A', '2': 'fix B'}, {1: 'fix A', 2: 'fix B'}) for v in merged), r)
git(T, 'add', '-A'); open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'refine', 'concept': 'a', 'why': 'verifier bS (log 2): fixed'}) + '\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'f-bS: verifier bS fixes'); fixed = head(T)
vf = os.path.join(T, 'review', 'verify-bS.jsonl'); good = open(vf).read()
r, rb = audit_rb(T)
check('binding: audit passes a complete merged file bound to the pinned target', rb.get('ok') is True and rb.get('snapshot') == snap and rb.get('target_version') == 1, r)
rows = [json.loads(l) for l in good.splitlines()]
for v in rows: v['judged']['file'] = 'evidence/nonexistent.md'; v['judged']['blob'] = '0' * 40
open(vf, 'w').write(''.join(json.dumps(v) + '\n' for v in rows)); r, rb = audit_rb(T)
check('binding (r12 #2): audit fails merged rows whose file/blob do not match the pinned commit', rb.get('ok') is False and any('judged' in p for p in rb.get('problems', [])), r)
open(vf, 'w').write(good.splitlines()[0] + '\n'); r, rb = audit_rb(T)
check('binding (r12 #2): audit fails a merged file missing a material verdict', rb.get('ok') is False and any('lacks verdicts for material lines [3]' in p for p in rb.get('problems', [])), r)
rows = [json.loads(l) for l in good.splitlines()]; rows[0]['verdict'] = 'correct'; rows[0]['votes'] = {'1': 'correct', '2': 'correct'}
open(vf, 'w').write(''.join(json.dumps(v) + '\n' for v in rows)); r, rb = audit_rb(T)
check('binding: audit fails a merged verdict that disagrees with the runs', rb.get('ok') is False and any('verdict' in p for p in rb.get('problems', [])), r)
open(vf, 'w').write(good)
sruns(T, fixed, fixed); r = batch(T, 'vmerge', 'bS')
check('binding: vmerge refuses runs on a commit after the fix', r.returncode != 0, r)
r = batch(T, 'retarget', 'bS', later, 'a.md was revised on purpose'); tg = (lambda f: json.load(open(f)) if os.path.exists(f) else {})(os.path.join(T, 'review', 'targets', 'bS.json'))
sruns(T, later, later); r2 = batch(T, 'vmerge', 'bS')
check('binding: an explicit retarget makes a new target version, and runs on it are then accepted', r.returncode == 0 and tg.get('version') == 2 and tg.get('snapshot') == later and r2.returncode == 0, r2)
shutil.rmtree(T, ignore_errors=True)
# r13 #1: a judgment's target comes from the pinned log line; stripping or changing its concept cannot drop the binding
def fixed_audit(T):  # ingest-and-fix markers so audit's other checks pass; returns (vmerge result, audit result, revision_binding)
    r = batch(T, 'vmerge', 'bS'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bS: merged verdicts')
    open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'refine', 'concept': 'a', 'why': 'verifier bS (log 2): fixed'}) + '\n')
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'f-bS: verifier bS fixes')
    a, rb = audit_rb(T); return r, a, rb
T, pre, snap = bound_repo(); sruns(T, snap, snap)
r, a, rb = fixed_audit(T); out = json.loads(r.stdout) if r.returncode == 0 else {}
check('r13 control: a valid bound batch merges with every material verdict bound to a blob, and audits clean', r.returncode == 0 and out.get('bound_to_blob') == 2 and rb.get('ok') is True, a)
shutil.rmtree(T, ignore_errors=True)
T, pre, snap = bound_repo(); sruns(T, snap, snap)
for k in (1, 2):
    f = os.path.join(T, 'review', f'verify-bS.{k}.jsonl'); rows = [json.loads(l) for l in open(f)]
    for v in rows: v.pop('concept', None)
    open(f, 'w').write(''.join(json.dumps(v) + '\n' for v in rows))
r, a, rb = fixed_audit(T); out = json.loads(r.stdout) if r.returncode == 0 else {}
check('r13 #1: with the concept field stripped from every judgment, verdicts are still bound from the pinned log (2 of 2)', r.returncode == 0 and out.get('bound_to_blob') == 2 and rb.get('ok') is True, r)
shutil.rmtree(T, ignore_errors=True)
T, pre, snap = bound_repo(); sruns(T, snap, snap)
f = os.path.join(T, 'review', 'verify-bS.1.jsonl'); rows = [json.loads(l) for l in open(f)]; rows[0]['concept'] = 'zzz'
open(f, 'w').write(''.join(json.dumps(v) + '\n' for v in rows)); r = batch(T, 'vmerge', 'bS')
check('r13 #1: a judgment naming a different concept from its pinned log line is refused', r.returncode != 0 and 'pinned log line names' in r.stdout, r)
shutil.rmtree(T, ignore_errors=True)
T, pre, snap = bound_repo()
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bS', 'action': 'refine', 'concept': 'ghost'}) + '\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'more'); r0 = batch(T, 'retarget', 'bS', head(T), 'added line 4'); snap2 = head(T, 'HEAD~1')
l3 = lambda s: [{'log_line': 2, 'verdict': 'correct', 'snapshot': s}, {'log_line': 3, 'verdict': 'correct', 'snapshot': s}, {'log_line': 4, 'verdict': 'correct', 'snapshot': s}]
runfile(T, 'bS', 1, l3(snap2)); runfile(T, 'bS', 2, l3(snap2)); r = batch(T, 'vmerge', 'bS')
check('r13 #1: a target that resolves to no concept or evidence file is refused, not silently unbound', r.returncode != 0 and "'ghost' does not resolve" in r.stdout, r)
shutil.rmtree(T, ignore_errors=True)
T, pre, snap = bound_repo()
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bS', 'action': 'merge', 'concept': 'gone'}) + '\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'merge away'); batch(T, 'retarget', 'bS', head(T), 'merge line'); snap2 = head(T, 'HEAD~1')
runfile(T, 'bS', 1, l3(snap2)); runfile(T, 'bS', 2, l3(snap2)); r = batch(T, 'vmerge', 'bS')
merged = [json.loads(l) for l in open(os.path.join(T, 'review', 'verify-bS.jsonl'))] if r.returncode == 0 else []
check('r13 #1: a logged merge whose idea file is gone is recorded as absent, not refused or invented', r.returncode == 0 and any((v.get('judged') or {}).get('absent') for v in merged if v.get('log_line') == 4), r)
shutil.rmtree(T, ignore_errors=True)
# r13 #2: missed-item (and every other) rows are part of the checked merged result
T, pre, snap = bound_repo(); sruns(T, snap, snap)
f = os.path.join(T, 'review', 'verify-bS.1.jsonl'); open(f, 'a').write(json.dumps({'action': 'missed', 'concept': None, 'verdict': 'wrong', 'should_be': 'Capture omitted finding', 'snapshot': snap}) + '\n')
r = batch(T, 'vmerge', 'bS'); vf = os.path.join(T, 'review', 'verify-bS.jsonl'); full = open(vf).read()
check('r13 #2 control: vmerge keeps the missed item as a merged row', r.returncode == 0 and sum(1 for l in full.splitlines() if '"missed"' in l) == 1, r)
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'merged')
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'refine', 'concept': 'a', 'why': 'verifier bS (log 2): fixed'}) + '\n'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'f-bS: verifier bS fixes')
open(vf, 'w').write(''.join(l + '\n' for l in full.splitlines() if '"missed"' not in l)); a, rb = audit_rb(T)
check('r13 #2: deleting the missed-item row from the merged file fails the audit', rb.get('ok') is False and any("'missed'" in p for p in rb.get('problems', [])), a)
open(vf, 'w').write(full.replace('Capture omitted finding', 'Ignore it')); a, rb = audit_rb(T)
check('r13 #2: altering the missed-item row fails the audit', rb.get('ok') is False, a)
open(vf, 'w').write(full + full.splitlines()[-1] + '\n'); a, rb = audit_rb(T)
check('r13 #2: duplicating a row fails the audit', rb.get('ok') is False, a)
open(vf, 'w').write(full); a, rb = audit_rb(T)
check('r13 #2: the untouched merged file with its missed item audits clean', rb.get('ok') is True, a)
shutil.rmtree(T, ignore_errors=True)
# r14 #1: every original judgment in each run is validated before merging, so neither run order nor the kept row matters
def edit_run(T, k, fn):
    f = os.path.join(T, 'review', f'verify-bS.{k}.jsonl'); rows = [json.loads(l) for l in open(f)]; fn(rows)
    open(f, 'w').write(''.join(json.dumps(v) + '\n' for v in rows))
def bad_first(rows): rows[0]['concept'] = 'zzz'
T, pre, snap = bound_repo(); sruns(T, snap, snap); edit_run(T, 2, bad_first); r = batch(T, 'vmerge', 'bS')
check('r14 #1: a wrong target in run 2 only (the row the merge would drop) is refused', r.returncode != 0 and "run 2 row 1: line 2 names concept 'zzz'" in r.stdout, r)
f1, f2 = (os.path.join(T, 'review', f'verify-bS.{k}.jsonl') for k in (1, 2)); a1, a2 = open(f1).read(), open(f2).read()
open(f1, 'w').write(a2); open(f2, 'w').write(a1); r = batch(T, 'vmerge', 'bS')
check('r14 #1: the same runs swapped are refused the same way', r.returncode != 0 and "run 1 row 1: line 2 names concept 'zzz'" in r.stdout, r)
shutil.rmtree(T, ignore_errors=True)
T, pre, snap = bound_repo(); sruns(T, snap, snap); r, a, rb = fixed_audit(T)
edit_run(T, 2, bad_first); a, rb = audit_rb(T)
check('r14 #1: audit validates the original runs too (a bad run 2 fails even when the merged file is unchanged)', rb.get('ok') is False and any("run 2 row 1" in p for p in rb.get('problems', [])), a)
shutil.rmtree(T, ignore_errors=True)
# r14 #2: rows that judge a material line cannot exempt themselves by calling themselves hub or missed
T, pre, snap = bound_repo()
hubrows = [{'log_line': 2, 'verdict': 'accept', 'snapshot': snap, 'concept': 'a', 'action': 'hub'}, {'log_line': 3, 'verdict': 'accept', 'snapshot': snap, 'concept': 'zzz', 'action': 'hub'}]
runfile(T, 'bS', 1, hubrows); runfile(T, 'bS', 2, hubrows); r = batch(T, 'vmerge', 'bS')
check('r14 #2: material lines judged by rows calling themselves hub are refused', r.returncode != 0 and 'judges material line 2 but calls itself hub' in r.stdout, r)
miss = [{'log_line': 2, 'verdict': 'wrong', 'snapshot': snap, 'action': 'missed', 'should_be': 'x'}, {'log_line': 3, 'verdict': 'correct', 'snapshot': snap}]
runfile(T, 'bS', 1, miss); runfile(T, 'bS', 2, miss); r = batch(T, 'vmerge', 'bS')
check('r14 #2: a material line judged by a row calling itself missed is refused', r.returncode != 0 and 'calls itself missed' in r.stdout, r)
shutil.rmtree(T, ignore_errors=True)
# genuine extra rows stay supported: a hub judgment on an existing proposal and a missed item, beside full material coverage
T, pre, snap = bound_repo()
os.makedirs(os.path.join(T, 'hubs', 'proposed')); open(os.path.join(T, 'hubs', 'proposed', 'hp.md'), 'w').write('proposal\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'proposal'); batch(T, 'retarget', 'bS', head(T), 'hub proposal added'); snap2 = head(T, 'HEAD~1')
extra = lambda s: [{'log_line': 2, 'verdict': 'correct', 'snapshot': s}, {'log_line': 3, 'verdict': 'correct', 'snapshot': s},
                   {'action': 'hub', 'concept': 'hp', 'verdict': 'accept', 'snapshot': s}, {'action': 'missed', 'concept': None, 'verdict': 'wrong', 'should_be': 'add y', 'snapshot': s}]
runfile(T, 'bS', 1, extra(snap2)); runfile(T, 'bS', 2, extra(snap2)); r = batch(T, 'vmerge', 'bS')
merged = [json.loads(l) for l in open(os.path.join(T, 'review', 'verify-bS.jsonl'))] if r.returncode == 0 else []
check('r14 control: genuine hub and missed rows beside full material coverage are accepted and kept',
      r.returncode == 0 and any(v.get('action') == 'hub' for v in merged) and any(v.get('action') == 'missed' for v in merged), r)
bad_hub = lambda s: extra(s)[:2] + [{'action': 'hub', 'concept': 'nope', 'verdict': 'accept', 'snapshot': s}]
runfile(T, 'bS', 1, bad_hub(snap2)); runfile(T, 'bS', 2, bad_hub(snap2)); r = batch(T, 'vmerge', 'bS')
check('r14: a hub judgment on a proposal that does not exist at the target is refused', r.returncode != 0 and "hub proposal 'nope' does not exist" in r.stdout, r)
odd = lambda s: extra(s)[:2] + [{'action': 'attach', 'concept': 'a', 'verdict': 'correct', 'snapshot': s}]
runfile(T, 'bS', 1, odd(snap2)); runfile(T, 'bS', 2, odd(snap2)); r = batch(T, 'vmerge', 'bS')
check('r14: a row with no log_line that is neither hub nor missed is refused', r.returncode != 0 and ('must be a hub judgment or a missed item' in r.stdout or 'without a numeric log_line' in r.stdout), r)
shutil.rmtree(T, ignore_errors=True)
# r13 #3 (lane path, inactive): a closed snapshot-v1 lane carries its own review target; merge accepts that path only
T = repo([{'batch': 'b0', 'action': 'none'}])
git(T, 'checkout', '-qb', 'lane-b191')
json.dump({'batch': 'b191', 'binding': 'snapshot-v1', 'sources': [], 'start_commit': head(T)}, open(os.path.join(T, 'runs', 'b191.json'), 'w'))
os.makedirs(os.path.join(T, 'concepts')); open(os.path.join(T, 'concepts', 'c.md'), 'w').write('x\n')
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'b191', 'action': 'new', 'concept': 'c'}) + '\n')
rc = batch(T, 'close', 'b191', 'r'); git(T, 'checkout', '-q', 'main'); r = batch(T, 'merge', 'b191'); out = last_json(r)
check('r13 #3: a closed snapshot-v1 lane merges with its own review target', rc.returncode == 0 and r.returncode == 0 and out.get('merged') == ['b191'] and git(T, 'cat-file', '-e', 'main:review/targets/b191.json').returncode == 0, r)
shutil.rmtree(T, ignore_errors=True)
T = repo([{'batch': 'b0', 'action': 'none'}])
git(T, 'checkout', '-qb', 'lane-b192')
json.dump({'batch': 'b192', 'outcome': {'status': 'complete'}}, open(os.path.join(T, 'runs', 'b192.json'), 'w'))
os.makedirs(os.path.join(T, 'review', 'targets')); open(os.path.join(T, 'review', 'targets', 'b999.json'), 'w').write('{}\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'b192: ingest'); git(T, 'checkout', '-q', 'main'); r = batch(T, 'merge', 'b192'); out = last_json(r)
check("r13 #3: a lane carrying another batch's review target is still refused", r.returncode != 0 and 'review/targets/b999.json' in json.dumps(out.get('failed', [])), r)
shutil.rmtree(T, ignore_errors=True)
# --- final state after repairs (snapshot-v1): batch fix pins a separate final target; audit confirms only verified repairs
def fixed_bound(sb2=None, extra1=None):
    T, pre, snap = bound_repo(); sruns(T, snap, snap, sb2=sb2)
    if extra1: open(os.path.join(T, 'review', 'verify-bS.1.jsonl'), 'a').write(''.join(json.dumps({**x, 'snapshot': snap}) + '\n' for x in extra1))
    r = batch(T, 'vmerge', 'bS'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bS: merged verdicts')
    open(os.path.join(T, 'concepts', 'a.md'), 'w').write('a repaired\n')
    open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'refine', 'concept': 'a', 'why': 'verifier bS (log 2): fixed'}) + '\n')
    fx = batch(T, 'fix', 'bS', 'fixed line 2'); out = last_json(fx)
    return T, snap, out
def final_rows(T, rows): open(os.path.join(T, 'review', 'verify-bS.final.jsonl'), 'w').write(''.join(json.dumps(v) + '\n' for v in rows))
def completion(T):
    r = batch(T, 'audit', 'bS'); out = json.loads(r.stdout) if r.stdout.strip() else {}
    return r, out, out.get('checks', {}).get('completion', {})
def resolved(F, ids, **kw): return [{'obligation': i, 'verdict': 'resolved', 'snapshot': F, **({'suggestions': kw['sugg']} if kw.get('sugg') and i.startswith('line-') else {})} for i in ids]
def final_target(T):
    f = os.path.join(T, 'review', 'targets', 'bS.final.json'); return json.load(open(f)) if os.path.exists(f) else {}
T, snap, fx = fixed_bound()
ft = final_target(T); tg = json.load(open(os.path.join(T, 'review', 'targets', 'bS.json')))
IDS = ['change:concepts/a.md', 'line-2']
check('final: batch fix pins a separate final target whose obligations are the wrong finding plus the repaired file, and leaves the ingest review target as it was',
      fx.get('final_snapshot') and ft.get('snapshot') == fx['final_snapshot'] and sorted(o['id'] for o in ft.get('obligations', [])) == IDS and tg['version'] == 1 and tg['snapshot'] == snap)
F = fx.get('final_snapshot', '')
r, out, c = completion(T)
check('final: with no final verification the audit fails and says repairs are recorded but not verified', r.returncode != 0 and c.get('confirmed') is False and 'not verified' in c.get('status', ''), r)
final_rows(T, resolved(F, IDS)); r, out, c = completion(T)
check('final: every obligation judged resolved at the final target confirms completion and the audit passes', r.returncode == 0 and out.get('ok') is True and c.get('confirmed') is True, r)
final_rows(T, resolved(F, IDS[:1]) + [{'obligation': 'line-2', 'verdict': 'not_resolved', 'snapshot': F}]); r, out, c = completion(T)
check('final: a repair judged not resolved fails completion', r.returncode != 0 and 'failed' in c.get('status', '') and c.get('not_resolved') == ['line-2'], r)
final_rows(T, resolved(F, IDS[:1]) + [{'obligation': 'line-2', 'verdict': 'unclear', 'snapshot': F}]); r, out, c = completion(T)
check('final: an unclear final verdict is not confirmed and is reported for a person', r.returncode != 0 and c.get('unclear') == ['line-2'] and 'person' in c.get('status', ''), r)
final_rows(T, resolved(snap, IDS)); r, out, c = completion(T)
check('final: final verdicts bound to the ingest target instead of the final target are not accepted', r.returncode != 0 and 'not bound' in c.get('status', ''), r)
final_rows(T, resolved(F, IDS[1:])); r, out, c = completion(T)
check('final: a final file missing an obligation (the repaired file) is not accepted', r.returncode != 0 and any('change:concepts/a.md: not judged' in p for p in c.get('problems', [])), r)
# r16 #1: the recorded obligation list must equal the recomputed one; missing or malformed fails closed
final_rows(T, resolved(F, IDS)); ftf = os.path.join(T, 'review', 'targets', 'bS.final.json'); good_ft = open(ftf).read()
t0 = json.loads(good_ft); t0['obligations'] = []; open(ftf, 'w').write(json.dumps(t0)); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'empty the list'); r, out, c = completion(T)
check('r16 #1: a final target whose obligation list was emptied fails (recomputed from the verdicts and the delta)', r.returncode != 0 and 'do not match' in c.get('status', '') and c.get('expected') == IDS, r)
t0.pop('obligations'); open(ftf, 'w').write(json.dumps(t0)); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'drop the list'); r, out, c = completion(T)
check('r16 #1: a final target with no obligations list fails closed', r.returncode != 0 and 'malformed' in c.get('status', ''), r)
open(ftf, 'w').write(good_ft); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'restore'); r, out, c = completion(T)
check('r16 #1 control: the restored final target confirms again', r.returncode == 0 and c.get('confirmed') is True, r)
os.remove(os.path.join(T, 'review', 'verify-bS.jsonl')); r, out, c = completion(T)
check('r16 #1: an unreadable merged verdict file fails closed (not read as "no work")', r.returncode != 0 and c.get('confirmed') is False, r)
git(T, 'checkout', '-q', '--', 'review/verify-bS.jsonl')
# r16 #2: changes to repaired content after the final verification, committed or not, make completion stale
open(os.path.join(T, 'concepts', 'a.md'), 'w').write('a changed, not committed\n'); r, out, c = completion(T)
check('r16 #2: an uncommitted change to a repaired file makes completion stale', r.returncode != 0 and c.get('stale_files') == ['concepts/a.md'], r)
git(T, 'checkout', '-q', '--', 'concepts/a.md')
open(os.path.join(T, 'concepts', 'a.md'), 'w').write('a changed again\n'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'later edit'); r, out, c = completion(T)
check('final: a committed change to a repaired file makes completion stale', r.returncode != 0 and c.get('stale_files') == ['concepts/a.md'], r)
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'refine', 'concept': 'a', 'why': 'verifier bS (log 2): fixed again'}) + '\n')
batch(T, 'fix', 'bS', 'second fix'); ft2 = final_target(T); r, out, c = completion(T)
check('final: a second fix pins final target v2 (history kept); verdicts on v1 no longer count', ft2.get('version') == 2 and len(ft2.get('history', [])) == 2 and r.returncode != 0 and c.get('confirmed') is False, r)
shutil.rmtree(T, ignore_errors=True)
T, snap, fx = fixed_bound(sb2='fix B'); F = fx.get('final_snapshot', '')
final_rows(T, resolved(F, IDS)); r, out, c = completion(T)
check("final: where the runs suggested different repairs, a final verdict that does not account for them is not accepted", r.returncode != 0 and any('suggested different repairs' in p for p in c.get('problems', [])), r)
final_rows(T, resolved(F, IDS, sugg="run 1's applied; run 2's contradicted by the source")); r, out, c = completion(T)
check('final: accounting for both suggestions confirms', r.returncode == 0 and c.get('confirmed') is True, r)
shutil.rmtree(T, ignore_errors=True)
# r16 #2: a missed item's created output is bound as a change; editing it after verification is caught
T, snap, fx = fixed_bound(extra1=[{'action': 'missed', 'concept': None, 'verdict': 'wrong', 'should_be': 'add repair-output'}])
open(os.path.join(T, 'concepts', 'repair-output.md'), 'w').write('new idea\n')
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'new', 'concept': 'repair-output', 'why': 'verifier bS (missed): added'}) + '\n')
fx2 = last_json(batch(T, 'fix', 'bS', 'missed item added')); F2 = fx2.get('final_snapshot', ''); ft = final_target(T)
ids2 = sorted(o['id'] for o in ft.get('obligations', []))
check('r16 #2: a missed item and the file created for it are both obligations', ids2 == ['change:concepts/a.md', 'change:concepts/repair-output.md', 'line-2', 'missed-1'], None)
final_rows(T, resolved(F2, ids2)); r, out, c = completion(T)
check('r16 #2 control: all four resolved at F2 confirms', r.returncode == 0 and c.get('confirmed') is True, r)
open(os.path.join(T, 'concepts', 'repair-output.md'), 'w').write('overwritten\n'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'overwrite'); r, out, c = completion(T)
check('r16 #2: overwriting the created output after verification makes completion stale', r.returncode != 0 and 'concepts/repair-output.md' in c.get('stale_files', []), r)
shutil.rmtree(T, ignore_errors=True)
# r16 #3: no wrong findings is not the same as no content change
T, pre, snap = bound_repo()
ok2 = [{'log_line': 2, 'verdict': 'correct', 'snapshot': snap}, {'log_line': 3, 'verdict': 'correct', 'snapshot': snap}]
runfile(T, 'bS', 1, ok2); runfile(T, 'bS', 2, ok2); batch(T, 'vmerge', 'bS'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'merged')
open(os.path.join(T, 'concepts', 'a.md'), 'w').write('substantive change\n')
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'refine', 'concept': 'a', 'why': 'verifier bS: settled an unclear'}) + '\n')
fx = last_json(batch(T, 'fix', 'bS', 'changed a')); r, out, c = completion(T)
check('r16 #3: with no wrong findings but a content change, the change is an obligation and completion is not confirmed without a final check',
      fx.get('obligations') == 1 and r.returncode != 0 and c.get('confirmed') is False and 'not verified' in c.get('status', ''), r)
shutil.rmtree(T, ignore_errors=True)
T, pre, snap = bound_repo()
ok2 = [{'log_line': 2, 'verdict': 'correct', 'snapshot': snap}, {'log_line': 3, 'verdict': 'correct', 'snapshot': snap}]
runfile(T, 'bS', 1, ok2); runfile(T, 'bS', 2, ok2); batch(T, 'vmerge', 'bS'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'merged')
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'none', 'why': 'verifier bS: nothing to fix'}) + '\n')
batch(T, 'fix', 'bS', 'nothing to fix'); r, out, c = completion(T)
check('final: a batch with no wrong findings and no content change is confirmed without a final verifier', r.returncode == 0 and c.get('confirmed') is True and c.get('obligations') == 0, r)
shutil.rmtree(T, ignore_errors=True)
# r17: originally judged files that needed no repair are in the freshness footprint too, checked before the no-op success
T, pre, snap = bound_repo()
ok2 = [{'log_line': 2, 'verdict': 'correct', 'snapshot': snap}, {'log_line': 3, 'verdict': 'correct', 'snapshot': snap}]
runfile(T, 'bS', 1, ok2); runfile(T, 'bS', 2, ok2); batch(T, 'vmerge', 'bS'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'merged')
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'none', 'why': 'verifier bS: nothing to fix'}) + '\n')
batch(T, 'fix', 'bS', 'nothing to fix'); r, out, c = completion(T)
check('r17 control: no findings and no delta confirms', r.returncode == 0 and c.get('confirmed') is True, r)
open(os.path.join(T, 'concepts', 'a.md'), 'w').write('unreviewed edit\n'); r, out, c = completion(T)
check('r17: an uncommitted edit to an originally judged-correct file makes a no-op batch stale', r.returncode != 0 and c.get('stale_files') == ['concepts/a.md'], r)
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'unreviewed commit'); r, out, c = completion(T)
check('r17: the same edit committed is stale too', r.returncode != 0 and c.get('stale_files') == ['concepts/a.md'], r)
shutil.rmtree(T, ignore_errors=True)
# an originally correct file beside a repaired one: editing the correct file after the final check is stale
T, pre, snap = bound_repo()
open(os.path.join(T, 'concepts', 'b.md'), 'w').write('b v1\n')
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bS', 'action': 'new', 'concept': 'b'}) + '\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'b'); batch(T, 'retarget', 'bS', head(T), 'added b'); s2 = head(T, 'HEAD~1')
rows = lambda s: [{'log_line': 2, 'verdict': 'wrong', 'failure': 'use', 'should_be': 'fix a', 'snapshot': s}, {'log_line': 3, 'verdict': 'correct', 'snapshot': s}, {'log_line': 4, 'verdict': 'correct', 'snapshot': s}]
runfile(T, 'bS', 1, rows(s2)); runfile(T, 'bS', 2, rows(s2)); batch(T, 'vmerge', 'bS'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'merged')
open(os.path.join(T, 'concepts', 'a.md'), 'w').write('a repaired\n')
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'refine', 'concept': 'a', 'why': 'verifier bS (log 2): fixed'}) + '\n')
F = last_json(batch(T, 'fix', 'bS', 'fixed a')).get('final_snapshot', '')
final_rows(T, resolved(F, ['change:concepts/a.md', 'line-2'])); r, out, c = completion(T)
check('r17 control: repaired a with b judged correct confirms', r.returncode == 0 and c.get('confirmed') is True, r)
open(os.path.join(T, 'concepts', 'b.md'), 'w').write('b edited later\n'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'edit b'); r, out, c = completion(T)
check('r17: editing the originally correct file beside a repair makes completion stale', r.returncode != 0 and c.get('stale_files') == ['concepts/b.md'], r)
shutil.rmtree(T, ignore_errors=True)
# completion.py used directly (the Atlas): batch_status runs the prerequisite checks too, and git failures fail closed
def status(T):
    r = subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', '-c',
                        "import sys, json; sys.path.insert(0, 'scripts'); import completion; print(json.dumps(completion.batch_status('bS')))"],
                       cwd=T, capture_output=True, text=True, env={**ENV, 'SB_ROOT': T})
    try: return json.loads(r.stdout.strip().split('\n')[-1])
    except (ValueError, IndexError): return {'_err': r.stderr[-300:]}
T, snap, fx = fixed_bound(); F = fx.get('final_snapshot', ''); final_rows(T, resolved(F, IDS))
st = status(T)
check('batch_status: a valid repaired batch is confirmed, with its scope stated', st.get('confirmed') is True and 'lint, fixgap and retrieval packets: run only by ./sb batch audit, not at build' in st.get('scope', ''), None)
vf = os.path.join(T, 'review', 'verify-bS.jsonl'); good = open(vf).read()
open(vf, 'w').write(good.replace('"wrong"', '"correct"', 1)); st = status(T)
check('batch_status: a merged file that disagrees with the runs is not confirmed, even though final_check alone reads it', st.get('confirmed') is False and 'do not pass' in st.get('status', ''), None)
open(vf, 'w').write(good)
ftf = os.path.join(T, 'review', 'targets', 'bS.final.json'); t0 = json.load(open(ftf)); t0['snapshot'] = 'f' * 40; open(ftf, 'w').write(json.dumps(t0)); st = status(T)
check('batch_status: a final target naming a commit git cannot read is not confirmed (git failure is not "no change")', st.get('confirmed') is False, None)
shutil.rmtree(T, ignore_errors=True)
# an original unclear judgment stays unresolved: a no-op repair confirms the repairs only, and says so
T, pre, snap = bound_repo()
uc = [{'log_line': 2, 'verdict': 'unclear', 'snapshot': snap}, {'log_line': 3, 'verdict': 'correct', 'snapshot': snap}]
runfile(T, 'bS', 1, uc); runfile(T, 'bS', 2, uc); batch(T, 'vmerge', 'bS'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'merged')
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'none', 'why': 'verifier bS: unclear left for a person'}) + '\n')
batch(T, 'fix', 'bS', 'nothing to fix'); r, out, c = completion(T)
check('unclear original: a no-op repair reports the original judgment as still unclear, never as confirmed correct',
      c.get('unresolved_original') == ['line-2'] and 'still unclear (not confirmed correct)' in c.get('status', '') and 'none were needed' in c.get('status', ''), r)
shutil.rmtree(T, ignore_errors=True)
# owner answers to question cards: append-only ledger plus flat owner sources; replay-idempotent; honest changes and withdrawals
def answers_repo():
    T = repo([{'batch': 'b0', 'action': 'none'}]); os.makedirs(os.path.join(T, 'consumption'))
    json.dump({'questions': [{'id': 'scope-of-decision-signoff', 'question': 'Q?', 'options': [{'key': 'a', 'label': 'Keep'}, {'key': 'b', 'label': 'Bind it'}]}]},
              open(os.path.join(T, 'review', 'owner-questions.json'), 'w'))
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'questions')
    X = os.path.join(T, 'export'); os.makedirs(os.path.join(X, 'state')); os.makedirs(os.path.join(X, 'proposals'))
    json.dump({'state': 'agreed', 'statement': 'an idea', 'at': '2026-11-20T00:00:00Z'}, open(os.path.join(X, 'state', 'some-idea.json'), 'w'))
    return T, X
def manifest(X, complete=True):
    n = len(glob.glob(os.path.join(X, 'state', '*.json')))
    json.dump({'complete': complete, 'state_documents': n, 'proposals_documents': len(glob.glob(os.path.join(X, 'proposals', '*.json'))), 'source': 'fixture'}, open(os.path.join(X, 'export.json'), 'w'))
def answer(X, key, note='', at='2026-11-25T10:00:00Z', card=None):
    f = os.path.join(X, 'state', 'q:scope-of-decision-signoff.json')
    if key is None: os.path.exists(f) and os.remove(f)
    else: json.dump({'answer': key, 'note': note, 'at': at, 'by': 'u_fixture', **({'card': card} if card else {})}, open(f, 'w'))
def ledger(T):
    f = os.path.join(T, 'review', 'owner-answers.jsonl'); return [json.loads(l) for l in open(f)] if os.path.exists(f) else []
import glob, re as _re
OWNER_SRC = _re.compile(r'sources/owner/[\w.-]+\.md$')  # the flat pattern store.Doc.sources and showcase.py recognize
T, X = answers_repo(); answer(X, 'b', 'my note'); manifest(X)
r = batch(T, 'pull', X); L = ledger(T); src = L[0].get('source', '') if L else ''
check('answers: a pulled answer is recorded with option, note, time, attribution and a flat owner source',
      r.returncode == 0 and len(L) == 1 and L[0]['event'] == 'answered' and L[0]['note'] == 'my note' and L[0]['by'] == 'u_fixture'
      and OWNER_SRC.match(src) and git(T, 'cat-file', '-e', f'HEAD:{src}').returncode == 0, r)
check('answers: without a card snapshot, the option wording is labelled as the current card, not the owner\'s wording at answer time',
      L and L[0]['option'] == 'Bind it' and 'wording at answer time unavailable' in L[0]['option_meaning_from'] and 'wording at answer time unavailable' in open(os.path.join(T, src)).read())
check('answers: the ordinary sign-off is still cached', json.load(open(os.path.join(T, 'consumption', 'agreed.json'))).get('some-idea', {}).get('state') == 'agreed')
r = batch(T, 'pull', X)
check('answers: replaying the same export appends nothing', r.returncode == 0 and len(ledger(T)) == 1, r)
answer(X, 'b', 'note two', at='2026-11-25T10:00:05Z'); batch(T, 'pull', X); answer(X, 'b', 'note three', at='2026-11-25T10:00:05Z'); r = batch(T, 'pull', X); L = ledger(T)
check('answers (r19 #1): two note changes in the same second get distinct sources, each holding its own note',
      len(L) == 3 and L[1]['source'] != L[2]['source'] and 'note two' in open(os.path.join(T, L[1]['source'])).read() and 'note three' in open(os.path.join(T, L[2]['source'])).read(), r)
answer(X, None); manifest(X); r = batch(T, 'pull', X); L = ledger(T)
check('answers: absence from a complete export is a withdrawal; replaying it appends nothing', L[-1]['event'] == 'withdrawn' and len(L) == 4 and (batch(T, 'pull', X), len(ledger(T)))[1] == 4, r)
answer(X, 'a', at='2026-11-25T11:00:00Z'); manifest(X); batch(T, 'pull', X); answer(X, None); manifest(X); r = batch(T, 'pull', X); L = ledger(T)
check('answers (r19 #1): withdraw, re-answer, withdraw again on one day: every event has its own source', len({e['source'] for e in L}) == len(L) == 6, r)
shutil.rmtree(T, ignore_errors=True)
T, X = answers_repo(); answer(X, 'b'); manifest(X); batch(T, 'pull', X)
agreed0 = open(os.path.join(T, 'consumption', 'agreed.json')).read()
answer(X, None); os.remove(os.path.join(X, 'state', 'some-idea.json')); r = batch(T, 'pull', X); out = last_json(r)
check('pull: without a manifest for the new export it refuses and changes nothing (no cache, ledger or source change)',
      r.returncode != 0 and out.get('changed') == 'nothing' and len(ledger(T)) == 1 and open(os.path.join(T, 'consumption', 'agreed.json')).read() == agreed0, r)
os.remove(os.path.join(X, 'export.json')); r = batch(T, 'pull', X)
check('pull: an export with no manifest at all is refused', r.returncode != 0, r)
manifest(X, complete=False); r = batch(T, 'pull', X)
check('pull: a manifest that says incomplete is refused; the direct sign-off and the answer stand',
      r.returncode != 0 and 'some-idea' in json.load(open(os.path.join(T, 'consumption', 'agreed.json'))) and len(ledger(T)) == 1, r)
manifest(X); json.dump({'state': 'agreed', 'statement': 'extra'}, open(os.path.join(X, 'state', 'late.json'), 'w')); r = batch(T, 'pull', X)
check('pull: a state count that does not match the manifest is refused', r.returncode != 0 and 'does not match' in r.stdout, r)
shutil.rmtree(T, ignore_errors=True)
T, X = answers_repo()
answer(X, 'b', card={'question': 'Q as shown then', 'option': 'Bind it (wording then)', 'options': [{'key': 'b', 'label': 'Bind it (wording then)'}]}); manifest(X)
r = batch(T, 'pull', X); L = ledger(T)
check('answers (r19 #4): a card snapshot in the answer record is the option meaning, and it says so',
      L and L[0]['option'] == 'Bind it (wording then)' and L[0]['question'] == 'Q as shown then' and L[0]['option_meaning_from'].startswith('answer record'), r)
answer(X, 'z', at='2026-11-26T00:00:00Z'); manifest(X); r = batch(T, 'pull', X); L = ledger(T)
check('answers: an answer key that is not a card option is recorded and flagged, not dropped', L[-1]['event'] == 'changed' and L[-1]['known_option'] is False, r)
check('answers: no concept or signed statement file was edited by answers', git(T, 'log', '--format=%s', '--', 'concepts').stdout.strip() == '')
shutil.rmtree(T, ignore_errors=True)
# decision sign-offs: the db id encodes '/' as '~'; pull restores the canonical decision:<theme>/<n> key and counts it
T, X = answers_repo()
json.dump({'state': 'agreed', 'statement': 'Decision text as signed', 'at': '2026-11-25T12:00:00Z'}, open(os.path.join(X, 'state', 'decision:agent-memory~2.json'), 'w'))
manifest(X); r = batch(T, 'pull', X); ag = json.load(open(os.path.join(T, 'consumption', 'agreed.json')))
check("pull: a decision sign-off exported as decision:agent-memory~2 is cached under its canonical key decision:agent-memory/2, with its signed text",
      r.returncode == 0 and ag.get('decision:agent-memory/2', {}).get('statement') == 'Decision text as signed' and 'decision:agent-memory~2' not in ag and len(ag) == 2, r)
BUN = {'v': 1, 'build': 'f' * 40, 'built': '2026-12-01', 'decision_rev': '0' * 16, 'items': [{'id': 'x', 'kind': 'idea', 'rev': '1' * 16, 'via': 'idea'}], 'fp': '2' * 16}
json.dump({'state': 'agreed', 'statement': 'Decision text as signed', 'at': '2026-12-01T00:00:00Z', 'bundle': BUN}, open(os.path.join(X, 'state', 'decision:agent-memory~3.json'), 'w'))
manifest(X); r = batch(T, 'pull', X); ag = json.load(open(os.path.join(T, 'consumption', 'agreed.json')))
check('pull: a decision agreement keeps its bundle exactly as exported; records without one get no bundle key',
      r.returncode == 0 and ag.get('decision:agent-memory/3', {}).get('bundle') == BUN and 'bundle' not in ag.get('decision:agent-memory/2', {}), r)
shutil.rmtree(T, ignore_errors=True)
# pull stages only what it wrote: unrelated store drafts are neither committed nor lost; dirty owned files refuse first
T, X = answers_repo()
os.makedirs(os.path.join(T, 'concepts')); open(os.path.join(T, 'concepts', 'tracked.md'), 'w').write('v1\n'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'tracked')
open(os.path.join(T, 'concepts', 'tracked.md'), 'w').write('local edit\n')
os.makedirs(os.path.join(T, 'evidence')); open(os.path.join(T, 'evidence', 'draft.md'), 'w').write('untracked draft\n')
answer(X, 'b'); manifest(X); r = batch(T, 'pull', X); out = last_json(r)
committed = git(T, 'show', '--name-only', '--format=', 'HEAD').stdout.split()
check('pull: an unrelated modified file and an untracked draft are neither committed nor lost',
      r.returncode == 0 and 'concepts/tracked.md' not in committed and 'evidence/draft.md' not in committed and 'consumption/agreed.json' in committed
      and open(os.path.join(T, 'concepts', 'tracked.md')).read() == 'local edit\n' and open(os.path.join(T, 'evidence', 'draft.md')).read() == 'untracked draft\n', r)
before = git(T, 'rev-parse', 'HEAD').stdout
open(os.path.join(T, 'consumption', 'agreed.json'), 'a').write(' ')
answer(X, 'a', at='2026-11-27T00:00:00Z'); manifest(X); r = batch(T, 'pull', X)
check('pull: an uncommitted change to a file pull writes refuses before any write (no commit, no ledger event)',
      r.returncode != 0 and 'uncommitted changes' in r.stdout and git(T, 'rev-parse', 'HEAD').stdout == before and len(ledger(T)) == 1, r)
shutil.rmtree(T, ignore_errors=True)
# pull refuses when anything is already staged (a commit would carry it), including a staged deletion of an owned file
T, X = answers_repo(); answer(X, 'b'); manifest(X)
open(os.path.join(T, 'unrelated.txt'), 'w').write('staged\n'); git(T, 'add', 'unrelated.txt'); before = git(T, 'rev-parse', 'HEAD').stdout
r = batch(T, 'pull', X)
check('pull: an unrelated staged file refuses the pull before any write; nothing is committed and the file stays staged',
      r.returncode != 0 and 'already staged' in r.stdout and git(T, 'rev-parse', 'HEAD').stdout == before and 'unrelated.txt' in git(T, 'diff', '--cached', '--name-only').stdout and not ledger(T), r)
git(T, 'reset', '-q', 'unrelated.txt'); r = batch(T, 'pull', X)
check('pull: once unstaged, the pull runs and leaves the untracked file out of its commit', r.returncode == 0 and 'unrelated.txt' not in git(T, 'show', '--name-only', '--format=', 'HEAD').stdout and os.path.exists(os.path.join(T, 'unrelated.txt')), r)
git(T, 'rm', '-q', 'consumption/agreed.json'); answer(X, 'a', at='2026-11-28T00:00:00Z'); manifest(X); r = batch(T, 'pull', X)
check('pull: a staged deletion of an owned file refuses too', r.returncode != 0 and 'already staged' in r.stdout, r)
shutil.rmtree(T, ignore_errors=True)
# retrieval packets (A5): real find.py at the pinned target; the audit recomputes them; an edited, missing or stale packet fails
def ret_repo():
    T = repo([{'batch': 'b0', 'action': 'none'}]); shutil.copy(os.path.join(SCRIPTS, 'find.py'), os.path.join(T, 'scripts', 'find.py'))
    os.makedirs(os.path.join(T, 'concepts')); os.makedirs(os.path.join(T, 'evidence'))
    idea = lambda s, st: open(os.path.join(T, 'concepts', s + '.md'), 'w').write(f'---\nname: {s}\n---\n{st}\n\n## History\n- 2026-11-01 b0: created\n')
    idea('cache-the-plan', 'Cache the agent plan between runs so it is not rebuilt.'); idea('verify-before-merge', 'Verify every change before it merges into main.')
    json.dump({'batch': 'bR', 'binding': 'snapshot-v1', 'retrieval': 'packets-v1', 'sources': [], 'start_commit': head(T)}, open(os.path.join(T, 'runs', 'bR.json'), 'w'))
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bR: preregister')
    idea('plan-reuse-saves-tokens', 'Reusing a cached plan saves tokens across agent runs.')
    open(os.path.join(T, 'evidence', 'cached-plan-cut-cost.md'), 'w').write('---\nname: cached plan cut cost\nkind: finding\nattached_to:\n  - {to: cache-the-plan, as: evidence+}\n---\nIn one run, a cached plan cut cost by a third.\n\n## Sources\n- sources/web/x.md: one run\n\n## History\n- 2026-11-25 bR: created from x\n')
    open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bR', 'source': 'sources/web/x.md', 'action': 'new', 'concept': 'plan-reuse-saves-tokens'}) + '\n'
        + json.dumps({'batch': 'bR', 'source': 'sources/web/x.md', 'action': 'attach', 'concept': 'cache-the-plan'}) + '\n' + json.dumps({'batch': 'bR', 'source': 'sources/web/x.md', 'action': 'none', 'concept': None}) + '\n')
    r = batch(T, 'close', 'bR', 'report')
    return T, r
T, rc = ret_repo(); r = batch(T, 'retrieval', 'bR'); out = last_json(r); d = os.path.join(T, 'review', 'retrieval', 'bR')
pk = sorted(os.listdir(d)) if os.path.isdir(d) else []
txt = open(os.path.join(d, pk[0])).read() if pk else ''
check('retrieval: one packet per new/attach item (the new idea; the evidence the attach line created), none for a none line',
      r.returncode == 0 and pk == ['L2-plan-reuse-saves-tokens.txt', 'L3-cached-plan-cut-cost.txt'], r)
check('retrieval: a packet holds the snapshot, the query, real find output and the full candidate text at the snapshot',
      out.get('snapshot', 'x') in txt and '## find output' in txt and 'cache-the-plan' in txt and '### concepts/cache-the-plan.md' in txt and 'Cache the agent plan between runs' in txt)
a = batch(T, 'audit', 'bR'); ret = (json.loads(a.stdout) if a.stdout.strip() else {}).get('checks', {}).get('retrieval', {})
check('retrieval: the audit recomputes the packets at the pinned target and accepts matching ones', ret.get('ok') is True, a)
open(os.path.join(d, pk[0]), 'a').write('\nI read this.\n')
a = batch(T, 'audit', 'bR'); ret = (json.loads(a.stdout) if a.stdout.strip() else {}).get('checks', {}).get('retrieval', {})
check('retrieval: an edited packet fails the audit', ret.get('ok') is False and any('differs' in p for p in ret.get('problems', [])), a)
os.remove(os.path.join(d, pk[0])); os.remove(os.path.join(d, pk[1]))
a = batch(T, 'audit', 'bR'); ret = (json.loads(a.stdout) if a.stdout.strip() else {}).get('checks', {}).get('retrieval', {})
check('retrieval: missing packets fail the audit (a batch opened with retrieval packets-v1 must supply them)', ret.get('ok') is False and sum('missing packet' in p for p in ret.get('problems', [])) == 2 and a.returncode != 0, a)
shutil.rmtree(T, ignore_errors=True)
def ret_mode(field):
    T, _ = ret_repo() if field == 'packets-v1' else (None, None)
    if T: return T
    T = repo([{'batch': 'b0', 'action': 'none'}]); m = {'batch': 'bQ', 'binding': 'snapshot-v1', 'sources': [], 'start_commit': head(T)}
    if field is not None: m['retrieval'] = field
    json.dump(m, open(os.path.join(T, 'runs', 'bQ.json'), 'w')); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bQ: preregister')
    open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bQ', 'action': 'none', 'concept': None}) + '\n'); batch(T, 'close', 'bQ', 'report')
    return T
for field, name in ((None, 'missing'), ('packets-v2', 'unknown version'), ('packet-v1', 'misspelt')):
    T = ret_mode(field); a = batch(T, 'audit', 'bQ'); ret = (json.loads(a.stdout) if a.stdout.strip() else {}).get('checks', {}).get('retrieval', {})
    check(f'retrieval: a snapshot-v1 batch whose pinned manifest has a {name} retrieval field fails closed', ret.get('ok') is False and a.returncode != 0, a)
    shutil.rmtree(T, ignore_errors=True)
T = ret_mode(None)
json.dump({'batch': 'bQ', 'binding': 'snapshot-v1', 'retrieval': 'packets-v1', 'sources': [], 'start_commit': head(T)}, open(os.path.join(T, 'runs', 'bQ.json'), 'w'))
a = batch(T, 'audit', 'bQ'); ret = (json.loads(a.stdout) if a.stdout.strip() else {}).get('checks', {}).get('retrieval', {})
check('retrieval: editing the working-tree manifest after the pin does not change the requirement (the pinned manifest decides)', ret.get('ok') is False, a)
shutil.rmtree(T, ignore_errors=True)
T, _ = ret_repo()
open(os.path.join(T, 'log.jsonl'), 'a').write('{"batch":"bR","source":"sources/web/x.md","action":"attach","concept":"cached-plan-cut-cost"}\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'compact line'); rt = batch(T, 'retarget', 'bR', head(T), 'a compact attach line added after close')
check('retrieval: retarget to the commit with the compact line succeeds', rt.returncode == 0, rt)
r = batch(T, 'retrieval', 'bR'); pk = sorted(os.listdir(os.path.join(T, 'review', 'retrieval', 'bR')))
check('retrieval: compact JSON rows count, and an attach line naming the evidence slug gets its packet', r.returncode == 0 and 'L5-cached-plan-cut-cost.txt' in pk, r)
shutil.rmtree(T, ignore_errors=True)
# open: the preregistered manifest records today, the active single-batch path, its file hashes and snapshot-v1 + packets-v1
T = repo([{'batch': 'b0', 'action': 'none'}]); os.makedirs(os.path.join(T, 'sources', 'runs')); open(os.path.join(T, 'sources', 'runs', 'x.md'), 'w').write('---\ntype: run\n---\nbody\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'src'); r = batch(T, 'open', 'bO', 'sources/runs/x.md', SB_NO_SANDBOX='1')
m = json.load(open(os.path.join(T, 'runs', 'bO.json'))) if os.path.exists(os.path.join(T, 'runs', 'bO.json')) else {}
import datetime as _dt
check('open: manifest has today, the single-batch mode, completion.py among its hashes, snapshot-v1 and packets-v1, and says the sources were named',
      r.returncode == 0 and m.get('created') == _dt.date.today().isoformat() and m['harness']['mode'].startswith('single') and 'scripts/completion.py' in m['harness']['sha256']
      and m.get('binding') == 'snapshot-v1' and m.get('retrieval') == 'packets-v1' and m.get('selection') == 'named on the command line', r)
shutil.rmtree(T, ignore_errors=True)
# C1 through the real ./sb batch audit: a decision agreed with a bundle, then a batch attaching new evidence under it.
# A failing audit records no receipt; a passing one records exactly one, bound to the agreement; agreed.json untouched.
def assessed_repo(attach_to='ev-new'):
    T = repo([{'batch': 'b0', 'action': 'none'}])
    w = lambda p, x: (os.makedirs(os.path.dirname(os.path.join(T, p)), exist_ok=True), open(os.path.join(T, p), 'w').write(x))
    ev = lambda slug, b: f'---\nname: {slug}\nkind: finding\nattached_to:\n  - {{to: idea-a, as: evidence+}}\n---\nA finding {slug}.\n\n## Sources\n- sources/web/x.md: one run\n\n## History\n- 2026-12-01 {b}: created\n'
    w('concepts/idea-a.md', '---\nname: idea a\nkind: principle\nhubs:\n  - {hub: h, role: primary}\n---\nIdea A says.\n\n## History\n- 2026-11-01 b0: created\n')
    w('evidence/ev-old.md', ev('ev-old', 'b0'))
    w('decisions/t/01-q.md', '---\nid: t/1\ntheme: t\nquestion: Q?\nprinciple: Do A.\nstatus: proposed\nideas: [idea-a]\nloose: []\n---\n**Default:** Do A.\n')
    json.dump(['bS', 'b191', 'bA'], open(os.path.join(T, 'runs', 'retrieval-exempt.json'), 'w'))  # this fixture tests receipts, not packets
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'base')
    r = subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', '-c', "import sys, json; sys.path.insert(0, 'scripts'); import coverage as c; cv = c.Coverage(ag={}); "
                        "print(json.dumps({'decision:t/1': {'state': 'agreed', 'statement': cv.decisions['t/1']['statement'], 'at': '2026-12-01T00:00:00Z', 'bundle': c.make_bundle(cv, 't/1', '" + 'f' * 40 + "', '2026-12-01')}}))"],
                       cwd=T, capture_output=True, text=True, env={**ENV, 'SB_ROOT': T})
    os.makedirs(os.path.join(T, 'consumption'), exist_ok=True); open(os.path.join(T, 'consumption', 'agreed.json'), 'w').write(r.stdout.strip().split('\n')[-1])
    json.dump({'batch': 'bA', 'binding': 'snapshot-v1', 'retrieval': 'packets-v1', 'sources': [], 'start_commit': head(T)}, open(os.path.join(T, 'runs', 'bA.json'), 'w'))
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bA: preregister')
    w('evidence/ev-new.md', ev('ev-new', 'bA'))
    open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bA', 'source': 'sources/web/x.md', 'action': 'attach', 'concept': attach_to}) + '\n')
    snap = last_json(batch(T, 'close', 'bA', 'report')).get('snapshot')
    row = lambda: {'log_line': 2, 'verdict': 'correct', 'snapshot': snap, 'concept': attach_to, 'action': 'attach', 'fit': {'decision': 't/1', 'item': 'ev-new', 'verdict': 'fits', 'scope_unchanged': True}}
    runfile(T, 'bA', 1, [row()]); runfile(T, 'bA', 2, [row()])
    batch(T, 'vmerge', 'bA'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bA: merged verdicts')
    batch(T, 'fix', 'bA', 'nothing to repair')  # pins the final target (no obligations) and commits f-bA
    return T
T = assessed_repo(); ag0 = open(os.path.join(T, 'consumption', 'agreed.json')).read(); rf = os.path.join(T, 'review', 'assessed-additions.jsonl')
a = batch(T, 'audit', 'bA', STUB_UNANSWERED='1'); out = last_json(a)
check('C1 audit: an audit that fails a check records no assessed addition', a.returncode != 0 and not os.path.exists(rf) and 'assessed_additions' not in out.get('checks', {}), a)
a = batch(T, 'audit', 'bA'); out = last_json(a); rows = [json.loads(l) for l in open(rf)] if os.path.exists(rf) else []
check('C1 audit: a passing audit of a batch that added an item under an agreed bundle records one receipt bound to that agreement',
      a.returncode == 0 and len(rows) == 1 and rows[0]['item'] == 'ev-new' and rows[0]['decision'] == 't/1' and rows[0]['bundle_at'] == '2026-12-01T00:00:00Z'
      and out['checks'].get('assessed_additions', {}).get('recorded') == [['t/1', 'ev-new', 'ingest']], a)
check('C1 audit: agreed.json is untouched', open(os.path.join(T, 'consumption', 'agreed.json')).read() == ag0)
shutil.rmtree(T, ignore_errors=True)
# freshness covers the material items themselves: an attach line naming the parent idea is judged at the parent, but the
# evidence it created is in the footprint, so later edits to it, uncommitted or committed, make the completion stale
T = assessed_repo('idea-a'); evp = os.path.join(T, 'evidence', 'ev-new.md')
a = batch(T, 'audit', 'bA'); fc = last_json(a).get('checks', {}).get('completion', {})
check('freshness: an attach judged at its parent idea passes, with the created evidence in the footprint', a.returncode == 0 and fc.get('ok') is True and fc.get('footprint', 0) >= 2, a)
open(evp, 'a').write('\nunreviewed text\n')
a = batch(T, 'audit', 'bA'); fc = last_json(a).get('checks', {}).get('completion', {})
check('freshness: an uncommitted edit to that evidence makes the completion stale', a.returncode != 0 and 'evidence/ev-new.md' in (fc.get('stale_files') or []), a)
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'unreviewed edit')
a = batch(T, 'audit', 'bA'); fc = last_json(a).get('checks', {}).get('completion', {})
check('freshness: the same edit committed is stale too', a.returncode != 0 and 'evidence/ev-new.md' in (fc.get('stale_files') or []), a)
shutil.rmtree(T, ignore_errors=True)
# fail closed: without a valid start commit in the pinned manifest the footprint is incomplete, so completion is not confirmed
T = assessed_repo(); mf = os.path.join(T, 'runs', 'bA.json'); m = json.load(open(mf))
git(T, 'checkout', '-q', '--orphan', 'other'); git(T, 'commit', '-qm', 'unrelated root'); bad = head(T); git(T, 'checkout', '-q', '-f', 'main')
for nm, v in (('missing', None), ('malformed', 'abc'), ('not an ancestor', bad)):
    mm = {k: x for k, x in m.items() if k != 'start_commit'} | ({'start_commit': v} if v else {}); json.dump(mm, open(mf, 'w'))
    git(T, 'add', '-A'); git(T, 'commit', '-qm', f'start {nm}'); batch(T, 'retarget', 'bA', head(T), f'start commit {nm}')
    r = subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', '-c', "import sys, json; sys.path.insert(0, 'scripts'); import completion as c; print(json.dumps(c.final_check('bA')))"],
                       cwd=T, capture_output=True, text=True, env={**ENV, 'SB_ROOT': T})
    fc = json.loads((r.stdout.strip().split('\n') or ['{}'])[-1] or '{}')
    check(f'freshness: a {nm} start commit leaves the footprint incomplete, so final_check (shared with the Atlas) is not confirmed', fc.get('confirmed') is False and 'footprint' in fc.get('status', ''), r)
shutil.rmtree(T, ignore_errors=True)
# the audit runs batch-scoped lint (manifest and quote checks that close runs), and every content file the batch changed
# must be judged by a material line, whatever its action label
T = assessed_repo()
a = batch(T, 'audit', 'bA', STUB_LINT_FAIL_BATCH='1'); out = last_json(a)
check('audit: lint runs with --batch B, so a batch-scoped lint failure (e.g. a manifest mismatch) rejects completion', a.returncode != 0 and 'lint' in out.get('failed', []) and out['checks']['lint'].get('scope') == 'lint --batch bA', a)
shutil.rmtree(T, ignore_errors=True)
def cov_repo():
    T = repo([{'batch': 'b0', 'action': 'none'}])
    for d in ('evidence', 'concepts'): os.makedirs(os.path.join(T, d), exist_ok=True)
    for k, n in (('evidence', 'e'), ('evidence', 'old'), ('concepts', 'k')):
        open(os.path.join(T, k, n + '.md'), 'w').write(f'---\nname: {n}\nkind: finding\nattached_to: []\n---\n{n}.\n')
    json.dump(['bS', 'b191', 'bA', 'bM'], open(os.path.join(T, 'runs', 'retrieval-exempt.json'), 'w')); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'base')
    json.dump({'batch': 'bM', 'binding': 'snapshot-v1', 'retrieval': 'packets-v1', 'sources': [], 'start_commit': head(T)}, open(os.path.join(T, 'runs', 'bM.json'), 'w'))
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bM: preregister'); return T
def cov_after(T, edit, rows):
    edit(T)
    open(os.path.join(T, 'log.jsonl'), 'a').write(''.join(json.dumps({'batch': 'bM', 'source': 'sources/web/x.md', **r}) + '\n' for r in rows))
    batch(T, 'close', 'bM', 'report'); a = batch(T, 'audit', 'bM'); return a, last_json(a).get('checks', {}).get('content_coverage', {})
app = lambda p, t='\nmore\n': (lambda T: open(os.path.join(T, p), 'a').write(t))
rm = lambda p: (lambda T: os.remove(os.path.join(T, p)))
probs = lambda cc: cc.get('problems', [])
T = cov_repo(); a, cc = cov_after(T, app('evidence/e.md'), [])
check('content coverage: an unlogged edit fails', cc.get('ok') is False and any('evidence/e.md' in p for p in probs(cc)), a); shutil.rmtree(T, ignore_errors=True)
T = cov_repo(); a, cc = cov_after(T, app('evidence/e.md'), [{'action': 'move', 'concept': 'e'}])
check('content coverage: a file changed under a non-material action (move) fails', cc.get('ok') is False and any('evidence/e.md' in p for p in probs(cc)), a)
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bM', 'source': 'sources/web/x.md', 'action': 'refine', 'concept': 'e', 'why': 'records the moved content'}) + '\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'appended refine'); batch(T, 'retarget', 'bM', head(T), 'refine line appended for the moved content')
a = batch(T, 'audit', 'bM'); cc = last_json(a).get('checks', {}).get('content_coverage', {})
check('content coverage: an appended material line after a deliberate retarget covers it', cc.get('ok') is True, a); shutil.rmtree(T, ignore_errors=True)
T = cov_repo(); a, cc = cov_after(T, rm('evidence/old.md'), [{'action': 'refine', 'concept': 'old'}])
check('content coverage: a deletion without a logged merge fails', cc.get('ok') is False and any('evidence/old.md' in p for p in probs(cc)), a); shutil.rmtree(T, ignore_errors=True)
def merge_away(T): os.remove(os.path.join(T, 'evidence', 'old.md')); open(os.path.join(T, 'evidence', 'e.md'), 'a').write('\nabsorbed old\n')
T = cov_repo(); a, cc = cov_after(T, merge_away, [{'action': 'merge', 'concept': 'old'}, {'action': 'refine', 'concept': 'e'}])
check('content coverage: a logged merge that removes a file present at start is covered', cc.get('ok') is True, a); shutil.rmtree(T, ignore_errors=True)
T = cov_repo(); a, cc = cov_after(T, lambda T: (app('concepts/e.md', 'a concept with the same slug\n')(T), app('evidence/e.md')(T)), [{'action': 'refine', 'concept': 'e'}])
check('content coverage: a line whose slug exists as both kinds covers neither (a judgment of one kind never covers the other)',
      cc.get('ok') is False and any('concepts/e.md' in p and 'no material' in p for p in probs(cc)) and any('more than one file' in p for p in probs(cc)), a); shutil.rmtree(T, ignore_errors=True)
T = cov_repo(); m = json.load(open(os.path.join(T, 'runs', 'bM.json')))
git(T, 'checkout', '-q', '--orphan', 'other'); git(T, 'commit', '-qm', 'unrelated root'); m['start_commit'] = head(T); git(T, 'checkout', '-q', 'main')
json.dump(m, open(os.path.join(T, 'runs', 'bM.json'), 'w')); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'manifest with an unrelated start')
a, cc = cov_after(T, app('evidence/e.md'), [{'action': 'refine', 'concept': 'e'}])
check('content coverage: a start commit that is not an ancestor of the target fails the check (no exception)', cc.get('ok') is False and any('ancestor' in p for p in probs(cc)) and 'Traceback' not in a.stderr, a)
shutil.rmtree(T, ignore_errors=True)
# r12 #3: an unsupported or missing binding fails closed; it never downgrades a new batch to legacy
T, pre, snap = bound_repo()
m = json.load(open(os.path.join(T, 'runs', 'bS.json'))); m['binding'] = 'snapshot-v1-typo'; json.dump(m, open(os.path.join(T, 'runs', 'bS.json'), 'w'))
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'typo')
runfile(T, 'bS', 1, [{'log_line': 2, 'verdict': 'correct'}, {'log_line': 3, 'verdict': 'correct'}]); runfile(T, 'bS', 2, [{'log_line': 2, 'verdict': 'correct'}, {'log_line': 3, 'verdict': 'correct'}])
r = batch(T, 'vmerge', 'bS')
check('binding (r12 #3): vmerge refuses an unsupported binding value', r.returncode != 0 and 'unsupported binding' in r.stdout, r)
r, rb = audit_rb(T)
check('binding (r12 #3): audit fails an unsupported binding value instead of reporting legacy', r.returncode != 0 and rb.get('ok') is False and 'unsupported binding' in ' '.join(rb.get('problems', [])), r)
m.pop('binding'); json.dump(m, open(os.path.join(T, 'runs', 'bS.json'), 'w')); r, rb = audit_rb(T)
check('binding: a new batch whose manifest declares no binding fails closed', rb.get('ok') is False and 'not a known legacy batch' in ' '.join(rb.get('problems', [])), r)
os.remove(os.path.join(T, 'runs', 'bS.json')); r, rb = audit_rb(T)
check('binding: a new batch with no manifest fails closed', rb.get('ok') is False, r)
shutil.rmtree(T, ignore_errors=True)
T = repo(LOG); git(T, 'commit', '-q', '--allow-empty', '-m', 'bX: ingest 1 sources'); runfile(T, 'bX', 1, OK1); runfile(T, 'bX', 2, OK1)
r = batch(T, 'vmerge', 'bX'); out = json.loads(r.stdout) if r.returncode == 0 else {}
check('a known legacy batch still merges and says its binding is legacy', r.returncode == 0 and out.get('binding', '').startswith('legacy'), r)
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
