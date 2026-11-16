# batch.py: the clerk steps of a batch, as code.
#   ./sb batch open  B [src ...]        (sources default to runs/plan.json) write runs/B.json (sources, process sha, start commit) and commit it
#   ./sb batch close B "report"        regenerate INDEX, lint --batch B, record the outcome, commit the batch
#   ./sb batch fix   B "report"        regenerate INDEX, lint, commit the verifier fixes (batch f-B) and review/verify-B.jsonl
# Commits only the store paths and this batch's extraction folder, so parallel extractors are not swept in.
import sys, os, json, subprocess, hashlib
sys.path.insert(0, os.path.dirname(__file__)); from store import *
TRAILER = '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_0132anUgQYP28SY4EPmxDRH5'
STORE = ['concepts', 'evidence', 'hubs', 'consumption', 'log.jsonl', 'INDEX.md']
def sh(*a, check=True):
    r = subprocess.run(a, cwd=ROOT, capture_output=True, text=True)
    if check and r.returncode: sys.exit(f'{" ".join(a)} failed: {r.stdout}{r.stderr}')
    return r
def sb(*a): return subprocess.run(['./sb', *a], cwd=ROOT, capture_output=True, text=True)
def commit(paths, msg):
    sh('git', 'add', '-A', '--', *[p for p in paths if os.path.exists(P(p)) or p in STORE])
    if sh('git', 'diff', '--cached', '--quiet', check=False).returncode == 0: return 'nothing to commit'
    sh('git', 'commit', '-q', '-m', msg + TRAILER)
    return sh('git', 'rev-parse', '--short', 'HEAD').stdout.strip()
cmd, B = sys.argv[1], sys.argv[2]
mp = P('runs', f'{B}.json')
if cmd == 'open':
    srcs = sys.argv[3:] or next(b['sources'] for b in json.load(open(P('runs', 'plan.json'))) if b['id'] == B)
    missing = [s for s in srcs if note_text(s) is None]
    if missing: sys.exit(f'sources not found: {missing}')
    sha = hashlib.sha256(open(P('PROCESS.md'), 'rb').read()).hexdigest()[:12]
    m = {'batch': B, 'created': '2026-11-16', 'process': f'PROCESS.md sha256:{sha}; EXTRACT.md two-stage',
         'selection': 'remaining coverage.jsonl notes, verdict not skip, ordered by relevance then verdict',
         'start_commit': sh('git', 'rev-parse', 'HEAD').stdout.strip(), 'sources': srcs}
    json.dump(m, open(mp, 'w'), indent=1); open(mp, 'a').write('\n')
    print(B, 'opened at', commit([f'runs/{B}.json'], f'{B}: preregister {len(srcs)} sources'))
elif cmd == 'close':
    sb('index'); lint = sb('lint', '--batch', B)
    m = json.load(open(mp));     m['outcome'] = {'status': 'complete' if lint.returncode == 0 else 'lint errors', 'lint_tail': lint.stdout.strip().split('\n')[-1],
                    'agent_report': ' '.join(sys.argv[3:])[:1500]}
    json.dump(m, open(mp, 'w'), indent=1); open(mp, 'a').write('\n')
    h = commit(STORE + [f'runs/{B}.json', f'extract/{B}'], f'{B}: ingest {len(m["sources"])} sources')
    print(json.dumps({'commit': h, 'lint_ok': lint.returncode == 0, 'lint': [l for l in lint.stdout.split('\n') if l.startswith('ERROR')][:20] + lint.stdout.strip().split('\n')[-1:]}))
elif cmd == 'fix':
    sb('index'); lint = sb('lint')
    h = commit(STORE + [f'review/verify-{B}.jsonl'], f'f-{B}: verifier {B} fixes\n\n' + ' '.join(sys.argv[3:])[:1500])
    print(json.dumps({'commit': h, 'lint_ok': lint.returncode == 0, 'lint': [l for l in lint.stdout.split('\n') if l.startswith('ERROR')][:20] + lint.stdout.strip().split('\n')[-1:]}))
# --- parallel lanes (git worktrees under ../second-brain-lanes/<name>, branch lane-<name>)
#   ./sb batch lane NAME [B]      create the worktree from main HEAD; with B, also preregister B inside it
#   ./sb batch merge NAME ...     merge lane branches into main (union merge for store text), commit extracts
#                                 and verifier files, regenerate INDEX, lint; remove merged worktrees
elif cmd == 'commit':
    lint = sb('lint')
    h = commit(STORE + ['review'], ' '.join(sys.argv[2:])[:1500] or 'store commit')
    print(json.dumps({'commit': h, 'lint_ok': lint.returncode == 0, 'lint': [l for l in lint.stdout.split('\n') if l.startswith('ERROR')][:30] + lint.stdout.strip().split('\n')[-1:]}))
elif cmd == 'lane':
    name = B; wt = os.path.join(os.path.dirname(ROOT), 'second-brain-lanes', name)
    if os.path.exists(wt): sh('git', 'worktree', 'remove', '--force', wt, check=False)
    sh('git', 'worktree', 'prune'); os.makedirs(os.path.dirname(wt), exist_ok=True)
    sh('git', 'worktree', 'add', '-q', '-B', f'lane-{name}', wt, 'HEAD')
    out = {'worktree': wt, 'base': sh('git', 'rev-parse', '--short', 'HEAD').stdout.strip()}
    if len(sys.argv) > 3:
        r = subprocess.run(['./sb', 'batch', 'open', sys.argv[3]], cwd=wt, capture_output=True, text=True)
        out['open'] = (r.stdout + r.stderr).strip(); out['ok'] = r.returncode == 0
    print(json.dumps(out))
elif cmd == 'merge':
    names = sys.argv[2:]; merged, failed = [], []
    touched = {}
    for n in names:
        mb = sh('git', 'merge-base', 'HEAD', f'lane-{n}').stdout.strip()
        for l in sh('git', 'diff', '--name-status', mb, f'lane-{n}', '--', 'concepts', 'evidence', 'hubs').stdout.split('\n'):
            if l.strip(): st, f = l.split('\t', 1)[0], l.split('\t')[-1]; touched.setdefault(f, []).append(f'{n}:{st[0]}')
    overlap = {f: v for f, v in touched.items() if len(v) > 1}
    for n in names:
        r = sh('git', 'merge', '--no-ff', '-q', '-m', f'merge lane {n}' + TRAILER, f'lane-{n}', check=False)
        if r.returncode: sh('git', 'merge', '--abort', check=False); failed.append({'lane': n, 'why': (r.stdout + r.stderr)[-600:]})
        else: merged.append(n)
    sb('index'); lint = sb('lint')
    extra = [f'extract/{n}' for n in merged] + ['review']
    h = commit(STORE + extra, 'round: merged ' + ', '.join(merged) + '; INDEX regenerated')
    for n in merged:
        wt = os.path.join(os.path.dirname(ROOT), 'second-brain-lanes', n)
        sh('git', 'worktree', 'remove', '--force', wt, check=False); sh('git', 'branch', '-D', f'lane-{n}', check=False)
    print(json.dumps({'merged': merged, 'failed': failed, 'commit': h, 'overlap': overlap, 'lint_ok': lint.returncode == 0,
                      'lint': [l for l in lint.stdout.split('\n') if l.startswith('ERROR')][:30] + lint.stdout.strip().split('\n')[-1:]}))
