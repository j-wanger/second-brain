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
from completion import *  # binding mode, pinned targets, repair obligations and the final-state completion check
TRAILER = '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_0132anUgQYP28SY4EPmxDRH5'
# STORE (the store paths batch commits touch) is defined in completion.py; never consumption/agreed.json: only the orchestrator pulls sign-offs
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
def pin_target(B, C, how, why='', name=None, extra=None):
    name = name or B; f = P('review', 'targets', f'{name}.json'); os.makedirs(os.path.dirname(f), exist_ok=True)
    old = target(B, name); hist = (old or {}).get('history', [])
    t = {'batch': B, 'version': (old or {}).get('version', 0) + 1, 'snapshot': C, 'tree': sh('git', 'rev-parse', f'{C}^{{tree}}').stdout.strip(),
         'set_by': how, **(extra or {}), 'history': hist + [{'version': (old or {}).get('version', 0) + 1, 'snapshot': C, 'set_by': how, 'why': why, 'date': TODAY}]}
    json.dump(t, open(f, 'w'), indent=1); open(f, 'a').write('\n')
    return t, commit([f'review/targets/{name}.json'], f'{B}: {"final" if name != B else "review"} target v{t["version"]} = {C[:12]} ({how})')
def pull_answers(d):
    """Owner answers to question cards (Atlas db docs q:<id> in the state collection) become an append-only ledger
    review/owner-answers.jsonl and one owner source per event, sources/owner/<date>-answer-<id>-<event>-<digest>.md (the
    flat owner-source layout every consumer reads). Each pull compares the live answers with the ledger's latest state per
    question and appends only real events: answered, changed (different answer, note or time) or withdrawn. A withdrawal is
    inferred only from an export whose manifest (DIR/export.json) says it is a complete snapshot of the state collection
    with a matching document count; otherwise a missing answer is reported as unconfirmed and the last answer stands.
    The digest covers the whole event and the previous event, so every event has its own immutable source, and replaying
    the same export appends nothing. Option meaning: the card snapshot saved in the answer record when present; else
    today's card label, marked as such (the owner's wording at answer time is unavailable). Never edits signed text."""
    try: qs = {q['id']: q for q in json.load(open(P('review', 'owner-questions.json'))).get('questions', [])}
    except (OSError, ValueError): qs = {}
    files = sorted(glob.glob(os.path.join(d, 'state', '*.json')))
    live = {}
    for f in files:
        if os.path.basename(f).startswith('q:'):
            j = json.load(open(f)); j = j.get('data', j); live[os.path.basename(f)[2:-5]] = j
    try: man = json.load(open(os.path.join(d, 'export.json')))
    except (OSError, ValueError): man = {}
    complete = man.get('complete') is True and man.get('state_documents') == len(files)
    lf = P('review', 'owner-answers.jsonl')
    last = {}
    for l in (open(lf) if os.path.exists(lf) else []):
        if l.strip(): e = json.loads(l); last[e['id']] = e
    events, paths, unconfirmed = [], [], []
    def rec(qid, kind, a):
        q = qs.get(qid); a = a or {}
        snap = a.get('card') if isinstance(a.get('card'), dict) else None
        if snap: opt_label, meaning = snap.get('option'), 'answer record (card as shown when answered)'
        else:
            opt = next((o for o in (q or {}).get('options', []) if o.get('key') == a.get('answer')), None)
            opt_label, meaning = (opt or {}).get('label'), 'current card (wording at answer time unavailable)'
        prev = last.get(qid)
        e = {'id': qid, 'event': kind, 'answer': a.get('answer'), 'option': opt_label if kind != 'withdrawn' else None,
             'option_meaning_from': meaning if kind != 'withdrawn' else None, 'note': a.get('note') or '', 'at': a.get('at'), 'by': a.get('by'),
             'question': (snap or {}).get('question') or (q or {}).get('question'), 'known_question': bool(q),
             'known_option': kind == 'withdrawn' or bool(opt_label), 'prior': (prev or {}).get('digest'), 'pulled': TODAY,
             'export': os.path.relpath(os.path.abspath(d), ROOT), 'export_complete': complete}
        e['digest'] = hashlib.sha256(json.dumps({k: e[k] for k in ('id', 'event', 'answer', 'option', 'note', 'at', 'by', 'prior')}, sort_keys=True).encode()).hexdigest()[:12]
        day = str(e['at'] or TODAY)[:10] if kind != 'withdrawn' else TODAY
        src = f'sources/owner/{day}-answer-{qid}-{kind}-{e["digest"]}.md'
        body = (f"---\ntype: owner-answer\nid: {qid}\nevent: {kind}\nat: {e['at']}\nby: {e['by']}\ndigest: {e['digest']}\nprior: {e['prior']}\npulled: {TODAY}\nexport: {e['export']}\n---\n"
                f"# Owner answer: {qid} ({kind})\n\nQuestion: {e['question'] or '(not in review/owner-questions.json)'}\n\n"
                + (f"Answer: {e['answer']}: {e['option'] or '(key not among the card options)'} (option wording from: {meaning})\n\nNote (verbatim): {e['note'] or '(none)'}\n" if kind != 'withdrawn' else
                   f"The answer recorded earlier ({(prev or {}).get('answer')}, {(prev or {}).get('at')}) is absent from a complete export of the Atlas state, so it was withdrawn there.\n")
                + "\nThis records the owner's answer as a source. It does not by itself change any signed statement or policy.\n")
        if os.path.exists(P(src)) and open(P(src)).read() != body: sys.exit(f'pull: {src} exists with different content; refusing to overwrite an owner source')
        os.makedirs(os.path.dirname(P(src)), exist_ok=True); open(P(src), 'w').write(body)
        e['source'] = src; events.append(e); paths.append(src); last[qid] = e
    for qid, a in sorted(live.items()):
        prev = last.get(qid)
        if not prev or prev['event'] == 'withdrawn': rec(qid, 'answered', a)
        elif (prev.get('answer'), prev.get('note'), prev.get('at')) != (a.get('answer'), (a.get('note') or ''), a.get('at')): rec(qid, 'changed', a)
    for qid, prev in sorted(last.items()):
        if qid in live or prev['event'] == 'withdrawn': continue
        if complete: rec(qid, 'withdrawn', None)
        else: unconfirmed.append(qid)  # not evidence of a withdrawal: the last answer stands
    if events:
        with open(lf, 'a') as fh:
            for e in events: fh.write(json.dumps(e, ensure_ascii=False) + '\n')
        paths.append('review/owner-answers.jsonl')
    return {'events': [(e['id'], e['event'], e['answer']) for e in events], 'paths': paths,
            'absent_unconfirmed': unconfirmed, 'export_complete': complete}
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
    harness = {f: sha(f) for f in ('PROCESS.md', 'EXTRACT.md', 'VERIFY.md', 'FIX.md', 'scripts/lint.py', 'scripts/batch.py', 'scripts/store.py',
                                   'scripts/completion.py', 'scripts/find.py', 'review/workflows/ingest-one.js') if os.path.exists(P(f))}
    m = {'batch': B, 'created': TODAY, 'process': f'PROCESS.md sha256:{harness.get("PROCESS.md")}; EXTRACT.md two-stage',
         'harness': {'mode': os.environ.get('SB_MODE', 'single (review/workflows/ingest-one.js)'), 'model': os.environ.get('SB_MODEL', 'claude-opus-5-5 (inherited)'), 'sha256': harness},
         'selection': os.environ.get('SB_SELECTION') or ('named on the command line' if sys.argv[3:] else 'runs/plan.json entry for this batch'),
         'start_commit': sh('git', 'rev-parse', 'HEAD').stdout.strip(), 'binding': 'snapshot-v1', 'retrieval': 'packets-v1', 'sources': srcs}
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
    # authoritative replacement needs a complete snapshot: DIR/export.json says complete, with document counts that match
    # the files present for both collections; otherwise nothing is changed (a missing approval in a partial export must not
    # remove signed-text protection). See review/atlas-pulls/README.md for how an export is made.
    try: man = json.load(open(os.path.join(d, 'export.json')))
    except (OSError, ValueError): man = None
    ns, npr = len(glob.glob(os.path.join(d, 'state', '*.json'))), len(glob.glob(os.path.join(d, 'proposals', '*.json')))
    why = ('no export manifest DIR/export.json' if man is None else 'the export manifest does not say complete: true' if man.get('complete') is not True else
           f'state count {ns} does not match the manifest ({man.get("state_documents")})' if man.get('state_documents') != ns else
           f'proposals count {npr} does not match the manifest ({man.get("proposals_documents")})' if man.get('proposals_documents') != npr else None)
    if why: print(json.dumps({'ok': False, 'why': why, 'changed': 'nothing'})); sys.exit(f'pull refused: {why}; caches, ledger and owner sources unchanged')
    for f in sorted(glob.glob(os.path.join(d, 'state', '*.json'))):
        j = json.load(open(f)); j = j.get('data', j)
        if j.get('state'): ag[os.path.basename(f)[:-5].replace('~', '/')] = {k: j.get(k) for k in ('at', 'state', 'statement', 'bundle') if k in j or k != 'bundle'}  # a decision's bundle is kept exactly as the Atlas recorded it  # '~' in a db id stands for '/' (decision:<theme>/<n>)
    for f in sorted(glob.glob(os.path.join(d, 'proposals', '*.json'))):
        j = json.load(open(f)); j = j.get('data', j); dec[os.path.basename(f)[:-5]] = j
    if not ag: print(json.dumps({'ok': False, 'why': 'no state documents found'})); sys.exit(1)
    # owned changes (single writer, as in merge): refuse before any write if a file pull may write already has uncommitted
    # changes, so nothing of someone else's is overwritten or committed under this pull; afterwards stage only what it wrote
    may = ['consumption/agreed.json', 'review/proposal-decisions.json', 'log.jsonl', 'INDEX.md', 'MAP.md', 'review/owner-answers.jsonl', 'themes', 'hubs']
    pend = [json.loads(l) for l in open(P('review', 'rewording-proposals.jsonl')) if l.strip()] if os.path.exists(P('review', 'rewording-proposals.jsonl')) else []
    may += [f'concepts/{x["concept"]}.md' for x in pend if x.get('concept')]
    dirty = [l[3:] for l in sh('git', 'status', '--porcelain', '--untracked-files=all', '--', *[m for m in may if os.path.exists(P(m))]).stdout.split('\n') if l.strip()]
    staged = [l for l in sh('git', 'diff', '--cached', '--name-status').stdout.split('\n') if l.strip()]
    if staged: print(json.dumps({'ok': False, 'why': 'changes are already staged; a pull commit would include them', 'staged': staged[:20], 'changed': 'nothing'})); sys.exit('pull refused: unstage or commit these first: ' + ', '.join(staged[:10]))
    if dirty: print(json.dumps({'ok': False, 'why': 'uncommitted changes in files pull may write', 'files': dirty[:20], 'changed': 'nothing'})); sys.exit('pull refused: commit or stash these first: ' + ', '.join(dirty[:10]))
    wrote = ['consumption/agreed.json', 'review/proposal-decisions.json']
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
        open(cf, 'w').write('---' + head + '---' + body); wrote += [os.path.relpath(cf, ROOT), 'log.jsonl']
        with open(P('log.jsonl'), 'a') as fh: fh.write(json.dumps({'batch': 'p', 'source': None, 'concept': pr['concept'], 'action': 'refine', 'why': f"owner accepted rewording proposal {pr['id']} in the Atlas", 'statement_before': pr['before'], 'statement_after': pr['after'], 'store_gap': None}, ensure_ascii=False) + '\n')
        applied.append(pr['id'])
    for k, a in ag.items():
        if k.startswith('hub:') and a.get('state') == 'agreed' and os.path.exists(P('hubs', k[4:] + '.md')):
            hf = P('hubs', k[4:] + '.md'); ht = open(hf).read()
            if 'status: proposed' in ht:
                open(hf, 'w').write(ht.replace('status: proposed', 'status: agreed', 1).rstrip('\n') + f"\n- {TODAY} p: signed off in the Atlas\n"); wrote.append(os.path.relpath(hf, ROOT)); hubs_signed.append(k)
    themes_signed = []
    for tf in glob.glob(P('themes', '*.md')):  # a theme is agreed only while its text is the one the owner signed
        tt = open(tf).read(); body = tt.split('\n---\n', 1)[-1].split('\n## History')[0].strip()
        a = ag.get('theme:' + os.path.basename(tf)[:-3]) or {}
        want = 'agreed' if a.get('state') == 'agreed' and a.get('statement') == body else 'proposed'
        if f'status: {want}' not in tt:
            other = 'proposed' if want == 'agreed' else 'agreed'
            wrote.append(os.path.relpath(tf, ROOT)); open(tf, 'w').write(tt.replace(f'status: {other}', f'status: {want}', 1).rstrip('\n') + f'\n- {TODAY} p: {"signed off in the Atlas" if want == "agreed" else "text changed since sign-off; back to proposed"}\n')
            themes_signed.append((os.path.basename(tf)[:-3], want))
    answers = pull_answers(d)
    sb('index'); lint = sb('lint')
    sh('git', 'add', '-A', '--', *[x for x in dict.fromkeys(wrote + ['INDEX.md', 'MAP.md'] + answers['paths']) if os.path.exists(P(x)) or sh('git', 'ls-files', '--', x).stdout.strip()])
    h = 'nothing to commit'
    if sh('git', 'diff', '--cached', '--quiet', check=False).returncode:
        sh('git', 'commit', '-q', '-m', f'p: sign-offs pulled ({sum(1 for a in ag.values() if a["state"] == "agreed")} agreed); proposals applied: {", ".join(applied) or "none"}' + TRAILER)
        h = sh('git', 'rev-parse', '--short', 'HEAD').stdout.strip()
    print(json.dumps({'ok': lint.returncode == 0, 'agreed': sum(1 for a in ag.values() if a['state'] == 'agreed'), 'applied': applied, 'hubs_signed': hubs_signed, 'themes': themes_signed, 'answers': answers['events'], 'answers_absent_unconfirmed': answers['absent_unconfirmed'], 'export_complete': answers['export_complete'], 'commit': h, 'lint': errs(lint)}))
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
elif cmd == 'retrieval':  # ./sb batch retrieval B: write review/retrieval/B/ packets at the pinned review target (after close)
    t = target(B)
    if not t: sys.exit(f'retrieval: {B} has no pinned review target (run ./sb batch close {B} first)')
    pk, probs = retrieval_packets(B, t['snapshot']); d = P('review', 'retrieval', B); os.makedirs(d, exist_ok=True)
    for name, text in pk.items(): open(os.path.join(d, name), 'w').write(text)
    print(json.dumps({'ok': not probs, 'snapshot': t['snapshot'], 'packets': sorted(pk), 'problems': probs}, indent=1)); sys.exit(1 if probs else 0)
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
    if mode == 'snapshot-v1':  # every content file the batch changed has a required judgment, whatever its action label
        cp = content_coverage(B); ck['content_coverage'] = {'ok': not cp, 'problems': cp}
    if mode == 'snapshot-v1':  # required retrieval evidence (VERIFY.md attachment lens); fail closed on the pinned manifest
        rmode, rerr = retrieval_mode(B)
        if rerr: ck['retrieval'] = {'ok': False, 'problems': [rerr]}
        elif rmode == 'exempt': ck['retrieval'] = {'ok': True, 'status': 'exempt: listed in runs/retrieval-exempt.json'}
        else:
            rp = retrieval_check(B); ck['retrieval'] = {'ok': not rp, 'problems': rp, 'scope': 'find output and candidate text recomputed at the pinned target: material supplied, not proof a verifier read it'}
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
        try: fc = final_check(B)
        except GitError as e: fc = {'status': f'could not be checked: {e}', 'confirmed': False}  # a failed git read is never "no change"
        ck['completion'] = {'ok': fc['confirmed'], **fc}
    else: ck['completion'] = {'ok': True, 'status': 'legacy: final state not verified (batch opened before revision binding)'}
    ck['owner_questions'] = {'ok': True, 'unclear_waiting_for_owner': gj.get('unclear_waiting_for_owner')}  # reported, not a repair
    lint = sb('lint', '--batch', B); ck['lint'] = {'ok': lint.returncode == 0, 'scope': f'lint --batch {B}', 'tail': [t for t in lint.stdout.strip().split('\n')[-1:] + lint.stderr.strip().split('\n')[-1:] if t]}
    allok = all(v['ok'] for v in ck.values())
    if allok and mode == 'snapshot-v1':  # owner answer scope-of-decision-signoff = b: record assessed additions (never a signature)
        try: ck['assessed_additions'] = {'ok': True, **record_assessed(B)}
        except Exception as e: ck['assessed_additions'] = {'ok': False, 'problems': [f'could not compute assessed additions: {e}']}; allok = False
    print(json.dumps({'batch': B, 'ok': allok, 'failed': [k for k, v in ck.items() if not v['ok']], 'checks': ck}))
    sys.exit(0 if allok else 1)
