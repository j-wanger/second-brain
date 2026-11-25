# batch.py: the clerk steps of a batch, as code.
#   ./sb batch open  B [src ...]        (sources default to runs/plan.json) write runs/B.json (sources, process sha, start commit) and commit it
#   ./sb batch close B "report"        regenerate INDEX, lint --batch B, record the outcome, commit the batch; for a
#                                      snapshot-v1 batch, pin that commit as the review target (review/targets/B.json)
#   ./sb batch retarget B C "why"      set a new review target version deliberately (verifiers must re-judge it)
#   ./sb batch fix   B "report"        regenerate INDEX, lint, commit the verifier fixes (batch f-B) and review/verify-B.jsonl
#   ./sb batch vmerge B [--single]     merge verify-B.1/.2.jsonl into verify-B.jsonl; fails unless both runs judge every material line
#   ./sb batch audit B                 trusted end-of-workflow check: ingest and fix commits, verifier coverage, fixgap, lint (JSON; exit 1 on failure)
# Commits only the store paths and this batch's extraction folder, so parallel extractors are not swept in.
import re, sys, os, json, subprocess, hashlib, glob
import datetime; TODAY = datetime.date.today().isoformat()
sys.path.insert(0, os.path.dirname(__file__)); from store import *
TRAILER = '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_0132anUgQYP28SY4EPmxDRH5'
STORE = ['concepts', 'evidence', 'hubs', 'consumption/projects', 'log.jsonl', 'INDEX.md', 'MAP.md', 'review/rewording-proposals.jsonl']  # never consumption/agreed.json: only the orchestrator pulls sign-offs
def sh(*a, check=True):
    r = subprocess.run(a, cwd=ROOT, capture_output=True, text=True)
    if check and r.returncode: sys.exit(f'{" ".join(a)} failed: {r.stdout}{r.stderr}')
    return r
HERE = os.path.dirname(os.path.abspath(__file__))
def sb(*a):  # run this checkout's tools (main's, not a lane's copy) against ROOT
    return subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', os.path.join(HERE, a[0] + '.py'), *a[1:]],
                          cwd=ROOT, capture_output=True, text=True, env={**os.environ, 'SB_ROOT': ROOT})
def errs(lint): return [l for l in lint.stdout.split('\n') if l.startswith('ERROR')][:30] + lint.stdout.strip().split('\n')[-1:]
def sha(path):
    f = os.path.join(HERE, '..', path)
    return hashlib.sha256(open(f, 'rb').read()).hexdigest()[:12] if os.path.exists(f) else None
def commit(paths, msg):
    tracked = set(sh('git', 'ls-files', '--', *paths).stdout.split())
    sh('git', 'add', '-A', '--', *[p for p in paths if os.path.exists(P(p)) or any(f == p or f.startswith(p + '/') for f in tracked)])
    if sh('git', 'diff', '--cached', '--quiet', check=False).returncode == 0: return 'nothing to commit'
    sh('git', 'commit', '-q', '-m', msg + TRAILER)
    return sh('git', 'rev-parse', '--short', 'HEAD').stdout.strip()

import glob, shutil, tempfile
def sb_at(root, *a):  # run this checkout's tools against another root (the candidate clone or an export)
    return subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', os.path.join(HERE, a[0] + '.py'), *a[1:]],
                          cwd=root, capture_output=True, text=True, env={**os.environ, 'SB_ROOT': root})
def take_into(args):  # --into BRANCH names the destination (default main); it is never inferred from whatever is checked out
    if '--into' in args:
        i = args.index('--into'); dest = args[i + 1] if i + 1 < len(args) else ''
        if not dest: sys.exit('merge: --into needs a branch name')
        return f'refs/heads/{dest}', args[:i] + args[i + 2:]
    return 'refs/heads/main', args
def preflight(dest, avoid=None):  # the destination must be checked out, with no uncommitted tracked change; untracked files are left alone
    d = dest.removeprefix('refs/heads/')
    head = sh('git', 'symbolic-ref', '-q', 'HEAD', check=False).stdout.strip()
    if sh('git', 'rev-parse', '--verify', '-q', dest, check=False).returncode: sys.exit(f'merge: destination branch {d} does not exist')
    if head != dest:
        on = head.removeprefix('refs/heads/') if head else 'a detached HEAD'
        sys.exit(f'merge: the destination {d} must be checked out, but this checkout is on {on}. Run: git checkout {d}' +
                 (f' && ./sb batch merge-resume {avoid}' if avoid else '') + f' ({d} is unchanged)')
    if sh('git', 'status', '--porcelain', '--untracked-files=no').stdout.strip():
        sys.exit(f'merge: tracked files have uncommitted changes; commit or stash them first ({d} is unchanged)')
    return dest
def materialize(C, V):
    """Write commit C's tree into V byte for byte from its blobs: no export-ignore, export-subst, eol or filter conversion."""
    ents = []
    for e in subprocess.run(['git', 'ls-tree', '-r', '-z', '--full-tree', C], cwd=ROOT, capture_output=True).stdout.split(b'\0'):
        if not e: continue
        meta, path = e.split(b'\t', 1); mode, kind, sha = meta.split(b' ')
        if kind == b'blob': ents.append((mode, sha, path.decode()))
        elif kind == b'commit': os.makedirs(os.path.join(V, path.decode()), exist_ok=True)  # a submodule: an empty folder, as in a checkout
    cat = subprocess.run(['git', 'cat-file', '--batch'], cwd=ROOT, input=b''.join(sha + b'\n' for _, sha, _ in ents), capture_output=True)
    if cat.returncode: return False
    buf, i = cat.stdout, 0
    for mode, sha, path in ents:
        j = buf.index(b'\n', i); size = int(buf[i:j].split(b' ')[2]); data = buf[j + 1:j + 1 + size]; i = j + 1 + size + 1
        f = os.path.join(V, path); os.makedirs(os.path.dirname(f), exist_ok=True)
        if mode == b'120000': os.symlink(data.decode(), f)
        else:
            open(f, 'wb').write(data)
            if mode == b'100755': os.chmod(f, 0o755)
    return True
def promote(C, old, main_ref, res):
    """Validate commit C's exact tree, then move main_ref from old to C by compare-and-swap. Returns None or why it refused."""
    tree = sh('git', 'rev-parse', f'{C}^{{tree}}').stdout.strip()
    V = tempfile.mkdtemp(prefix='sb-validate-')
    lint = sb_at(V, 'lint') if materialize(C, V) else None
    shutil.rmtree(V, ignore_errors=True)
    res.update({'validated_commit': C, 'validated_tree': tree, 'lint_ok': bool(lint and lint.returncode == 0), 'lint': errs(lint) if lint else ['export failed']})
    if not res['lint_ok']: return 'lint errors on the candidate tree' if lint else 'could not write out the candidate tree'
    if sh('git', 'rev-parse', f'{C}^{{tree}}').stdout.strip() != tree: return 'the candidate tree changed during validation'
    if sh('git', 'status', '--porcelain', '--untracked-files=no').stdout.strip(): return 'tracked files changed in the live checkout during validation'
    # untracked files in the live checkout at paths the merge writes: identical copies are replaced by the commit, others refuse
    paths = [f for f in sh('git', 'diff', '--name-only', old, C).stdout.split('\n') if f]
    untracked = set(sh('git', 'ls-files', '--others', '--', *paths).stdout.split('\n')) - {''} if paths else set()
    clash = [f for f in sorted(untracked) if open(P(f), 'rb').read() != subprocess.run(['git', 'show', f'{C}:{f}'], cwd=ROOT, capture_output=True).stdout]
    if clash: res['untracked_clash'] = clash[:20]; return 'untracked files in the live checkout differ from what the merge writes at the same paths'
    cas = sh('git', 'update-ref', '-m', f'batch merge: validated {C[:12]}', main_ref, C, old, check=False)
    if cas.returncode: return f'{main_ref} moved after the candidate was built; the candidate is stale'
    for f in untracked: os.remove(P(f))
    rt = sh('git', 'read-tree', '-m', '-u', old, C, check=False)
    if rt.returncode:
        res.update({'partial': True, 'checkout_error': (rt.stdout + rt.stderr)[-400:],
                    'recover': f'{main_ref.removeprefix("refs/heads/")} already points at the validated {C[:12]}; do not reset it. Once the cause is cleared '
                               f'(for example a stale .git/index.lock), bring the files up with: git read-tree -m -u {old[:12]} {C[:12]} ; then delete the kept candidate and lane branches'})
        return 'PARTIAL'
    return None
def finish(res, why, main_ref, cand, merged, base):
    d = main_ref.removeprefix('refs/heads/'); res['destination'] = d
    res['main'] = sh('git', 'rev-parse', main_ref).stdout.strip()
    if why == 'PARTIAL':  # promoted, but the checkout did not follow: not a success; recovery state is kept
        res.update({'why': f'{d} was promoted to the validated commit but the checkout could not be updated', 'main_unchanged': False,
                    'lanes_kept': [f'lane-{n}' for n in merged]})
        if cand: res['candidate_kept'] = cand
        print(json.dumps(res))
        sys.exit(f'merge: PARTIAL. {res["recover"]}')
    if why:
        res.update({'why': why, 'main_unchanged': res['main'] == base, 'lanes_kept': [f'lane-{n}' for n in merged]})
        if cand: res['candidate_kept'] = cand
        print(json.dumps(res))
        sys.exit(f'merge: {why}. {d} is unchanged at {res["main"][:12]}' + (f'; the candidate is kept as branch {cand} (repair there, then: git checkout {d} && ./sb batch merge-resume {cand}' + ('' if d == 'main' else f' --into {d}') + ')' if cand else '') + '.')
    if cand: sh('git', 'branch', '-D', cand, check=False)
    for n in merged:  # lane worktrees and branches are recovery state: removed only once main holds the validated merge
        wt = os.path.join(os.path.dirname(ROOT), 'second-brain-lanes', n)
        sh('git', 'worktree', 'remove', '--force', wt, check=False); sh('git', 'branch', '-D', f'lane-{n}', check=False)
    print(json.dumps(res))
    sys.exit(0 if not res.get('failed') else 2)
cmd, B = sys.argv[1], sys.argv[2]
MATERIAL = ('new', 'refine', 'partial', 'attach', 'merge')  # log actions a verifier must judge
VERDICTS = {'correct', 'wrong', 'unclear', 'accept', 'reject'}  # VERIFY.md: line verdicts, and accept/reject/unclear for hub proposals
LEGACY_THROUGH = 190  # batches b1-b190 were opened before revision binding; any other id must declare a supported binding
def binding_mode(B):
    """('snapshot-v1' | 'legacy', None) or (None, why). Fails closed: a missing, unreadable or unsupported binding is an error
    unless B is a known legacy batch (b1-b190, or listed in runs/legacy-binding.json)."""
    try: listed = set(json.load(open(P('runs', 'legacy-binding.json'))))
    except (OSError, ValueError): listed = set()
    mm = re.fullmatch(r'b(\d+)', B); known_legacy = B in listed or bool(mm and int(mm.group(1)) <= LEGACY_THROUGH)
    try: m = json.load(open(P('runs', f'{B}.json')))
    except OSError: return ('legacy', None) if known_legacy else (None, f'no manifest runs/{B}.json, and {B} is not a known legacy batch')
    except ValueError: return None, f'manifest runs/{B}.json is not valid JSON'
    b = m.get('binding') if isinstance(m, dict) else None
    if b == 'snapshot-v1': return 'snapshot-v1', None
    if b is None and known_legacy: return 'legacy', None
    if b is None: return None, f'manifest runs/{B}.json declares no binding and {B} is not a known legacy batch'
    return None, f'unsupported binding {b!r} in runs/{B}.json'
def target(B, name=None):  # a pinned target: review/targets/B.json (ingest review, from close/retarget) or B.final.json (after the fix)
    try: t = json.load(open(P('review', 'targets', f'{name or B}.json')))
    except (OSError, ValueError): return None
    return t if isinstance(t, dict) and re.fullmatch(r'[0-9a-f]{40}', str(t.get('snapshot', ''))) else None
def pin_target(B, C, how, why='', name=None, extra=None):
    name = name or B; f = P('review', 'targets', f'{name}.json'); os.makedirs(os.path.dirname(f), exist_ok=True)
    old = target(B, name); hist = (old or {}).get('history', [])
    t = {'batch': B, 'version': (old or {}).get('version', 0) + 1, 'snapshot': C, 'tree': sh('git', 'rev-parse', f'{C}^{{tree}}').stdout.strip(),
         'set_by': how, **(extra or {}), 'history': hist + [{'version': (old or {}).get('version', 0) + 1, 'snapshot': C, 'set_by': how, 'why': why, 'date': TODAY}]}
    json.dump(t, open(f, 'w'), indent=1); open(f, 'a').write('\n')
    return t, commit([f'review/targets/{name}.json'], f'{B}: {"final" if name != B else "review"} target v{t["version"]} = {C[:12]} ({how})')
CONTENT = [p for p in STORE if p not in ('log.jsonl', 'INDEX.md', 'MAP.md')]  # store paths a repair can change (generated files excluded)
def obligations(B, S=None, F=None):
    """The trusted expected obligations of the repair stage, recomputed, never read from a self-reported list:
    (1) every merged row judged wrong (a material line or a missed item), with every run's suggestion, from the merged file
    whose integrity audit checks against the runs; (2) with S (the pinned ingest review target) and F (the final target),
    every content path that differs between them (added, modified, deleted or renamed), so that any repaired, created,
    moved or deleted output and any change made while settling an unclear finding is judged in the final state.
    Returns None when the merged file is missing or unreadable."""
    try: rows = [json.loads(l) for l in open(P('review', f'verify-{B}.jsonl')) if l.strip()]
    except (OSError, ValueError): return None
    out, m = [], 0
    for v in rows:
        if v.get('verdict') != 'wrong': continue
        if v.get('action') == 'missed': m += 1; oid = f'missed-{m}'
        elif v.get('log_line') is not None: oid = f'line-{v["log_line"]}'
        else: continue
        out.append({'id': oid, 'log_line': v.get('log_line'), 'concept': v.get('concept'), 'failure': v.get('failure'), 'should_be': v.get('should_be'),
                    'should_be_by_run': v.get('should_be_by_run'), 'judged_file': (v.get('judged') or {}).get('file')})
    if S and F:
        for l in sh('git', 'diff', '--name-status', '--no-renames', S, F, '--', *CONTENT).stdout.split('\n'):
            if not l.strip(): continue
            st, path = l.split('\t', 1)
            blob = sh('git', 'rev-parse', f'{F}:{path}', check=False).stdout.strip() if st[0] != 'D' else None
            out.append({'id': f'change:{path}', 'path': path, 'status': st[0], 'blob': blob})
    return out
def obligation_paths(obs):
    return sorted({o['path'] for o in obs if o.get('path')} | {o['judged_file'] for o in obs if o.get('judged_file')})
def fresh(F, paths):
    """Paths whose bytes differ from the final target F: in HEAD, in the index or in the working tree (absent counts)."""
    if not paths: return []
    bad = set()
    for p in paths:
        a = sh('git', 'rev-parse', f'{F}:{p}', check=False).stdout.strip() if sh('git', 'cat-file', '-e', f'{F}:{p}', check=False).returncode == 0 else None
        h = sh('git', 'rev-parse', f'HEAD:{p}', check=False).stdout.strip() if sh('git', 'cat-file', '-e', f'HEAD:{p}', check=False).returncode == 0 else None
        if a != h: bad.add(p)
    for l in sh('git', 'status', '--porcelain', '--untracked-files=all', '--', *paths).stdout.split('\n'):
        if l.strip(): bad.add(l[3:].split(' -> ')[-1])
    return sorted(bad)
FINAL_VERDICTS = {'resolved', 'not_resolved', 'unclear'}
def final_check(B):
    """Completion of the repair stage (snapshot-v1): 'confirmed' only when the final target pins a commit that holds the fix,
    a final verifier judged every obligation at exactly that commit as resolved, and no judged file changed since.
    Otherwise the repair is recorded but its result is not confirmed, and the status says why."""
    t = target(B, f'{B}.final'); it = target(B)
    if not t: return {'status': 'repairs not recorded as a final target (run ./sb batch fix)', 'confirmed': False}
    if not it: return {'status': 'no pinned ingest review target, so the repair delta cannot be computed', 'confirmed': False}
    F = t['snapshot']; res = {'final_target': F, 'final_version': t.get('version')}
    if not isinstance(t.get('obligations'), list): return {**res, 'status': 'final target has no obligations list (malformed)', 'confirmed': False}
    fx = [l for l in open(P('log.jsonl')) if f'"batch": "f-{B}"' in l]
    then = sh('git', 'show', f'{F}:log.jsonl', check=False).stdout
    if sh('git', 'merge-base', '--is-ancestor', F, 'HEAD', check=False).returncode or any(l.rstrip('\n') not in then for l in fx):
        return {**res, 'status': 'final target does not hold the current fix lines (re-run ./sb batch fix)', 'confirmed': False}
    exp = obligations(B, it['snapshot'], F)
    if exp is None: return {**res, 'status': 'merged verdicts unreadable, so the expected obligations cannot be computed', 'confirmed': False}
    key = lambda o: json.dumps(o, sort_keys=True)
    if sorted(map(key, exp)) != sorted(map(key, t['obligations'])):
        ids = lambda xs: sorted(o.get('id', '?') for o in xs)
        return {**res, 'status': 'the final target\'s obligations do not match those recomputed from the verdicts and the repair delta',
                'expected': ids(exp), 'recorded': ids(t['obligations']), 'confirmed': False}
    obs = exp; res['obligations'] = len(obs)
    if not obs: return {**res, 'status': 'confirmed (no wrong or missed findings and no content change to repair)', 'confirmed': True}
    try: rows = [json.loads(l) for l in open(P('review', f'verify-{B}.final.jsonl')) if l.strip()]
    except OSError: return {**res, 'status': 'repairs recorded; final state not verified (no review/verify-B.final.jsonl)', 'confirmed': False}
    except ValueError: return {**res, 'status': 'final verification file unreadable', 'confirmed': False}
    byid = {}
    for v in rows: byid.setdefault(v.get('obligation'), []).append(v)
    ids = [o['id'] for o in obs]
    probs = [f'{i}: not judged' for i in ids if i not in byid] + [f'{i}: judged {len(byid[i])} times' for i in ids if len(byid.get(i, [])) > 1]
    probs += [f'{k}: not an obligation of this batch' for k in byid if k not in ids]
    probs += [f'{v.get("obligation")}: judged {str(v.get("snapshot"))[:12]}, not the final target {F[:12]}' for v in rows if v.get('snapshot') != F]
    probs += [f'{v.get("obligation")}: verdict {v.get("verdict")!r}' for v in rows if v.get('verdict') not in FINAL_VERDICTS]
    multi = {o['id'] for o in obs if o.get('should_be_by_run')}
    probs += [f'{v.get("obligation")}: the runs suggested different repairs; say which were applied or why one was not (suggestions)' for v in rows if v.get('obligation') in multi and not v.get('suggestions')]
    if probs: return {**res, 'status': 'final verification incomplete or not bound to the final target', 'problems': probs[:20], 'confirmed': False}
    stale = fresh(F, obligation_paths(obs))
    if stale: return {**res, 'status': 'stale: files changed after the final verification', 'stale_files': stale[:20], 'confirmed': False}
    bad = [v['obligation'] for v in rows if v['verdict'] == 'not_resolved']; unc = [v['obligation'] for v in rows if v['verdict'] == 'unclear']
    if bad: return {**res, 'status': 'final verification failed: repairs not resolved', 'not_resolved': bad, 'unclear': unc, 'confirmed': False}
    if unc: return {**res, 'status': 'not confirmed: final verifier could not settle some repairs (a person must)', 'unclear': unc, 'confirmed': False}
    return {**res, 'status': 'confirmed: every repair judged resolved at the final target', 'confirmed': True}
def snapshot_check(B, runs, mat):
    """Revision binding: every judgment in every run names one full commit hash ("snapshot"); it resolves to a commit that
    is an ancestor of HEAD; log.jsonl at it holds every material line of B with today's content (so it is after the
    ingest) and no line of the fix batch f-B (so it is before the fix). Returns (problems, snapshot)."""
    probs, snaps = [], set()
    for k, run in enumerate(runs, 1):
        miss = [v.get('log_line') for v in run if not v.get('snapshot')]
        if miss: probs.append(f'run {k}: {len(miss)} judgment(s) name no snapshot (the commit they judged): {miss[:5]}')
        snaps |= {v['snapshot'] for v in run if v.get('snapshot')}
    if len(snaps) > 1: probs.append(f'the runs judged different commits: {sorted(s[:12] for s in snaps)}')
    if probs or not snaps: return probs or ['no snapshot named'], None
    S = snaps.pop(); t = target(B)
    if not t: return [f'no pinned review target review/targets/{B}.json (written by ./sb batch close)'], None
    if S != t['snapshot']: return [f'the runs judged {S[:12]}, but the pinned review target v{t["version"]} is {t["snapshot"][:12]} (re-run the verifiers on it, or set a new target with ./sb batch retarget)'], None
    full = sh('git', 'rev-parse', '--verify', '-q', f'{S}^{{commit}}', check=False).stdout.strip()
    if not full or not re.fullmatch(r'[0-9a-f]{40}', S) or full != S: return [f'snapshot {S[:12]} is not a full commit hash in this repository'], None
    if sh('git', 'merge-base', '--is-ancestor', S, 'HEAD', check=False).returncode: return [f'snapshot {S[:12]} is not an ancestor of HEAD'], None
    then = sh('git', 'show', f'{S}:log.jsonl', check=False).stdout.split('\n'); now = open(P('log.jsonl')).read().split('\n')
    gone = [n for n in sorted(mat) if n > len(then) or then[n - 1] != now[n - 1]]
    if gone: probs.append(f'snapshot {S[:12]} does not hold material lines {gone[:5]} as they are now (judged before the ingest, or the lines changed)')
    if any(f'"batch": "f-{B}"' in l for l in then): probs.append(f'snapshot {S[:12]} already contains fix lines of f-{B} (judged after the fix)')
    return probs, S
def merge_rows(runs):  # two runs -> merged rows: wrong if either says wrong; every run's distinct should_be kept
    RANK = {'wrong': 2, 'unclear': 1, 'correct': 0}
    judged, other = {}, []
    for k, run in enumerate(runs, 1):
        for v in run:
            if v.get('action') in ('missed', 'hub') or v.get('log_line') is None: other.append({**v, 'run': k}); continue
            judged.setdefault(v['log_line'], []).append({**v, 'run': k})
    out, agree, both = [], 0, 0
    for key, vs in sorted(judged.items(), key=lambda kv: kv[0]):
        best = max(vs, key=lambda v: RANK.get(v.get('verdict'), 0))
        if len(vs) > 1: both += 1; agree += len({v.get('verdict') for v in vs}) == 1
        row = {**best, 'runs': len(vs), 'votes': {v['run']: v.get('verdict') for v in vs}}
        sbs = {v['run']: v.get('should_be') for v in vs if v.get('should_be')}
        if len(set(sbs.values())) > 1: row['should_be_by_run'] = sbs
        out.append(row)
    hubs = {}
    for v in other:
        if v.get('action') == 'hub': hubs.setdefault(v.get('concept'), []).append(v)
        else: out.append(v)
    for c, vs in hubs.items():
        ok = len(vs) == len(runs) and all(v.get('verdict') == 'accept' for v in vs)
        out.append({**vs[0], 'verdict': 'accept' if ok else ('unclear' if any(v.get('verdict') == 'accept' for v in vs) else vs[0].get('verdict')), 'votes': [v.get('verdict') for v in vs]})
    return out, both, agree
def bind_rows(out, end, source, strict=False):
    """Attach to each judgment the file and blob it judged, as of commit `end`. With strict (snapshot-v1), a judgment on a
    log line takes its target from the pinned log line itself, not from the verifier's own concept field: a differing
    concept, or a target that does not resolve at `end`, is a problem, except a logged merge, whose idea file can be gone
    (recorded as absent). Missed items name no existing file and get no file binding. Returns the problems."""
    probs, logged = [], {}
    if strict and end:
        for n, l in enumerate(sh('git', 'show', f'{end}:log.jsonl').stdout.split('\n'), 1):
            try: logged[n] = json.loads(l) if l.strip() else {}
            except ValueError: logged[n] = {}
    for v in out:
        if not end or v.get('action') == 'hub': continue
        if strict and v.get('action') == 'missed' and v.get('log_line') is None: continue
        n = v.get('log_line'); entry = logged.get(n) if strict and isinstance(n, int) else None
        c = (entry or {}).get('concept') if strict else v.get('concept')
        if strict and entry is None: probs.append(f'line {n}: no log line {n} at {end[:12]}'); continue
        if strict and v.get('concept') and v['concept'] != c: probs.append(f'line {n}: judgment names concept {v["concept"]!r}, but the pinned log line names {c!r}'); continue
        if not c:
            if strict: probs.append(f'line {n}: the pinned log line names no concept to bind')
            continue
        for kind in ('concepts', 'evidence'):
            r = sh('git', 'rev-parse', f'{end}:{kind}/{c}.md', check=False)
            if r.returncode == 0: v['judged'] = {'commit': end, 'file': f'{kind}/{c}.md', 'blob': r.stdout.strip(), 'source': source}; break
        else:
            if strict and (entry or {}).get('action') == 'merge': v['judged'] = {'commit': end, 'file': None, 'absent': f'{c} (merged away)', 'source': source}
            elif strict: probs.append(f'line {n}: target {c!r} does not resolve to a concept or evidence file at {end[:12]}')
    return probs
def validate_runs(runs, mat, S):
    """Every original judgment in every run, checked against the pinned log at S before any merging (snapshot-v1), so the
    result cannot depend on run order or on which row the merge keeps. A row with a numeric log_line judges that log line:
    it must be a material line of the batch, carry a line verdict, not call itself hub or missed, match the logged action and
    concept where it names them, and its target must resolve at S (a logged merge may be gone). Extra rows: a hub judgment
    has no log_line, a hub verdict and an existing proposal file at S; a missed item has no log_line and a should_be."""
    probs, logged = [], {}
    for n, l in enumerate(sh('git', 'show', f'{S}:log.jsonl').stdout.split('\n'), 1):
        try: logged[n] = json.loads(l) if l.strip() else {}
        except ValueError: logged[n] = {}
    exists = lambda path: sh('git', 'cat-file', '-e', f'{S}:{path}', check=False).returncode == 0
    for k, run in enumerate(runs, 1):
        for i, v in enumerate(run, 1):
            where, n, act = f'run {k} row {i}', v.get('log_line'), v.get('action')
            if n is not None:
                if not str(n).isdigit() or int(n) not in mat: probs.append(f'{where}: log_line {n} is not a material line of this batch'); continue
                e = logged.get(int(n)) or {}
                if act in ('hub', 'missed'): probs.append(f'{where}: judges material line {n} but calls itself {act}'); continue
                if v.get('verdict') not in ('correct', 'wrong', 'unclear'): probs.append(f'{where}: line {n} needs a line verdict (correct, wrong, unclear), not {v.get("verdict")!r}')
                if act and act != e.get('action'): probs.append(f'{where}: line {n} names action {act!r}, the pinned log line is {e.get("action")!r}')
                if v.get('concept') and v['concept'] != e.get('concept'): probs.append(f'{where}: line {n} names concept {v["concept"]!r}, the pinned log line names {e.get("concept")!r}')
                c = e.get('concept')
                if not c: probs.append(f'{where}: the pinned log line {n} names no concept')
                elif not (exists(f'concepts/{c}.md') or exists(f'evidence/{c}.md') or e.get('action') == 'merge'):
                    probs.append(f'{where}: line {n} target {c!r} does not resolve at {S[:12]}')
            elif act == 'hub':
                if v.get('verdict') not in ('accept', 'reject', 'unclear'): probs.append(f'{where}: a hub judgment needs accept, reject or unclear')
                if not v.get('concept') or not exists(f'hubs/proposed/{v["concept"]}.md'): probs.append(f'{where}: hub proposal {v.get("concept")!r} does not exist at {S[:12]}')
            elif act == 'missed':
                if not v.get('should_be'): probs.append(f'{where}: a missed item needs a should_be')
            else: probs.append(f'{where}: a row with no log_line must be a hub judgment or a missed item')
    return probs
def merged_check(B, runs, mat, S):
    """The merged file review/verify-B.jsonl must equal what vmerge computes from the two runs at the pinned snapshot: every
    row (material verdicts, missed items, hub judgments), each the same number of times, field for field."""
    try: got = [json.loads(l) for l in open(P('review', f'verify-{B}.jsonl')) if l.strip()]
    except (OSError, ValueError): return ['merged file missing or unreadable']
    norm = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False)
    exp_rows = merge_rows(runs)[0]; probs = bind_rows(exp_rows, S, 'runs', strict=True)
    import collections
    E, G = collections.Counter(map(norm, exp_rows)), collections.Counter(map(norm, json.loads(json.dumps(got))))
    lost, extra = E - G, G - E
    rows = {}
    for v in got:
        if v.get('log_line') in mat: rows.setdefault(v['log_line'], []).append(v)
    miss = sorted(mat - set(rows)); dup = sorted(k for k, v in rows.items() if len(v) > 1)
    if miss: probs.append(f'merged file lacks verdicts for material lines {miss[:5]}')
    if dup: probs.append(f'merged file repeats material lines {dup[:5]}')
    el = {v['log_line']: json.loads(json.dumps(v)) for v in exp_rows if v.get('log_line') in mat}
    for k in sorted(set(rows) & set(el)):
        bad = [f for f in sorted(set(rows[k][0]) | set(el[k])) if rows[k][0].get(f) != el[k].get(f)]
        if bad: probs.append(f'line {k}: merged {", ".join(bad)} differ from the runs at {S[:12]}')
    if lost or extra:
        desc = lambda c: [(json.loads(k).get('action'), json.loads(k).get('log_line'), json.loads(k).get('concept')) for k in list(c.elements())[:5]]
        probs.append(f'merged file differs from the runs at {S[:12]}: {sum(lost.values())} expected row(s) missing or altered {desc(lost)}, {sum(extra.values())} row(s) not produced by the runs {desc(extra)}')
    return probs
def runs_check(B, single=False):
    """The verifier run files of batch B: both review/verify-B.1.jsonl and .2.jsonl (one with single), every line valid
    JSON with a verdict, each run non-empty, and EACH run judging every material log line of B (log_line = 1-based line
    number in log.jsonl). Returns (problems, runs, material line numbers)."""
    probs, runs = [], []
    mat = set()
    for i, l in enumerate(open(P('log.jsonl')), 1):
        if l.strip():
            x = json.loads(l)
            if x.get('batch') == B and x.get('action') in MATERIAL: mat.add(i)
    files = [P('review', f'verify-{B}.{k}.jsonl') for k in (1, 2)]
    present = [f for f in files if os.path.exists(f)]
    if single:
        if not present: probs.append(f'no verifier run file review/verify-{B}.1.jsonl or .2.jsonl')
        present = present[:1]
    else:
        for f in files:
            if f not in present: probs.append(f'missing {os.path.relpath(f, ROOT)}')
    for f in present:
        run, bad, unknown, noline = [], [], [], []
        for n, l in enumerate(open(f), 1):
            if not l.strip(): continue
            try: v = json.loads(l)
            except ValueError: bad.append(n); continue
            if not isinstance(v, dict) or not v.get('verdict'): bad.append(n); continue
            if v['verdict'] not in VERDICTS: unknown.append(f"{n}:{v['verdict']}"); continue
            if v.get('action') not in ('missed', 'hub') and not str(v.get('log_line', '')).isdigit(): noline.append(n); continue
            run.append(v)
        rel = os.path.relpath(f, ROOT)
        if bad: probs.append(f'{rel}: lines without valid JSON or a verdict: {bad[:10]}')
        if unknown: probs.append(f'{rel}: unknown verdicts (allowed {sorted(VERDICTS)}): {unknown[:10]}')
        if noline: probs.append(f'{rel}: judgments without a numeric log_line: {noline[:10]}')
        if mat and not run: probs.append(f'{rel}: no verdicts ({len(mat)} material log lines to judge)')
        # the two-run contract: EACH independent run judges every material line (their union is not enough)
        own = {int(v['log_line']) for v in run if str(v.get('log_line', '')).isdigit()}
        unj = sorted(mat - own)
        if unj: probs.append(f'{rel}: {len(unj)} of {len(mat)} material log lines not judged by this run: {unj[:10]}')
        runs.append(run)
    return probs, runs, mat
def commit_with(prefix):
    return next((l.split(' ', 1) for l in sh('git', 'log', '--format=%H %s').stdout.split('\n') if ' ' in l and l.split(' ', 1)[1].startswith(prefix)), None)
mp = P('runs', f'{B}.json')

def signals():  # capture failure signals after every close and fix (close-the-production-loop); a failed capture is loud
    r = sb('signals', '--quiet')
    out = [l for l in r.stdout.splitlines() if l.strip()]
    return {'ok': r.returncode == 0, 'anomalies': [l for l in out if l.startswith('ANOMALY')], 'summary': out[-1] if out else 'signals: no output (capture did not run)'}

if cmd == 'open':
    if os.path.exists(mp) and os.environ.get('SB_REOPEN') != '1':  # preregister-runs-keep-failures: a manifest is never silently replaced
        sys.exit(f'runs/{B}.json exists (opened at {json.load(open(mp)).get("start_commit", "?")[:8]}); use a new batch id, or SB_REOPEN=1 to replace it on purpose')
    if os.environ.get('SB_NO_SANDBOX') != '1':  # check-a-setting-by-its-effect: no batch starts where agents could write anywhere
        sc = subprocess.run(['sh', os.path.join(HERE, 'sandbox_check.sh')], cwd=ROOT, capture_output=True, text=True)
        if sc.returncode: sys.exit('sandbox check failed (set SB_NO_SANDBOX=1 to open anyway):\n' + sc.stdout)
    srcs = sys.argv[3:] or next(b['sources'] for b in json.load(open(P('runs', 'plan.json'))) if b['id'] == B)
    missing = [s for s in srcs if note_text(s) is None]
    if missing: sys.exit(f'sources not found: {missing}')
    harness = {f: sha(f) for f in ('PROCESS.md', 'EXTRACT.md', 'VERIFY.md', 'FIX.md', 'scripts/lint.py', 'scripts/batch.py', 'scripts/store.py', 'scripts/workflows/lanes-ingest.js')}
    m = {'batch': B, 'created': '2026-11-16', 'process': f'PROCESS.md sha256:{harness["PROCESS.md"]}; EXTRACT.md two-stage',
         'harness': {'mode': os.environ.get('SB_MODE', 'lanes'), 'model': os.environ.get('SB_MODEL', 'claude-opus-5-5 (inherited)'), 'sha256': harness},
         'selection': 'remaining coverage.jsonl notes, verdict not skip, ordered by relevance then verdict',
         'start_commit': sh('git', 'rev-parse', 'HEAD').stdout.strip(), 'binding': 'snapshot-v1', 'sources': srcs}
    json.dump(m, open(mp, 'w'), indent=1); open(mp, 'a').write('\n')
    print(B, 'opened at', commit([f'runs/{B}.json'], f'{B}: preregister {len(srcs)} sources'))
elif cmd == 'close':
    sb('index'); lint = sb('lint', '--batch', B)
    m = json.load(open(mp));     m['outcome'] = {'status': 'complete' if lint.returncode == 0 else 'lint errors', 'lint_tail': lint.stdout.strip().split('\n')[-1],
                    'agent_report': ' '.join(sys.argv[3:])[:1500]}
    json.dump(m, open(mp, 'w'), indent=1); open(mp, 'a').write('\n')
    h = commit(STORE + [f'runs/{B}.json', f'extract/{B}'], f'{B}: ingest {len(m["sources"])} sources')
    full = sh('git', 'rev-parse', 'HEAD').stdout.strip()
    if binding_mode(B)[0] == 'snapshot-v1': pin_target(B, full, 'close')  # the review target is fixed here, before any verifier runs
    sg = signals(); print(json.dumps({'commit': h, 'snapshot': full, 'lint_ok': lint.returncode == 0, 'lint': errs(lint), 'signals': sg})); sys.exit(0 if lint.returncode == 0 and sg['ok'] else 1)
elif cmd == 'retarget':  # ./sb batch retarget B COMMIT "why": a deliberate new review target (new version); old runs no longer match
    C = sh('git', 'rev-parse', '--verify', '-q', f'{sys.argv[3]}^{{commit}}', check=False).stdout.strip() if len(sys.argv) > 3 else ''
    why = ' '.join(sys.argv[4:]).strip()
    if not C or not why: sys.exit('retarget: usage ./sb batch retarget B COMMIT "why"')
    if binding_mode(B)[0] != 'snapshot-v1': sys.exit(f'retarget: {B} is not a snapshot-v1 batch')
    if sh('git', 'merge-base', '--is-ancestor', C, 'HEAD', check=False).returncode: sys.exit(f'retarget: {C[:12]} is not an ancestor of HEAD')
    t, h = pin_target(B, C, 'retarget', why); print(json.dumps({'batch': B, 'version': t['version'], 'snapshot': C, 'commit': h}))
elif cmd == 'fix':
    gap = sb('fixgap', B)  # completeness-query-before-work: every wrong or missed verdict has a fix line
    if gap.returncode and os.environ.get('SB_FIXGAP_OK') != '1': sys.exit('unanswered verifier judgments (set SB_FIXGAP_OK=1 to commit anyway):\n' + gap.stdout)
    # bind-check-to-hash: a wrong verdict whose file changed after it was judged (another lane, a later batch) is listed,
    # since the fix was made against text the verifier never saw; checked against HEAD before this fix is committed
    vf = os.path.join(os.environ.get('SB_VERIFY_DIR') or P('review'), f'verify-{B}.jsonl'); moved = []  # SB_VERIFY_DIR: a lane reads main's verifier files
    for l in (open(vf) if os.path.exists(vf) else []):
        v = json.loads(l) if l.strip() else {}
        j = v.get('judged')
        if v.get('verdict') != 'wrong' or not j: continue
        if not j.get('file'): continue
        r = sh('git', 'rev-parse', f'HEAD:{j["file"]}', check=False)
        if r.returncode == 0 and not r.stdout.strip().startswith(j['blob']): moved.append(f'{j["file"]} (log {v.get("log_line")})')
    sb('index'); lint = sb('lint')
    h = commit(STORE + [f'review/verify-{B}.jsonl'], f'f-{B}: verifier {B} fixes\n\n' + ' '.join(sys.argv[3:])[:1500] + (f'\n\nJudged files changed since verification: {", ".join(moved[:20])}' if moved else ''))
    fin = {}
    if binding_mode(B)[0] == 'snapshot-v1':  # the repaired state becomes its own target; the ingest review target is not touched
        full = sh('git', 'rev-parse', 'HEAD').stdout.strip(); it = target(B)
        obs = obligations(B, it['snapshot'], full) if it else None
        if obs is None: sys.exit(f'fix: cannot compute the repair obligations of {B} (no pinned review target or unreadable merged verdicts); the fix commit {h} stands, no final target was pinned')
        ft, _ = pin_target(B, full, 'fix', ' '.join(sys.argv[3:])[:300], name=f'{B}.final', extra={'kind': 'final', 'obligations': obs})
        fin = {'final_snapshot': full, 'final_version': ft['version'], 'obligations': len(obs)}
    sg = signals(); print(json.dumps({'commit': h, 'lint_ok': lint.returncode == 0, 'lint': errs(lint), 'signals': sg, 'changed_since_judged': moved, **fin})); sys.exit(0 if lint.returncode == 0 and sg['ok'] else 1)
# --- parallel lanes (git worktrees under ../second-brain-lanes/<name>, branch lane-<name>)
#   ./sb batch lane NAME [B]      create the worktree from main HEAD; with B, also preregister B inside it
#   ./sb batch merge NAME ...     build a candidate in an isolated clone (lane merges, dedupe, fitcap, INDEX, this round's
#                                 extracts and verifier files), lint an export of its exact tree, then move main to it by
#                                 compare-and-swap; on failure main is unchanged and the candidate is kept as a unique branch
#   ./sb batch merge-resume CAND  validate and promote a kept (possibly repaired) candidate branch
elif cmd == 'commit':
    lint = sb('lint')
    h = commit(STORE + ['review'], ' '.join(sys.argv[2:])[:1500] or 'store commit')
    print(json.dumps({'commit': h, 'lint_ok': lint.returncode == 0, 'lint': errs(lint)})); sys.exit(0 if lint.returncode == 0 else 1)
elif cmd == 'pull':  # ./sb batch pull DIR: DIR holds the Atlas database export (state/*.json, proposals/*.json)
    d = B; ag, dec = {}, {}
    for f in sorted(glob.glob(os.path.join(d, 'state', '*.json'))):
        j = json.load(open(f)); j = j.get('data', j)
        if j.get('state'): ag[os.path.basename(f)[:-5]] = {k: j.get(k) for k in ('at', 'state', 'statement')}
    for f in sorted(glob.glob(os.path.join(d, 'proposals', '*.json'))):
        j = json.load(open(f)); j = j.get('data', j); dec[os.path.basename(f)[:-5]] = j
    if not ag: print(json.dumps({'ok': False, 'why': 'no state documents found'})); sys.exit(1)
    json.dump(ag, open(P('consumption', 'agreed.json'), 'w'), indent=1, ensure_ascii=False); open(P('consumption', 'agreed.json'), 'a').write('\n')
    json.dump(dec, open(P('review', 'proposal-decisions.json'), 'w'), indent=1, ensure_ascii=False)
    # apply proposals the owner accepted: the signed text is now the proposal's wording
    applied, hubs_signed = [], []
    pf = P('review', 'rewording-proposals.jsonl')
    props = [json.loads(l) for l in open(pf) if l.strip()] if os.path.exists(pf) else []
    for pr in props:
        dd = dec.get(pr['id'].replace('@', '__')) or dec.get(pr['id'])
        a = ag.get(pr['concept'])
        if not dd or dd.get('decision') != 'accepted' or not a or a.get('statement') != pr['after']: continue
        cf = P('concepts', pr['concept'] + '.md')
        if not os.path.exists(cf): continue
        txt = open(cf).read(); head, body = txt.split('---', 2)[1], txt.split('---', 2)[2]
        cur = body.strip().split('\n## ')[0].strip()
        if cur == pr['after']: continue
        if cur != pr['before']: continue
        body = body.replace(cur, pr['after'], 1).rstrip('\n') + f"\n- {TODAY} p: owner accepted proposal {pr['id']}; statement replaced\n"
        open(cf, 'w').write('---' + head + '---' + body)
        with open(P('log.jsonl'), 'a') as fh: fh.write(json.dumps({'batch': 'p', 'source': None, 'concept': pr['concept'], 'action': 'refine', 'why': f"owner accepted rewording proposal {pr['id']} in the Atlas", 'statement_before': pr['before'], 'statement_after': pr['after'], 'store_gap': None}, ensure_ascii=False) + '\n')
        applied.append(pr['id'])
    for k, a in ag.items():
        if k.startswith('hub:') and a.get('state') == 'agreed' and os.path.exists(P('hubs', k[4:] + '.md')):
            hf = P('hubs', k[4:] + '.md'); ht = open(hf).read()
            if 'status: proposed' in ht:
                open(hf, 'w').write(ht.replace('status: proposed', 'status: agreed', 1).rstrip('\n') + f"\n- {TODAY} p: signed off in the Atlas\n"); hubs_signed.append(k)
    themes_signed = []
    for tf in glob.glob(P('themes', '*.md')):  # a theme is agreed only while its text is the one the owner signed
        tt = open(tf).read(); body = tt.split('\n---\n', 1)[-1].split('\n## History')[0].strip()
        a = ag.get('theme:' + os.path.basename(tf)[:-3]) or {}
        want = 'agreed' if a.get('state') == 'agreed' and a.get('statement') == body else 'proposed'
        if f'status: {want}' not in tt:
            other = 'proposed' if want == 'agreed' else 'agreed'
            open(tf, 'w').write(tt.replace(f'status: {other}', f'status: {want}', 1).rstrip('\n') + f'\n- {TODAY} p: {"signed off in the Atlas" if want == "agreed" else "text changed since sign-off; back to proposed"}\n')
            themes_signed.append((os.path.basename(tf)[:-3], want))
    sb('index'); lint = sb('lint')
    sh('git', 'add', '--', 'consumption/agreed.json', 'themes', 'review/proposal-decisions.json', *STORE)
    h = 'nothing to commit'
    if sh('git', 'diff', '--cached', '--quiet', check=False).returncode:
        sh('git', 'commit', '-q', '-m', f'p: sign-offs pulled ({sum(1 for a in ag.values() if a["state"] == "agreed")} agreed); proposals applied: {", ".join(applied) or "none"}' + TRAILER)
        h = sh('git', 'rev-parse', '--short', 'HEAD').stdout.strip()
    print(json.dumps({'ok': lint.returncode == 0, 'agreed': sum(1 for a in ag.values() if a['state'] == 'agreed'), 'applied': applied, 'hubs_signed': hubs_signed, 'themes': themes_signed, 'commit': h, 'lint': errs(lint)}))
    sys.exit(0 if lint.returncode == 0 else 1)
elif cmd == 'vmerge':  # two independent verifier runs -> one verdict file: wrong if either says wrong (audit: one run catches ~7/10)
    # ./sb batch vmerge B [--single]: fails unless both runs exist, parse, have verdicts and together judge every material
    # log line of B; --single merges one run on purpose and says so in the output
    single = '--single' in sys.argv[3:]
    probs, runs, mat = runs_check(B, single)
    S = None; mode, merr = binding_mode(B)
    if merr: probs.append(merr)
    if not probs and mode == 'snapshot-v1':
        sp, S = snapshot_check(B, runs, mat); probs += sp
        if S: probs += validate_runs(runs, mat, S)  # every original judgment, before merging
    if probs: print(json.dumps({'batch': B, 'ok': False, 'missing': not runs, 'problems': probs})); sys.exit(f'vmerge {B} refused: ' + '; '.join(probs))
    out, both, agree = merge_rows(runs)
    # bind-check-to-hash: each verdict names the blob of the file it judged, as of the pinned snapshot (snapshot-v1);
    # legacy batches fall back to the commit found by its "B: ingest" subject, and say so
    end = S or next((l.split(' ', 1)[0] for l in sh('git', 'log', '--format=%H %s').stdout.split('\n') if l.split(' ', 1)[-1].startswith(f'{B}: ingest')), None)
    bp = bind_rows(out, end, 'runs' if S else 'legacy-subject', strict=bool(S))
    if bp: print(json.dumps({'batch': B, 'ok': False, 'problems': bp})); sys.exit(f'vmerge {B} refused: ' + '; '.join(bp))
    with open(P('review', f'verify-{B}.jsonl'), 'w') as f:
        for v in out: f.write(json.dumps({**v, 'mode': 'single'} if single else v, ensure_ascii=False) + '\n')
    print(json.dumps({'batch': B, 'ok': True, 'runs': '1 (single mode)' if single else len(runs), 'material_lines': len(mat), 'lines_both': both, 'agreement': round(agree / both, 3) if both else None, 'bound_to_blob': sum(1 for v in out if v.get('judged')), 'snapshot': S, 'binding': 'snapshot-v1' if S else 'legacy (judged commit found by subject)'}))
elif cmd == 'vcount':  # verifier counts computed from the file, not from the verifier's own report
    vf = P('review', f'verify-{B}.jsonl')
    if not os.path.exists(vf): print(json.dumps({'batch': B, 'missing': True})); sys.exit(f'vcount {B}: no review/verify-{B}.jsonl (run vmerge)')
    V = [json.loads(l) for l in open(vf) if l.strip()]
    _, _, mat = runs_check(B)
    unj = sorted(mat - {int(v['log_line']) for v in V if str(v.get('log_line', '')).isdigit() and v.get('verdict')})
    c = {'correct': 0, 'wrong': 0, 'unclear': 0, 'missed': 0, 'hub_accept': 0, 'failures': {}}
    for v in V:
        if v.get('action') == 'missed': c['missed'] += 1
        elif v.get('action') == 'hub': c['hub_accept'] += v.get('verdict') == 'accept'
        elif v.get('verdict') in c: c[v['verdict']] += 1
        if v.get('verdict') == 'wrong' or v.get('action') == 'missed':
            k = v.get('failure') or 'none'; c['failures'][k] = c['failures'].get(k, 0) + 1
    j = c['correct'] + c['wrong'] + c['unclear']; c['judged'] = j
    c['bad_rate'] = round((c['wrong'] + c['missed']) / (j + c['missed']), 3) if j + c['missed'] else 0  # pooled, kept for old records
    # no-weighted-composite-score: rates kept apart by cost level (LEVEL in scripts/signals.py) and missed items apart
    LV = {'support': 'B', 'use': 'B', 'layer': 'B', 'kind': 'B', 'placement': 'B', 'retrieval': 'C', 'wording': 'C', 'extraction': 'C'}
    wr = [v for v in V if v.get('verdict') == 'wrong' and v.get('action') not in ('missed', 'hub')]
    c['rate_B'] = round(sum(1 for v in wr if LV.get(v.get('failure'), 'B') == 'B') / j, 3) if j else 0
    c['rate_C'] = round(sum(1 for v in wr if LV.get(v.get('failure')) == 'C') / j, 3) if j else 0
    c['missed_rate'] = round(c['missed'] / (j + c['missed']), 3) if j + c['missed'] else 0
    c['material_lines'] = len(mat); c['unjudged'] = unj[:20]
    print(json.dumps({'batch': B, **c}))
    if unj: sys.exit(f'vcount {B}: {len(unj)} of {len(mat)} material log lines have no verdict in review/verify-{B}.jsonl')
elif cmd == 'record':  # persist a round's diagnoses: ./sb batch record NAME < json
    x = json.loads(sys.stdin.read()); x['round'] = B
    with open(P('review', 'rounds.jsonl'), 'a') as f: f.write(json.dumps(x, ensure_ascii=False) + '\n')
    print('recorded', B)
elif cmd == 'lane':
    name = B; wt = os.path.join(os.path.dirname(ROOT), 'second-brain-lanes', name)
    if os.path.exists(wt): sh('git', 'worktree', 'remove', '--force', wt, check=False)
    sh('git', 'worktree', 'prune'); os.makedirs(os.path.dirname(wt), exist_ok=True)
    sh('git', 'worktree', 'add', '-q', '-B', f'lane-{name}', wt, 'HEAD')
    out = {'worktree': wt, 'base': sh('git', 'rev-parse', '--short', 'HEAD').stdout.strip()}
    if len(sys.argv) > 3:
        r = subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', os.path.join(HERE, 'batch.py'), 'open', sys.argv[3]],
                           cwd=wt, capture_output=True, text=True, env={**os.environ, 'SB_ROOT': wt})
        out['open'] = (r.stdout + r.stderr).strip(); out['ok'] = r.returncode == 0
    print(json.dumps(out))
elif cmd == 'merge':
    dest, names = take_into(sys.argv[2:]); merged, failed = [], []
    base = sh('git', 'rev-parse', dest).stdout.strip()
    resolved_props = []
    touched = {}
    for n in names:
        mb = sh('git', 'merge-base', 'HEAD', f'lane-{n}').stdout.strip()
        for l in sh('git', 'diff', '--name-status', mb, f'lane-{n}', '--', 'concepts', 'evidence', 'hubs').stdout.split('\n'):
            if l.strip(): st, f = l.split('\t', 1)[0], l.split('\t')[-1]; touched.setdefault(f, []).append(f'{n}:{st[0]}')
    overlap = {f: v for f, v in touched.items() if len(v) > 1}
    import re as _re
    ALLOWED = _re.compile(r'^(concepts/|evidence/|hubs/|consumption/projects/[\w-]+/applies\.md$|log\.jsonl$|INDEX\.md$|MAP\.md$|runs/[\w-]+\.json$|review/rewording-proposals\.jsonl$)')
    for n in list(names):
        mb = sh('git', 'merge-base', 'HEAD', f'lane-{n}').stdout.strip()
        bad = [f for f in sh('git', 'diff', '--name-only', mb, f'lane-{n}').stdout.split() if f != f'review/targets/{n}.json' and (not ALLOWED.match(f) or (f.startswith('runs/') and f != f'runs/{n}.json'))]
        if bad: failed.append({'lane': n, 'why': f'touches paths outside the store: {bad[:10]}'}); names.remove(n); continue
        if not n.startswith('fix-'):
            r = sh('git', 'show', f'lane-{n}:runs/{n}.json', check=False)
            if r.returncode or json.loads(r.stdout).get('outcome', {}).get('status') != 'complete':
                failed.append({'lane': n, 'why': 'manifest outcome is not complete (lane not closed with clean lint)'}); names.remove(n)
    # validate-before-main (implementation gap; v2 after review r10). The candidate is built in an isolated local clone, so
    # untracked files and hooks of the live checkout never reach it; only named extras are copied in. Lint runs on a fresh
    # export of the exact committed candidate tree; main moves by compare-and-swap to that same commit, and only then is the
    # live checkout brought to it. A failed or stale candidate is kept under a unique ref and main is unchanged.
    main_ref = preflight(dest)
    if not names:
        print(json.dumps({'merged': [], 'failed': failed, 'base': base})); sys.exit(f'merge: no lane can be merged; {main_ref} is unchanged')
    tmp = tempfile.mkdtemp(prefix='sb-merge-'); D = os.path.join(tmp, 'cand')
    def g(*a, check=True):  # git in the isolated clone; hooks never run there
        r = subprocess.run(['git', '-c', 'core.hooksPath=/dev/null', *a], cwd=D, capture_output=True, text=True)
        if check and r.returncode: shutil.rmtree(tmp, ignore_errors=True); sys.exit(f'merge (candidate clone): git {" ".join(a)} failed: {r.stdout}{r.stderr} ({main_ref} is unchanged)')
        return r
    sh('git', 'clone', '-q', '--no-checkout', ROOT, D)
    g('checkout', '-q', '-b', 'candidate', base)
    for n in names:
        r = g('merge', '--no-ff', '-q', '-m', f'merge lane {n}' + TRAILER, f'origin/lane-{n}', check=False)
        if r.returncode:
            # a hub proposal promoted or rejected by the fix lane while a batch lane edited it: keep the move
            conf = [l[3:] for l in g('status', '--porcelain').stdout.split('\n') if l[:2] in ('UD', 'DU', 'UU', 'AA', 'DD', 'AU', 'UA')]
            if conf and all(c.startswith('hubs/proposed/') for c in conf):
                for c in conf: g('rm', '-q', '--', c, check=False)
                g('commit', '-q', '--no-edit', check=False); merged.append(n); resolved_props.extend(conf)
            else: g('merge', '--abort', check=False); failed.append({'lane': n, 'why': (r.stdout + r.stderr)[-600:]})
        else: merged.append(n)
    # union merges repeat a line both lanes added: drop exact duplicates under Implementations/Sources (never History)
    deduped = []
    for f in overlap:
        fp = os.path.join(D, f)
        if not os.path.exists(fp): continue
        out, sec, seen, changed = [], None, set(), False
        for l in open(fp).read().split('\n'):
            if l.startswith('## '): sec, seen = l[3:].strip(), set()
            if sec in ('Implementations', 'Sources') and l.startswith('- '):
                if l in seen: changed = True; continue
                seen.add(l)
            out.append(l)
        if changed: open(fp, 'w').write('\n'.join(out)); deduped.append(f)
    sb_at(D, 'fitcap'); sb_at(D, 'index')
    # the only files taken from the live checkout: this round's extraction folders and verifier files, named one by one
    copied = []
    for n in merged:
        for rel in [f'extract/{n}'] + sorted(os.path.relpath(f, ROOT) for f in glob.glob(P('review', f'verify-{n}.jsonl')) + glob.glob(P('review', f'verify-{n}.*.jsonl'))):
            src = P(rel)
            if os.path.isdir(src):
                for dp, _, fs in os.walk(src):
                    for fn in fs: copied.append(os.path.relpath(os.path.join(dp, fn), ROOT))
            elif os.path.isfile(src): copied.append(rel)
    for rel in copied: os.makedirs(os.path.dirname(os.path.join(D, rel)), exist_ok=True); shutil.copy2(P(rel), os.path.join(D, rel))
    g('add', '-A', '--', *[p for p in STORE if os.path.exists(os.path.join(D, p)) or g('ls-files', '--', p).stdout.strip()], *copied)
    if g('diff', '--cached', '--quiet', check=False).returncode: g('commit', '-q', '-m', 'round: merged ' + ', '.join(merged) + '; INDEX regenerated' + TRAILER)
    C = g('rev-parse', 'HEAD').stdout.strip()
    cand = None
    if merged:  # keep the candidate in the live repository under a ref no earlier attempt holds (never reset or overwritten)
        k = 1
        while sh('git', 'rev-parse', '--verify', '-q', f'refs/heads/merge-candidate-{base[:12]}-{k}', check=False).returncode == 0: k += 1
        cand = f'merge-candidate-{base[:12]}-{k}'
        sh('git', 'fetch', '-q', D, f'candidate:refs/heads/{cand}')
    shutil.rmtree(tmp, ignore_errors=True)
    res = {'merged': merged, 'failed': failed, 'base': base, 'promoted_while_edited': resolved_props, 'overlap': overlap, 'deduped': deduped,
           'copied_from_live_checkout': copied, 'candidate': cand, 'candidate_commit': C}
    why = 'no lane merged' if not merged else promote(C, base, main_ref, res)
    finish(res, why, main_ref, cand, merged, base)
elif cmd == 'merge-resume':  # ./sb batch merge-resume CANDIDATE: validate and promote a kept (possibly repaired) candidate
    dest, rest = take_into(sys.argv[2:]); cand = rest[0] if rest else ''
    if not cand: sys.exit('merge-resume: name the candidate branch')
    main_ref = preflight(dest, avoid=cand)
    C = sh('git', 'rev-parse', '--verify', '-q', f'refs/heads/{cand}', check=False).stdout.strip()
    if not C: sys.exit(f'merge-resume: no branch {cand}')
    old = sh('git', 'rev-parse', main_ref).stdout.strip()
    if sh('git', 'merge-base', '--is-ancestor', old, C, check=False).returncode:
        sys.exit(f'merge-resume: {cand} does not descend from the current {main_ref} ({old[:12]}); rebuild it with ./sb batch merge (main is unchanged)')
    merged = [l[len('merge lane '):] for l in sh('git', 'log', '--format=%s', f'{old}..{C}').stdout.split('\n') if l.startswith('merge lane ')]
    res = {'resumed': cand, 'merged': merged, 'base': old, 'candidate': cand, 'candidate_commit': C}
    finish(res, promote(C, old, main_ref, res), main_ref, cand, merged, old)
elif cmd == 'audit':  # ./sb batch audit B: the trusted check after an ingest workflow, in place of agents' reported commit/lint_ok
    ck = {}
    ing = commit_with(f'{B}: ingest'); ck['ingest_commit'] = {'ok': bool(ing), 'commit': ing[0][:12] if ing else None}
    probs, runs, mat = runs_check(B); ck['verifier_runs'] = {'ok': not probs, 'material_lines': len(mat), 'problems': probs}
    mode, merr = binding_mode(B)
    if merr: ck['revision_binding'] = {'ok': False, 'problems': [merr]}
    elif mode == 'snapshot-v1':
        sp, S = snapshot_check(B, runs, mat) if not probs else (['verifier runs unusable'], None)
        if S: sp += validate_runs(runs, mat, S) + merged_check(B, runs, mat, S)
        t = target(B); ck['revision_binding'] = {'ok': not sp, 'snapshot': S, 'target_version': (t or {}).get('version'), 'problems': sp}
    else: ck['revision_binding'] = {'ok': True, 'binding': 'legacy: not checked (known legacy batch, opened before revision binding)'}
    vf = P('review', f'verify-{B}.jsonl'); ok = os.path.exists(vf)
    if ok:
        try: vl = [json.loads(l) for l in open(vf) if l.strip()]; ok = bool(vl) or not mat
        except ValueError: ok = False
    ck['merged_verify_file'] = {'ok': ok}
    fx = commit_with(f'f-{B}:'); ck['fix_commit'] = {'ok': bool(fx), 'commit': fx[0][:12] if fx else None}
    g = sb('fixgap', B)
    try: gj = json.loads(g.stdout.strip().split('\n')[-1])
    except (ValueError, IndexError): gj = {}
    ck['fixgap'] = {'ok': g.returncode == 0 and gj.get('unanswered') == 0, 'unanswered': gj.get('unanswered'), 'unclear_waiting_for_owner': gj.get('unclear_waiting_for_owner')}
    if mode == 'snapshot-v1':
        fc = final_check(B); ck['completion'] = {'ok': fc['confirmed'], **fc}
    else: ck['completion'] = {'ok': True, 'status': 'legacy: final state not verified (batch opened before revision binding)'}
    ck['owner_questions'] = {'ok': True, 'unclear_waiting_for_owner': gj.get('unclear_waiting_for_owner')}  # reported, not a repair
    lint = sb('lint'); ck['lint'] = {'ok': lint.returncode == 0, 'tail': [t for t in lint.stdout.strip().split('\n')[-1:] + lint.stderr.strip().split('\n')[-1:] if t]}
    allok = all(v['ok'] for v in ck.values())
    print(json.dumps({'batch': B, 'ok': allok, 'failed': [k for k, v in ck.items() if not v['ok']], 'checks': ck}))
    sys.exit(0 if allok else 1)
