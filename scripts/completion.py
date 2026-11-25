# completion.py: the trusted completion state of a batch, shared by `./sb batch` (vmerge, fix, audit) and the Atlas build.
# Revision binding mode, pinned review and final targets, the repair obligations (recomputed, never self-reported) and the
# final-state check. Read-only with one exception: record_assessed, run by `./sb batch audit` only after every check passes,
# appends receipts to review/assessed-additions.jsonl (never agreed.json or any owner record). Nothing here writes the store.
import re, os, json, subprocess, glob, datetime, tempfile, shutil
from store import *
class GitError(Exception): pass
def sh(*a, check=True):  # fail closed: a failed command raises (empty output on failure never reads as "nothing changed")
    r = subprocess.run(a, cwd=ROOT, capture_output=True, text=True)
    if check and r.returncode: raise GitError(f'{" ".join(a[:4])} failed: {(r.stderr or r.stdout).strip()[:300]}')
    return r
STORE = ['concepts', 'evidence', 'hubs', 'consumption/projects', 'log.jsonl', 'INDEX.md', 'MAP.md', 'review/rewording-proposals.jsonl']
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
def judged_paths(B):
    """Every file an original merged verdict was bound to, whatever its verdict (correct ones included)."""
    try: rows = [json.loads(l) for l in open(P('review', f'verify-{B}.jsonl')) if l.strip()]
    except (OSError, ValueError): return None
    return sorted({(v.get('judged') or {}).get('file') for v in rows if (v.get('judged') or {}).get('file')})
def material_paths(B, S):
    """Content paths the batch's review covered at S: every item path its material log lines resolve to (an attach line naming
    the parent idea resolves to the evidence it created) and every concepts/ or evidence/ file changed from the manifest's
    start commit to S. None when it cannot be computed (fail closed)."""
    import tempfile, shutil
    snap = tempfile.mkdtemp(prefix=f'sb-foot-{S[:8]}-', dir=os.environ.get('TMPDIR'))
    try:
        if not materialize(S, snap): return None
        paths = {it for _, _, its in retrieval_items(B, snap, MATERIAL) for it in its}
        try: start = json.load(open(os.path.join(snap, 'runs', f'{B}.json'))).get('start_commit')
        except (OSError, ValueError): start = None
    finally: shutil.rmtree(snap, ignore_errors=True)
    if not (start and re.fullmatch(r'[0-9a-f]{40}', start)) or sh('git', 'merge-base', '--is-ancestor', start, S, check=False).returncode != 0:
        return None  # an incomplete footprint is never accepted (batch_status for the Atlas has no content_coverage check)
    paths |= {l.split('\t')[-1] for l in sh('git', 'diff', '--name-status', '--no-renames', start, S, '--', 'concepts', 'evidence').stdout.split('\n') if l.strip()}
    return sorted(paths)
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
    # original judgments left unclear are not repairs and never become confirmed-correct work by a repair or a no-op
    try: res['unresolved_original'] = [f'line-{v.get("log_line")}' if v.get('log_line') is not None else v.get('action') for v in
                                       (json.loads(l) for l in open(P('review', f'verify-{B}.jsonl')) if l.strip()) if v.get('verdict') == 'unclear']
    except (OSError, ValueError): res['unresolved_original'] = None
    # freshness footprint: every originally judged file (correct ones too) and every repair path; later bytes, committed or
    # not, are unreviewed and cannot inherit the verified status (their state at S and F stays on record)
    jp = judged_paths(B) or []
    mp = material_paths(B, it['snapshot'])  # the material items themselves (an attach judged by its parent covers its evidence)
    if mp is None: return {**res, 'status': 'the review footprint at the review target could not be computed', 'confirmed': False}
    foot = sorted(set(jp) | set(mp) | set(obligation_paths(obs))); res['footprint'] = len(foot)
    stale = fresh(F, foot)
    if stale: return {**res, 'status': 'stale: files changed after the final verification', 'stale_files': stale[:20], 'confirmed': False}
    note = f'; {len(res["unresolved_original"])} original judgment(s) still unclear (not confirmed correct)' if res.get('unresolved_original') else ''
    if not obs: return {**res, 'status': 'repairs confirmed: none were needed (no wrong or missed findings, no content change)' + note, 'confirmed': True}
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
    bad = [v['obligation'] for v in rows if v['verdict'] == 'not_resolved']; unc = [v['obligation'] for v in rows if v['verdict'] == 'unclear']
    if bad: return {**res, 'status': 'final verification failed: repairs not resolved', 'not_resolved': bad, 'unclear': unc, 'confirmed': False}
    if unc: return {**res, 'status': 'not confirmed: final verifier could not settle some repairs (a person must)', 'unclear': unc, 'confirmed': False}
    note = f'; {len(res["unresolved_original"])} original judgment(s) still unclear (not confirmed correct)' if res.get('unresolved_original') else ''
    return {**res, 'status': 'repairs confirmed: every repair judged resolved at the final target' + note, 'confirmed': True}
MATERIAL = ('new', 'refine', 'partial', 'attach', 'merge')  # log actions a verifier must judge
VERDICTS = {'correct', 'wrong', 'unclear', 'accept', 'reject'}  # VERIFY.md: line verdicts, and accept/reject/unclear for hub proposals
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
def batch_status(B):
    """The trusted completion status of batch B for display (the Atlas): every check of `./sb batch audit` that reads
    the recorded inputs (binding mode, both verifier runs, the pinned target, each original judgment, the merged file,
    the final state and its freshness), not lint or fixgap, which run only in the audit. Never raises: a failed git
    command or unreadable input makes the status unconfirmed. Returns {'scope', 'mode', 'confirmed', 'status', ...}."""
    scope = 'binding, verifier runs, merged verdicts, final state and freshness (lint, fixgap and retrieval packets: run only by ./sb batch audit, not at build)'
    try:
        mode, merr = binding_mode(B)
        if merr: return {'scope': scope, 'mode': None, 'confirmed': False, 'status': merr}
        if mode != 'snapshot-v1': return {'scope': scope, 'mode': 'legacy', 'confirmed': False, 'status': 'legacy: final state not verified'}
        probs, runs, mat = runs_check(B)
        if not probs:
            sp, S = snapshot_check(B, runs, mat); probs += sp
            if S: probs += validate_runs(runs, mat, S) + merged_check(B, runs, mat, S)
        if probs: return {'scope': scope, 'mode': mode, 'confirmed': False, 'status': 'verification records do not pass', 'problems': probs[:10]}
        fc = final_check(B)
        return {'scope': scope, 'mode': mode, **fc}
    except (GitError, OSError, ValueError, KeyError) as e:
        return {'scope': scope, 'mode': None, 'confirmed': False, 'status': f'could not be checked: {e}'[:300]}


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


# --- retrieval packets (VERIFY.md attachment and duplicate lens). For each new, refine, partial or attach line of B at
# the pinned review target S: the item(s) the line created or changed, the actual `./sb find` output on each item's
# statement (S's own find.py, run on a blob-exact copy of S), and the full text at S of every candidate it lists.
# Written by `./sb batch retrieval B` to review/retrieval/B/; the audit recomputes every packet at S and compares.
# A packet records what retrieval returned and what material was supplied; it does not prove a verifier read it.
RET_ACTIONS = ('new', 'refine', 'partial', 'attach')

def retrieval_mode(B):
    """('packets-v1' | 'exempt', None) or (None, why), from the manifest runs/B.json AT THE PINNED REVIEW TARGET. A
    snapshot-v1 batch must declare retrieval packets-v1 there, or be listed in runs/retrieval-exempt.json; anything else
    (missing, misspelt, unknown version) fails closed."""
    try: ex = set(json.load(open(P('runs', 'retrieval-exempt.json'))))
    except (OSError, ValueError): ex = set()
    if B in ex: return 'exempt', None
    t = target(B)
    if not t: return None, 'no pinned review target'
    raw = sh('git', 'show', f'{t["snapshot"]}:runs/{B}.json', check=False)
    try: m = json.loads(raw.stdout) if raw.returncode == 0 else None
    except ValueError: m = None
    if not isinstance(m, dict): return None, f'no readable runs/{B}.json at the pinned target'
    if m.get('retrieval') == 'packets-v1': return 'packets-v1', None
    return None, f'runs/{B}.json at the pinned target declares retrieval {m.get("retrieval")!r}; a snapshot-v1 batch needs packets-v1 (or an entry in runs/retrieval-exempt.json)'

def _rows(path):
    out = []
    for n, l in enumerate(open(path), 1):
        if not l.strip(): continue
        try: r = json.loads(l)
        except ValueError: continue
        if isinstance(r, dict): out.append((n, r))
    return out

def _fm(path):
    import yaml
    parts = open(path).read().split('---', 2)
    if len(parts) < 3: return {}, ''
    try: fm = yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError: fm = {}
    return (fm if isinstance(fm, dict) else {}), parts[2]

def retrieval_items(B, snap, actions=RET_ACTIONS):
    """[(log line number at S, row, [item paths])] for B's lines that need retrieval evidence. An attach line names either
    the evidence item (concept = evidence slug) or the idea it was attached to (concept = idea slug: the items are the
    evidence files at S attached to that idea whose History records batch B and whose Sources cite the line's source)."""
    out = []
    for n, r in _rows(os.path.join(snap, 'log.jsonl')):
        if r.get('batch') != B or r.get('action') not in actions or not r.get('concept'): continue
        c = r['concept']; items = []
        if r['action'] == 'attach' and not os.path.exists(os.path.join(snap, 'evidence', c + '.md')):
            for f in sorted(glob.glob(os.path.join(snap, 'evidence', '*.md'))):
                fm, body = _fm(f)
                if any(isinstance(a, dict) and a.get('to') == c for a in fm.get('attached_to') or []) \
                   and re.search(rf'^- \S+ {re.escape(B)}: ', body, re.M) and r.get('source') and r['source'] in body:
                    items.append(os.path.relpath(f, snap))
        else:
            for k in ('concepts', 'evidence'):
                if os.path.exists(os.path.join(snap, k, c + '.md')): items.append(f'{k}/{c}.md')
        out.append((n, r, items))
    return out

def _statement(path):
    return _fm(path)[1].strip().split('\n## ')[0].strip()

def retrieval_packets(B, S):
    """({name: text} for every packet B needs at S, [problems]); a line with no identifiable item is a problem."""
    import tempfile, shutil
    snap = tempfile.mkdtemp(prefix=f'sb-snap-{S[:8]}-', dir=os.environ.get('TMPDIR')); packets, probs = {}, []
    try:
        if not materialize(S, snap): raise GitError(f'could not materialize {S[:12]}')
        for n, r, items in retrieval_items(B, snap):
            if not items: probs.append(f'log line {n} ({r["action"]} {r["concept"]}): no item it created or changed was found at {S[:12]}'); continue
            for it in items:
                q = _statement(os.path.join(snap, it))
                fo = subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', os.path.join(snap, 'scripts', 'find.py'), q, '-n', '8'],
                                    cwd=snap, capture_output=True, text=True, env={**os.environ, 'SB_ROOT': snap})
                if fo.returncode: probs.append(f'log line {n}: find failed on {it}'); continue
                texts = []
                for c in dict.fromkeys(re.findall(r'^\s*[\d.]+ ([a-z0-9-]+)', fo.stdout, re.M)):
                    for k in ('concepts', 'evidence'):
                        p = os.path.join(snap, k, c + '.md')
                        if os.path.exists(p): texts.append(f'### {k}/{c}.md\n' + open(p).read().split('\n## History')[0].rstrip()); break
                packets[f'L{n}-{os.path.basename(it)[:-3]}.txt'] = (
                    f'# retrieval packet: batch {B}, log line {n} ({r["action"]} {r["concept"]}), item {it}\n# snapshot {S}\n'
                    f'# ./sb find "<item statement>" -n 8, with scripts/find.py at the snapshot. Material supplied to verifiers; not proof they read it.\n'
                    f'# query: {q}\n\n## find output\n{fo.stdout.rstrip()}\n\n## candidate text at the snapshot ({len(texts)})\n' + '\n\n'.join(texts) + '\n')
    finally: shutil.rmtree(snap, ignore_errors=True)
    return packets, probs

def content_coverage(B):
    """Problems, [] when every concepts/ or evidence/ file that differs between the manifest's start commit and the pinned
    review target (created, changed or removed) is judged by a material log line of B, whatever action label the agent used.
    A line covers only the exact item paths retrieval_items resolves for it at the target; a path absent at the target is
    covered only by a logged merge of that slug whose file existed at the start. start_commit must be an ancestor of the
    target. Git failures are reported as problems, never raised."""
    t = target(B)
    if not t: return ['no pinned review target']
    S = t['snapshot']
    try:
        raw = sh('git', 'show', f'{S}:runs/{B}.json', check=False)
        try: start = json.loads(raw.stdout).get('start_commit') if raw.returncode == 0 else None
        except ValueError: start = None
        if not start or not re.fullmatch(r'[0-9a-f]{40}', start): return [f'runs/{B}.json at the pinned target has no start_commit']
        if sh('git', 'merge-base', '--is-ancestor', start, S, check=False).returncode != 0:
            return [f'start_commit {start[:12]} is not an ancestor of the review target {S[:12]}']
        changed = [l.split('\t')[-1] for l in sh('git', 'diff', '--name-status', '--no-renames', start, S, '--', 'concepts', 'evidence').stdout.split('\n') if l.strip()]
        if not changed: return []
        import tempfile, shutil
        snap = tempfile.mkdtemp(prefix=f'sb-cov-{S[:8]}-', dir=os.environ.get('TMPDIR'))
        try:
            if not materialize(S, snap): return [f'could not materialize {S[:12]}']
            found = retrieval_items(B, snap, MATERIAL)
        finally: shutil.rmtree(snap, ignore_errors=True)
        judged, amb = set(), []
        for n, r, its in found:  # a non-attach line names one slug: it covers that one file; a slug present as both kinds is ambiguous and covers neither
            if r.get('action') != 'attach' and len(its) > 1: amb.append(f'log line {n} ({r["action"]} {r["concept"]}) resolves to more than one file ({", ".join(its)}); it covers none of them'); continue
            judged.update(its)
        at = lambda c, p: sh('git', 'cat-file', '-e', f'{c}:{p}', check=False).returncode == 0
        for _, r, _ in found:
            if r.get('action') != 'merge': continue
            for k in ('concepts', 'evidence'):
                p = f'{k}/{r["concept"]}.md'
                if at(start, p) and not at(S, p): judged.add(p)
        miss = [f'{p} changed between the start commit and the review target but no material log line of {B} judges it' for p in changed if p not in judged]
        return miss + (amb if miss else [])
    except GitError as e: return [f'content coverage could not be computed: {e}']


def retrieval_check(B):
    """Recompute B's packets at the pinned review target and compare with review/retrieval/B/ byte for byte."""
    t = target(B)
    if not t: return ['no pinned review target']
    try: want, probs = retrieval_packets(B, t['snapshot'])
    except GitError as e: return [str(e)]
    d = P('review', 'retrieval', B)
    for name, text in want.items():
        f = os.path.join(d, name)
        if not os.path.exists(f): probs.append(f'missing packet {name}')
        elif open(f).read() != text: probs.append(f'packet {name} differs from find at the pinned target')
    return probs


def record_assessed(B):
    """After a fully passing audit of snapshot-v1 batch B: append to review/assessed-additions.jsonl a receipt for each item
    added or changed since an agreed decision's bundle that the verifiers judged to fit that decision, at exactly the item
    revision, home decision, decision revision and placement they saw (coverage.receipts_for). Candidates: items B's log
    lines created or changed (judged by both ingest runs at the review target) and items in the repair's change:<path>
    obligations (judged by the final-state verifier at the final target). An item an original judgment left unclear is
    never promoted. With no agreed decision holding a valid bundle (the live state today), nothing is materialized."""
    import coverage as cvm
    cov = cvm.Coverage()
    if not cvm.any_valid_bundle(cov): return {'recorded': [], 'note': 'no agreed decision with a valid bundle: no additions to assess'}
    S = target(B)['snapshot']; ft = target(B, f'{B}.final'); F = (ft or {}).get('snapshot')
    snap = tempfile.mkdtemp(prefix=f'sb-assess-{S[:8]}-', dir=os.environ.get('TMPDIR'))
    try:
        if not materialize(S, snap): raise GitError(f'could not materialize {S[:12]}')
        found = retrieval_items(B, snap, MATERIAL)  # every material action (new, refine, partial, attach, merge)
        lines = [(n, os.path.basename(it)[:-3]) for n, r, its in found for it in its]
        unidentified = [n for n, r, its in found if not its]  # reported, never promoted
    finally: shutil.rmtree(snap, ignore_errors=True)
    rows = lambda f: [json.loads(l) for l in open(f) if l.strip()] if os.path.exists(f) else []
    merged = {v.get('log_line'): v.get('verdict') for v in rows(P('review', f'verify-{B}.jsonl'))}
    blocked = {s for n, s in lines if merged.get(n) != 'correct' and merged.get(n) != 'wrong'}  # unclear or unjudged originals
    changes = [(o['id'], re.fullmatch(r'change:(?:concepts|evidence)/([a-z0-9-]+)\.md', o['id']).group(1)) for o in (ft or {}).get('obligations') or []
               if isinstance(o, dict) and re.fullmatch(r'change:(?:concepts|evidence)/([a-z0-9-]+)\.md', str(o.get('id')))]
    touched = [('ingest', n, s) for n, s in lines] + [('final', k, s) for k, s in changes]
    def judged_at(C, slugs):  # what a judge at commit C saw for each item: rev, home decision, decision rev, placement
        d = tempfile.mkdtemp(prefix=f'sb-judged-{C[:8]}-', dir=os.environ.get('TMPDIR'))
        try:
            if not materialize(C, d): raise GitError(f'could not materialize {C[:12]}')
            r = subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'coverage.py'), '--judged', *slugs],
                               cwd=d, capture_output=True, text=True, env={**os.environ, 'SB_ROOT': d})
            if r.returncode: raise GitError(f'coverage --judged failed at {C[:12]}: {r.stderr[-300:]}')
            return json.loads(r.stdout.strip().split('\n')[-1])
        finally: shutil.rmtree(d, ignore_errors=True)
    sets = {'ingest': {'snapshot': S, 'judged': judged_at(S, sorted({s for _, s in lines})), 'min_runs': 2,
                       'runs': {k: [{**r, 'key': r.get('log_line')} for r in rows(P('review', f'verify-{B}.{k}.jsonl'))] for k in (1, 2)},
                       'key_ok': {n: merged.get(n) == 'correct' for n, _ in lines}}}
    if F and changes:
        fin = [{**r, 'key': r.get('obligation')} for r in rows(P('review', f'verify-{B}.final.jsonl'))]
        sets['final'] = {'snapshot': F, 'judged': judged_at(F, sorted({s for _, s in changes})), 'min_runs': 1, 'runs': {'final': fin},
                         'key_ok': {k: any(r['key'] == k and r.get('verdict') == 'resolved' and r.get('snapshot') == F for r in fin) for k, _ in changes}}
    got = cvm.receipts_for(cov, B, touched, sets, sh('git', 'rev-parse', 'HEAD').stdout.strip(),
                           datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), blocked)
    f = P('review', 'assessed-additions.jsonl')
    key = lambda r: json.dumps({k: v for k, v in r.items() if k not in ('audit_commit', 'audit_at')}, sort_keys=True)
    seen = {key(x) for x in rows(f)}; new = [r for r in got if key(r) not in seen]
    if new:
        with open(f, 'a') as fh:
            for r in new: fh.write(json.dumps(r) + '\n')
    return {'candidates': len(touched), 'blocked_unclear': sorted(blocked), 'unidentified_lines': unidentified, 'recorded': [(r['decision'], r['item'], r['stage']) for r in new],
            'note': 'receipts are not owner signatures; commit review/assessed-additions.jsonl with the batch record' if new else 'none qualified'}
