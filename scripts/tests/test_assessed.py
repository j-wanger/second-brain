# test_assessed.py: completion.record_assessed end to end on a disposable repository (no live sign-off): a decision agreed
# with a real bundle (coverage.make_bundle at that commit), then a batch attaching new evidence under it, pinned review
# target, two verifier runs and merged verdicts. A receipt is recorded only when both runs judged the item to fit the
# decision at the pinned snapshot and the line merged correct; unclear fit, an unclear original, or no valid bundle record
# nothing. Receipts are separate from agreed.json, which is never touched.
#   python3 scripts/tests/test_assessed.py
import os, sys, json, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); SCRIPTS = os.path.dirname(HERE)
ENV = {**os.environ, 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@t', 'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@t'}
res = []
def check(name, cond, got=''): res.append(bool(cond)); print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else f'\n     {got}'))
def git(T, *a): return subprocess.run(['git', *a], cwd=T, capture_output=True, text=True, env=ENV)
def py(T, code): return subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', '-c', f"import sys, json; sys.path.insert(0, 'scripts'); {code}"],
                                     cwd=T, capture_output=True, text=True, env={**ENV, 'SB_ROOT': T})
def w(T, p, s): os.makedirs(os.path.dirname(os.path.join(T, p)), exist_ok=True); open(os.path.join(T, p), 'w').write(s)
def ev(slug, to, b): return f'---\nname: {slug}\nkind: finding\nattached_to:\n  - {{to: {to}, as: evidence+}}\n---\nA finding {slug}.\n\n## Sources\n- sources/web/x.md: one run\n\n## History\n- 2026-12-01 {b}: created\n'
def setup(bundle=True, fit2='fits', merged='correct'):
    T = tempfile.mkdtemp(prefix='sb-assessed-', dir=os.environ.get('TMPDIR'))
    for f in ('completion.py', 'store.py', 'coverage.py', 'decisions.py'): w(T, 'scripts/' + f, open(os.path.join(SCRIPTS, f)).read())
    w(T, 'concepts/idea-a.md', '---\nname: idea a\nkind: principle\nhubs:\n  - {hub: h, role: primary}\n---\nIdea A says.\n\n## History\n- 2026-11-01 b0: created\n')
    w(T, 'evidence/ev-old.md', ev('ev-old', 'idea-a', 'b0'))
    w(T, 'decisions/t/01-q.md', '---\nid: t/1\ntheme: t\nquestion: Q?\nprinciple: Do A.\nstatus: proposed\nideas: [idea-a]\nloose: []\n---\n**Default:** Do A.\n')
    w(T, 'log.jsonl', ''); w(T, 'consumption/agreed.json', '{}')
    git(T, 'init', '-q', '-b', 'main'); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'base')
    ag = {}
    if bundle:
        r = py(T, "import coverage as c; cv = c.Coverage(ag={}); d = cv.decisions['t/1']; b = c.make_bundle(cv, 't/1', '" + 'f' * 40 + "', '2026-12-01'); print(json.dumps({'decision:t/1': {'state': 'agreed', 'statement': d['statement'], 'at': '2026-12-01T00:00:00Z', 'bundle': b}}))")
        ag = json.loads(r.stdout.strip().split('\n')[-1])
    w(T, 'consumption/agreed.json', json.dumps(ag)); git(T, 'add', '-A'); git(T, 'commit', '-qm', 'owner agreed t/1')
    w(T, 'evidence/ev-new.md', ev('ev-new', 'idea-a', 'bX'))
    w(T, 'log.jsonl', json.dumps({'batch': 'bX', 'source': 'sources/web/x.md', 'action': 'attach', 'concept': 'ev-new'}) + '\n')
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bX: ingest'); S = git(T, 'rev-parse', 'HEAD').stdout.strip()
    w(T, 'review/targets/bX.json', json.dumps({'batch': 'bX', 'version': 1, 'snapshot': S}))
    fit = lambda v: {'log_line': 1, 'verdict': 'correct', 'snapshot': S, 'fit': {'decision': 't/1', 'item': 'ev-new', 'verdict': v, 'scope_unchanged': True}}
    w(T, 'review/verify-bX.1.jsonl', json.dumps(fit('fits')) + '\n'); w(T, 'review/verify-bX.2.jsonl', json.dumps(fit(fit2)) + '\n')
    w(T, 'review/verify-bX.jsonl', json.dumps({'log_line': 1, 'verdict': merged}) + '\n')
    git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bX: verdicts')
    return T
def run(T):
    r = py(T, "import completion; print(json.dumps(completion.record_assessed('bX')))")
    try: out = json.loads(r.stdout.strip().split('\n')[-1])
    except (ValueError, IndexError): out = {'_err': r.stderr[-400:]}
    f = os.path.join(T, 'review', 'assessed-additions.jsonl')
    return out, [json.loads(l) for l in open(f)] if os.path.exists(f) else []
T = setup(); before = open(os.path.join(T, 'consumption', 'agreed.json')).read(); out, rows = run(T)
check('both runs fit, line correct: one receipt for ev-new under t/1, bound to the agreement event', len(rows) == 1 and rows[0]['item'] == 'ev-new' and rows[0]['decision'] == 't/1' and rows[0]['bundle_at'] == '2026-12-01T00:00:00Z' and rows[0]['stage'] == 'ingest', out)
check('agreed.json is never touched by a receipt', open(os.path.join(T, 'consumption', 'agreed.json')).read() == before)
st = py(T, "import coverage as c; print(json.dumps(c.Coverage().of('ev-new')))"); st = json.loads(st.stdout.strip().split('\n')[-1])
check('with the receipt, ev-new reads assessed_since_agreed (not agreed)', st.get('effective') == 'assessed_since_agreed' and st.get('assessed_by') == 'bX', st)
out2, rows2 = run(T)
check('running it again records nothing new', len(rows2) == 1, out2)
shutil.rmtree(T, ignore_errors=True)
T = setup(fit2='unclear'); out, rows = run(T)
check('one run unclear on fit: no receipt', rows == [] and out.get('note') == 'none qualified', out); shutil.rmtree(T, ignore_errors=True)
T = setup(merged='unclear'); out, rows = run(T)
check('the original line merged unclear: no receipt, and the item is listed as blocked', rows == [] and out.get('blocked_unclear') == ['ev-new'], out); shutil.rmtree(T, ignore_errors=True)
T = setup(bundle=False); out, rows = run(T)
check('no agreed decision with a valid bundle (the live state): nothing materialized, nothing recorded', rows == [] and 'no agreed decision with a valid bundle' in out.get('note', ''), out); shutil.rmtree(T, ignore_errors=True)
T = setup()
open(os.path.join(T, 'log.jsonl'), 'w').write(json.dumps({'batch': 'bX', 'source': 'sources/web/x.md', 'action': 'merge', 'concept': 'ev-new'}) + '\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bX: ingest (merge)'); S2 = git(T, 'rev-parse', 'HEAD').stdout.strip()
open(os.path.join(T, 'review', 'targets', 'bX.json'), 'w').write(json.dumps({'batch': 'bX', 'version': 2, 'snapshot': S2}))
for k in (1, 2):
    f = os.path.join(T, 'review', f'verify-bX.{k}.jsonl'); r0 = json.loads(open(f).read()); r0['snapshot'] = S2; open(f, 'w').write(json.dumps(r0) + '\n')
out, rows = run(T)
check('a merge line is a candidate too (every material action), judged and recorded the same way', len(rows) == 1 and rows[0]['item'] == 'ev-new', out)
shutil.rmtree(T, ignore_errors=True)
T = setup()
open(os.path.join(T, 'log.jsonl'), 'a').write(json.dumps({'batch': 'bX', 'source': 'sources/web/x.md', 'action': 'refine', 'concept': 'no-such-item'}) + '\n')
git(T, 'add', '-A'); git(T, 'commit', '-qm', 'bX: extra line'); S3 = git(T, 'rev-parse', 'HEAD').stdout.strip()
open(os.path.join(T, 'review', 'targets', 'bX.json'), 'w').write(json.dumps({'batch': 'bX', 'version': 2, 'snapshot': S3}))
out, rows = run(T)
check('a material line whose item cannot be identified is reported, not promoted', out.get('unidentified_lines') == [2], out)
shutil.rmtree(T, ignore_errors=True)
print(f'{sum(res)}/{len(res)} cases pass'); sys.exit(0 if all(res) else 1)
