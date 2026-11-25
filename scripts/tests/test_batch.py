# test_batch.py: focused tests for scripts/batch.py gates (Codex review 2026-11-24, items 1, 3 and 7; validate-before-main 2026-11-25).
#   python3 scripts/tests/test_batch.py      exit 1 if any case fails
# Each case runs a copy of batch.py and store.py in a throwaway git repo under $TMPDIR, with stub lint/index/fitcap/
# signals/fixgap scripts whose results the case sets (STUB_LINT_RC, STUB_UNANSWERED), so no case touches the real store.
import os, sys, json, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); SCRIPTS = os.path.dirname(HERE)
ENV = {**os.environ, 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@t', 'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@t'}
STUBS = {
    'lint': "import os, sys\nrc = int(os.environ.get('STUB_LINT_RC', '0'))\nexp = os.environ.get('STUB_LINT_EXPECT')\nif exp is not None:\n    f = os.path.join(os.environ['SB_ROOT'], 'concepts', 'c.md'); got = open(f).read() if os.path.exists(f) else None\n    open(os.environ['STUB_LINT_LOG'], 'a').write(repr(got) + '\\n'); rc = rc or int(got != exp)\nrej = os.environ.get('STUB_LINT_REJECT')\nif rej is not None:\n    f = os.path.join(os.environ['SB_ROOT'], 'concepts', 'c.md'); rc = rc or int(os.path.exists(f) and open(f).read() == rej)\nprint('ERROR x: stub error' if rc else '', f'\\nlint: {rc} errors')\nsys.exit(rc)\n",
    'index': "import os\nopen(os.path.join(os.environ['SB_ROOT'], 'INDEX.md'), 'a').write('i\\n')\nv = os.environ.get('STUB_INDEX_WRITES_C')\nif v: open(os.path.join(os.environ['SB_ROOT'], 'concepts', 'c.md'), 'w').write(v)\n",
    'fitcap': "import os, subprocess\nm = os.environ.get('STUB_MOVE_MAIN')\nif m: subprocess.run(['git', '-C', os.environ['STUB_ROOT'], 'update-ref', 'refs/heads/main', m], check=True)\n",
    'signals': "print('signals: ok')\n",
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
# --- revision binding (snapshot-v1): verifier runs name the commit they judged; vmerge and audit check it explicitly
def bound_repo():
    T = repo([{'batch': 'b0', 'action': 'none'}])
    json.dump({'batch': 'bS', 'binding': 'snapshot-v1', 'sources': []}, open(os.path.join(T, 'runs', 'bS.json'), 'w'))
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bS: preregister'); pre = head(T)
    os.makedirs(os.path.join(T, 'concepts')); open(os.path.join(T, 'concepts', 'a.md'), 'w').write('a v1\n')
    open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bS', 'action': 'new', 'concept': 'a'}) + '\n' + json.dumps({'batch': 'bS', 'action': 'attach', 'concept': 'a'}) + '\n')
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'store work with no special subject'); snap = head(T)
    return T, pre, snap
def sruns(T, s1, s2, sb2=None):
    l = lambda s, sb=None: [{'log_line': 2, 'verdict': 'wrong', 'failure': 'use', 'should_be': sb or 'fix A', 'snapshot': s, 'concept': 'a', 'action': 'new'}, {'log_line': 3, 'verdict': 'correct', 'snapshot': s, 'concept': 'a', 'action': 'attach'}]
    runfile(T, 'bS', 1, [{k: v for k, v in x.items() if v is not None} for x in l(s1)]); runfile(T, 'bS', 2, [{k: v for k, v in x.items() if v is not None} for x in l(s2, sb2)])
T, pre, snap = bound_repo()
sruns(T, None, None); r = batch(T, 'vmerge', 'bS')
check('binding: vmerge refuses runs that do not name the commit they judged', r.returncode != 0 and 'name no snapshot' in r.stdout, r)
git(T, 'commit', '-q', '--allow-empty', '-m', 'later'); later = head(T)
sruns(T, snap, later); r = batch(T, 'vmerge', 'bS')
check('binding: vmerge refuses runs that judged different commits', r.returncode != 0 and 'judged different commits' in r.stdout, r)
sruns(T, pre, pre); r = batch(T, 'vmerge', 'bS')
check('binding: vmerge refuses a snapshot from before the ingest', r.returncode != 0 and 'judged before the ingest' in r.stdout, r)
sruns(T, snap[:12], snap[:12]); r = batch(T, 'vmerge', 'bS')
check('binding: vmerge refuses an abbreviated hash', r.returncode != 0 and 'not a full commit hash' in r.stdout, r)
sruns(T, snap, snap, sb2='fix B'); r = batch(T, 'vmerge', 'bS')
merged = [json.loads(l) for l in open(os.path.join(T, 'review', 'verify-bS.jsonl'))] if r.returncode == 0 else []
check('binding: vmerge binds verdicts to the named snapshot (not to a commit found by subject)',
      r.returncode == 0 and json.loads(r.stdout).get('binding') == 'snapshot-v1' and all(v.get('judged', {}).get('commit') == snap and v['judged'].get('source') == 'runs' for v in merged), r)
check("vmerge keeps both runs' different should_be", any(v.get('should_be_by_run') == {'1': 'fix A', '2': 'fix B'} or v.get('should_be_by_run') == {1: 'fix A', 2: 'fix B'} for v in merged), r)
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bS: ingest marker'); 
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'f-bS', 'action': 'refine', 'concept': 'a', 'why': 'verifier bS (log 2): fixed'}) + '\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'f-bS: verifier bS fixes'); fixed = head(T)
r = batch(T, 'audit', 'bS'); out = json.loads(r.stdout) if r.stdout.strip() else {}
check('binding: audit passes revision binding for runs and merged file bound to one pre-fix snapshot', out.get('checks', {}).get('revision_binding', {}).get('ok') is True and out['checks']['revision_binding'].get('snapshot') == snap, r)
vf = os.path.join(T, 'review', 'verify-bS.jsonl'); rows = [json.loads(l) for l in open(vf)]
for v in rows: v.setdefault('judged', {})['commit'] = later
open(vf, 'w').write(''.join(json.dumps(v) + '\n' for v in rows))
r = batch(T, 'audit', 'bS'); out = json.loads(r.stdout) if r.stdout.strip() else {}
check('binding: audit fails a merged file whose verdicts are bound to another commit', 'revision_binding' in out.get('failed', []), r)
sruns(T, fixed, fixed); r = batch(T, 'vmerge', 'bS')
check('binding: vmerge refuses a snapshot that already holds the fix lines', r.returncode != 0 and 'judged after the fix' in r.stdout, r)
shutil.rmtree(T, ignore_errors=True)
T = repo(LOG); git(T, 'commit', '-q', '--allow-empty', '-m', 'bX: ingest 1 sources'); runfile(T, 'bX', 1, OK1); runfile(T, 'bX', 2, OK1)
r = batch(T, 'vmerge', 'bX'); out = json.loads(r.stdout) if r.returncode == 0 else {}
check('a legacy batch (no snapshot-v1) still merges and says its binding is legacy', r.returncode == 0 and out.get('binding', '').startswith('legacy'), r)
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
