# lint_selftest.py: lint's own test set (feature store-lint, idea tests-own-their-data).
#   ./sb lint_selftest            run every case on a fresh shallow clone of HEAD; exit 1 if any case fails
# Each case changes the clone, runs this checkout's lint on it, and checks the result:
#   bad  cases: the change breaks a rule, so lint must print an ERROR containing the expected text (catches it);
#   good cases: the change is a legitimate edit an agent makes, so lint must print no ERROR (no false alarm).
# check-content-rules showed a rule can ship catching nothing real; a new rule gets a bad case and must keep every
# good case passing before it is enforced.
import sys, os, re, json, subprocess, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)
T = tempfile.mkdtemp(prefix='sb-selftest-', dir=os.environ.get('TMPDIR'))
def sh(*a, **k): return subprocess.run(a, capture_output=True, text=True, **k)
sh('git', 'clone', '-q', '--depth', '1', 'file://' + SRC, T)
def lint(*extra):
    r = sh('uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', os.path.join(HERE, 'lint.py'), *extra, cwd=T, env={**os.environ, 'SB_ROOT': T})
    return [l for l in r.stdout.split('\n') if l.startswith('ERROR')], r
def F(p): return os.path.join(T, p)
def edit(p, a, b, count=1):
    t = open(F(p)).read(); assert a in t, (p, a[:60]); open(F(p), 'w').write(t.replace(a, b, count))
def append(p, s): open(F(p), 'a').write(s)
def logline(**x): append('log.jsonl', json.dumps(x) + '\n')
AG = json.load(open(F('consumption/agreed.json')))
SIGNED = next(k for k, v in sorted(AG.items()) if v.get('state') == 'agreed' and os.path.exists(F(f'concepts/{k}.md')))
UNSIGNED = next(f[:-3] for f in sorted(os.listdir(F('concepts'))) if f.endswith('.md') and f[:-3] not in AG
                and 'parent: null' in open(F('concepts/' + f)).read()
                and not re.search(r'(?m)^status: (dropped|demoted|merged|superseded)', open(F('concepts/' + f)).read()))
def stmt(p):
    t = open(F(p)).read(); body = t.split('\n---\n', 1)[1].lstrip('\n'); return body.split('\n\n')[0].strip()
EV = 'evidence/planted-sources-reached-16-of-21.md'  # has History lines and one Sources line
Q = dict(source='sources/runs/run-lanes-throughput.md', quote='Serial: 16 batches, 447 active minutes')
def fm_set(p, key, val):
    t = open(F(p)).read(); t = re.sub(rf'(?m)^{key}:.*$', f'{key}: {val}', t, count=1); open(F(p), 'w').write(t)

def synthetic_idea(slug, sources):
    # the test's own fixture (tests-own-their-data): a new unsigned idea citing exactly these sources, so a live idea
    # gaining or losing sources cannot change what the A3 cases test
    impl = ''.join(f'- {src}: selftest line describing what this source reports about the selftest idea (unmeasured)\n' for src in sources)
    open(F(f'concepts/{slug}.md'), 'w').write(
        '---\nname: Selftest idea\naliases: []\nkind: pattern\nparent: null\ntheme: harness-engineering\nhubs:\n'
        '  - {hub: missing-information, role: primary}\nrelations: []\n---\n'
        'A selftest idea states one claim in plain words so the admission rule has something to count.\n\n'
        f'## Implementations\n{impl}\n## History\n- 2026-11-24 b999: created by lint_selftest\n')

def add_avoid():
    # the unsigned idea closest to the cap gets a 38-word case-to-avoid line: under the old rule it would go over 250
    sys.path.insert(0, HERE); import importlib, store; os.environ['SB_ROOT'] = T; importlib.reload(store)
    best = max((d for s, d in store.ideas().items() if d.live and s not in AG and d.body_words <= 250 and d.lines('Implementations')), key=lambda d: d.body_words)
    rel = os.path.relpath(best.path, T) if os.path.isabs(best.path) else best.path
    line = best.lines('Implementations')[-1]
    edit(rel, line + '\n', line + '\n- sources/runs/run-lanes-throughput.md: ' + ' '.join(['word'] * 33) + ' (the case to avoid)\n')

BAD = [
    ('evidence statement over 40 words', 'cap 40', lambda: edit(EV, stmt(EV), stmt(EV) + ' ' + ' '.join(['more'] * 30))),
    ('evidence kind not finding or technique', 'kind must be finding or technique', lambda: edit(EV, 'kind: finding', 'kind: insight')),
    ('evidence attached to a missing idea', 'no-such-idea', lambda: edit(EV, 'to: planted-ground-truth', 'to: no-such-idea')),
    ('evidence with no source line', 'no source line', lambda: edit(EV, '- sources/runs/run-planted-batch-b51.md:', 'note:')),
    ('project name in the brain layer', 'project or person name', lambda: edit(EV, stmt(EV), stmt(EV).replace('ingest', 'nana-pi ingest', 1))),
    ('idea with no primary hub', 'role: primary', lambda: edit(f'concepts/{UNSIGNED}.md', 'role: primary', 'role: also')),
    ('signed-off statement changed', 'signed-off statement changed', lambda: edit(f'concepts/{SIGNED}.md', stmt(f'concepts/{SIGNED}.md'), stmt(f'concepts/{SIGNED}.md') + ' Always.')),
    ('merge conflict markers', 'conflict markers', lambda: append(f'concepts/{UNSIGNED}.md', '<<<<<<< HEAD\nx\n=======\ny\n>>>>>>> lane\n')),
    ('parent cycle', 'parent cycle', lambda: (fm_set(f'concepts/{UNSIGNED}.md', 'parent', SIGNED), fm_set(f'concepts/{SIGNED}.md', 'parent', UNSIGNED))),
    ('log line edited (append only)', 'append only', lambda: edit('log.jsonl', '"why": "', '"why": "edited: ')),
    ('History line removed (append only)', 'History lines changed', lambda: edit(EV, '- 2026-11-18 b166: created from own run run-planted-batch-b51\n', '')),
    ('log quote not in the source', 'quote not found verbatim', lambda: logline(batch='b999', concept=UNSIGNED, action='attach', why='t', source=Q['source'], quote='words that are not in the record')),
    ('log action unknown', 'frobnicate', lambda: logline(batch='b999', concept=UNSIGNED, action='frobnicate', why='t')),
    ('technique attached to a technique', 'only a finding', lambda: edit('evidence/abandon-unstopped-trial.md', 'to: bind-check-to-hash, as: technique', 'to: credentials-held-by-proxy, as: technique')),
    ('finding attached both for and against one idea', 'attach once as mixed', lambda: edit(EV, '  - {to: planted-ground-truth, as: evidence+}', '  - {to: planted-ground-truth, as: evidence+}\n  - {to: planted-ground-truth, as: evidence-}')),
    ('attach where no idea covers it (R3)', 'R3', lambda: logline(batch='b999', concept=UNSIGNED, action='attach', why='t', store_gap='no idea covers this', **Q)),
    # 2026-11-22: source-line numbers, other sources' lines, manifest coverage, fix-line quotes
    ('new source line with a number its note lacks', 'not in its note', lambda: edit(EV, 'one round, 12 notes', 'one round, 9731 notes')),
    ('agent removes another source\'s line', 'no new log line cites that source', lambda: edit(IMPL, IMPL_LINE + '\n', ''), ('--agent',)),
    ('batch log cites a source outside its manifest', 'not in the manifest', lambda: (
        open(F('runs/b999.json'), 'w').write(json.dumps({'batch': 'b999', 'sources': [Q['source']]})),
        logline(batch='b999', concept=UNSIGNED, action='attach', why='t', **Q),
        logline(batch='b999', concept=UNSIGNED, action='attach', why='t', source=IMPL_SRC, quote=IMPL_Q)), ('--batch', 'b999')),
    ('fix line quote not in the source', 'quote not found verbatim', lambda: logline(batch='f-b999', concept=UNSIGNED, action='attach', why='t', source=Q['source'], quote='words that are not in the record')),
    ('new idea with one independent source (A3)', 'A3 selftest-one-source-idea', lambda: synthetic_idea('selftest-one-source-idea', [IMPL_SRC])),
    ('new idea whose two sources are both own runs (A3: own runs count once)', 'A3 selftest-own-runs-idea', lambda: synthetic_idea(
        'selftest-own-runs-idea', ['sources/runs/exp-verifier-subtle.md', 'sources/runs/exp-verifier-one-vs-two.md'])),
    ('extractor quote not in the source', 'item 1: quote not found verbatim', lambda: (os.makedirs(F('extract/b999'), exist_ok=True),
        open(F('extract/b999/x.json'), 'w').write(json.dumps({'source': Q['source'], 'items': [{'kind': 'finding', 'text': 't', 'quote': 'words that are not in the record'}]}))), ('--batch', 'b999')),
]
IMPL, IMPL_SRC = 'concepts/planted-ground-truth.md', 'notes/items/arxiv-org-abs-2410-10813.md'
IMPL_LINE = '- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval hides indirect evidence statements in filler sessions, labelled has_answer and answer_session_ids'
IMPL_Q = 'Memory products for chat assistants'
GOOD = [
    ('nothing changed', lambda: None),
    ('valid attach log line', lambda: logline(batch='b999', concept=UNSIGNED, action='attach', why='t', **Q)),
    ('hold line with a no-idea-covers gap', lambda: logline(batch='b999', concept=None, action='hold', why='t', store_gap='no idea covers this yet', **Q)),
    ('finding attached to a technique as evidence-', lambda: edit(EV, 'to: planted-ground-truth, as: evidence+', 'to: credentials-held-by-proxy, as: evidence-')),
    ('finding attached once as mixed', lambda: edit(EV, 'to: planted-ground-truth, as: evidence+', 'to: planted-ground-truth, as: mixed')),
    ('case-to-avoid line on an idea near its word cap', lambda: add_avoid()),
    ('History line appended', lambda: append(EV, '- 2026-11-18 b999: selftest line\n')),
    ('unsigned statement reworded with before and after logged', lambda: (
        logline(batch='b999', concept=UNSIGNED, action='refine', why='t', statement_before=stmt(f'concepts/{UNSIGNED}.md'),
                statement_after=stmt(f'concepts/{UNSIGNED}.md').rstrip('.') + ', in most cases.', **Q),
        edit(f'concepts/{UNSIGNED}.md', stmt(f'concepts/{UNSIGNED}.md'), stmt(f'concepts/{UNSIGNED}.md').rstrip('.') + ', in most cases.'),
        append(f'concepts/{UNSIGNED}.md', '- 2026-11-18 b999: selftest reword\n'))),
    ('statement wording with hedges and no number (R2/R4 withdrawn)', lambda: edit(EV, stmt(EV), 'Ingest can reach most outcomes an outside labeller wrote in advance, in one round.')),
    ('agent rewrites a line of the source it logs', lambda: (edit(IMPL, IMPL_LINE, IMPL_LINE + ' (unmeasured)'),
        logline(batch='b999', concept='planted-ground-truth', action='refine', why='t', source=IMPL_SRC, quote=IMPL_Q)), ('--agent',)),
    ('new idea with two independent sources', lambda: synthetic_idea('selftest-two-source-idea', [IMPL_SRC, Q['source']])),
    ('fix line with no quote', lambda: logline(batch='f-b999', concept=UNSIGNED, action='attach', why='t', source=Q['source'])),
]
results, ok = [], True
base, r = lint()
if base or r.returncode: print('baseline not clean; fix the store first:', base[:3], f'exit {r.returncode}', r.stderr.strip()[-800:]); sys.exit(2)
for name, want, f, *a in BAD:  # a bad case passes only when lint exits 1 (its error exit, not a crash) with the expected ERROR
    f(); errs, r = lint(*(a[0] if a else ()))
    hit = any(want in e for e in errs) and r.returncode == 1; ok &= hit
    results.append({'case': name, 'kind': 'bad', 'pass': hit, 'errors': errs[:2] + ([] if hit else [f'exit {r.returncode}', r.stderr.strip()[-800:]])})
    sh('git', 'checkout', '-q', '--', '.', cwd=T); sh('git', 'clean', '-qfd', '--', 'runs', 'extract', 'concepts', cwd=T)
for name, f, *a in GOOD:
    f(); errs, r = lint(*(a[0] if a else ()))
    good = not errs and r.returncode == 0; ok &= good  # a crash (nonzero exit, no ERROR line) fails the case
    results.append({'case': name, 'kind': 'good', 'pass': good, 'errors': errs[:2] + ([] if good else [f'exit {r.returncode}', r.stderr.strip()[-800:]])})
    sh('git', 'checkout', '-q', '--', '.', cwd=T); sh('git', 'clean', '-qfd', '--', 'concepts', cwd=T)
shutil.rmtree(T, ignore_errors=True)
for x in results: print(('ok   ' if x['pass'] else 'FAIL ') + f"{x['kind']:4} {x['case']}" + ('' if x['pass'] else f"  {x['errors']}"))
print(f"{sum(x['pass'] for x in results)}/{len(results)} cases pass")
sys.exit(0 if ok else 1)
