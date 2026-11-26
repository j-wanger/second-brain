# plan_decision_records.py: plan the owner-authorized Atlas decision records for a walkthrough closeout, read-only.
# For each decision id it rebuilds the bundle the served page's Agree button would save (the page's makeBundle logic
# applied to the served page's own DATA), cross-checks it byte for byte with coverage.make_bundle on the served build
# commit, and writes one record file {state, statement, at, bundle} per decision. It writes nothing to the Atlas: the
# orchestrator writes the files with the artifact database connector afterwards (review/walkthrough-recording-runbook.md).
#   uv run --with pyyaml python scripts/plan_decision_records.py SERVED_INDEX_HTML OUT_DIR AT_ISO DECISION_ID...
# Exit 1, writing nothing, if the served build is not a full commit hash, a decision is missing from the served page,
# the two derivations differ, the served statement differs from the decision text at the served build, or a bundle has
# a problem.
import json, os, sys, tempfile, shutil, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import completion, coverage as cv


def served_data(html_path):
    h = open(html_path, encoding='utf-8').read(); i = h.index('const DATA = ') + len('const DATA = ')
    return json.JSONDecoder().raw_decode(h[i:])[0]


def page_bundle(d, x):
    """The page's makeBundle: ideas filed via idea/loose, then evidence and techniques first attached to one of them."""
    nodes = {n['id']: n for n in d['nodes']}; filed = set((x.get('ideas') or []) + (x.get('loose') or [])); items = []
    for lst, via in ((x.get('ideas') or [], 'idea'), (x.get('loose') or [], 'loose')):
        for s in lst:
            n = nodes.get('c:' + s)
            if n and n.get('rev'): items.append({'id': s, 'kind': 'idea', 'rev': n['rev'], 'via': via})
    for n in d['nodes']:
        at = n.get('attachedTo') or []
        if n.get('type') in ('evidence', 'technique') and n.get('rev') and at and at[0]['to'] in filed:
            items.append({'id': n['slug'], 'kind': n['type'], 'rev': n['rev'], 'via': at[0]['to']})
    items.sort(key=lambda i: i['id'])
    b = {'v': 1, 'build': d['buildCommit'], 'built': d['built'], 'decision_rev': x['rev'], 'items': items}
    b['fp'] = cv.bundle_fp(b); return b


def main(html, out, at, ids):
    d = served_data(html); build = d.get('buildCommit') or ''
    if len(build) != 40: sys.exit('served page has no full buildCommit')
    decs = {x['id']: x for t in d.get('themes') or [] for x in t.get('decisions') or []}
    missing = [i for i in ids if i not in decs]
    if missing: sys.exit(f'not on the served page: {missing}')
    snap = tempfile.mkdtemp(prefix='sb-plan-', dir=os.environ.get('TMPDIR'))
    try:
        if not completion.materialize(build, snap): sys.exit(f'cannot materialize {build[:12]}')
        os.environ['SB_ROOT'] = snap
        import store; importlib.reload(store); importlib.reload(cv)
        cov = cv.Coverage(ag={}); plans = {}
        for i in ids:
            pb = page_bundle(d, decs[i]); pyb = cv.make_bundle(cov, i, build, d['built'])
            if cv.canonical(pb) != cv.canonical(pyb): sys.exit(f'{i}: page and make_bundle derivations differ')
            if decs[i]['statement'] != cov.decisions[i]['statement']: sys.exit(f'{i}: served statement differs from the decision at the served build')
            rec = {'state': 'agreed', 'statement': decs[i]['statement'], 'at': at, 'bundle': pb}
            prob = cv.bundle_problem(pb, rec)
            if prob: sys.exit(f'{i}: bundle problem {prob}')
            plans[i] = rec
    finally: shutil.rmtree(snap, ignore_errors=True)
    os.makedirs(out, exist_ok=True)
    for i, rec in plans.items():
        json.dump(rec, open(os.path.join(out, 'record-decision_' + i.replace('/', '~') + '.json'), 'w'), ensure_ascii=False)
        b = rec['bundle']; print(f"{i}: items {len(b['items'])} fp {b['fp']} decision_rev {b['decision_rev']} build {b['build'][:12]}")


if __name__ == '__main__':
    if len(sys.argv) < 5: sys.exit(__doc__ or 'usage: plan_decision_records.py SERVED_INDEX_HTML OUT_DIR AT_ISO DECISION_ID...')
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:])
