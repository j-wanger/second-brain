# build.py: turns the store into graph data for the consumption-layer viewer.
# Output: site/graph.json, and site/index.html with the data inlined (from site/template.html).
# Communities: Louvain (one level, repeated until stable), deterministic order. Centrality: PageRank.
import json, re, glob, os, sys, collections, math, subprocess
sys.path.insert(0, os.path.dirname(__file__)); from store import *
# Inputs: the store (concepts/, evidence/, hubs/), review/intents.jsonl (intent review of the first 78 items),
#         ~/na-na-research/coverage.jsonl (source titles and URLs).
intents = {j['concept']: j for j in map(json.loads, filter(str.strip, open(P('review/intents.jsonl'))))}
cov = {}
for l in open(os.path.join(NOTES, 'coverage.jsonl')):
    r = json.loads(l); cov[r['note']] = r
C, V, H = ideas(), evidence(), hubs()
def created(d):
    h = d.lines('History'); m = re.match(r'- \S+ (\w+):', h[0]) if h else None
    return m.group(1) if m else None
SIGNOFF_BATCHES = {'seed', 'b1', 'b2', 's1', 'b3', 's2'}  # everything before these was in the signed-off review

nodes, edges = {}, []
def edge(a, b, kind, w):
    if a in nodes and b in nodes and a != b: edges.append({'s': a, 't': b, 'kind': kind, 'w': w})
for s, d in H.items():
    nodes['hub:' + s] = {'id': 'hub:' + s, 'type': 'hub', 'label': s.replace('-', ' '), 'problem': d.statement, 'statement': d.statement,
                         'sk': 'hub:' + s, 'signed': d.fm.get('status') == 'agreed', 'history': d.lines('History')}
for s, d in C.items():
    it = intents.get(s, {}); b = created(d)
    nodes['c:' + s] = {'id': 'c:' + s, 'type': 'idea', 'label': d.fm.get('name') or s, 'slug': s, 'statement': d.statement,
        'new': b if b and b not in SIGNOFF_BATCHES else False, 'hub': primary_hub(d), 'hub2': (also_hubs(d) or [None])[0],
        'parent': d.fm.get('parent'), 'impl': d.lines('Implementations'), 'history': [l[2:] for l in d.lines('History')],
        'problem': it.get('problem'), 'intent': it.get('intent'), 'intentWhy': it.get('why'), 'cls': it.get('class'),
        'framing': it.get('note_framing_issue'), 'sources': d.sources(), '_rels': [(r.get('to'), r.get('type')) for r in d.fm.get('relations') or []]}
for s, d in V.items():
    it = intents.get(s, {}); b = created(d)
    nodes['c:' + s] = {'id': 'c:' + s, 'type': 'technique' if d.fm.get('kind') == 'technique' else 'evidence', 'label': d.fm.get('name') or s, 'slug': s,
        'statement': d.statement, 'impl': d.lines('Sources'), 'history': [l[2:] for l in d.lines('History')], 'problem': it.get('problem'), 'cls': it.get('class'),
        'new': b if b and b not in SIGNOFF_BATCHES else False,
        'intent': it.get('intent'), 'intentWhy': it.get('why'), 'framing': it.get('note_framing_issue'), 'sources': d.sources(),
        'attachedTo': [{'to': a.get('to'), 'as': a.get('as')} for a in d.fm.get('attached_to') or []], '_rels': []}
# consumption layer: projects, features (governed_by ideas), legacy applies lines
for s, d in projects().items():
    nodes['p:' + s] = {'id': 'p:' + s, 'type': 'project', 'label': s, 'statement': d.statement, 'repo': d.fm.get('repo'), 'pstatus': d.fm.get('status')}
for k, d in features().items():
    gov = [{'concept': g.get('concept'), 'status': g.get('status'), 'how': g.get('how'), 'check': g.get('check'), 'checkKind': check_kind(g.get('check'))} for g in d.fm.get('governed_by') or []]
    nodes['f:' + k] = {'id': 'f:' + k, 'type': 'feature', 'label': d.fm.get('name') or d.slug, 'statement': d.statement, 'project': d.fm.get('project'),
        'fstatus': d.fm.get('status'), 'impl': d.fm.get('implemented_in') or [], 'gov': gov, 'gaps': [l[2:] for l in d.lines('Gaps')],
        'history': [l[2:] for l in d.lines('History')]}
for p, c, txt in applies():
    n = nodes.get('c:' + c)
    if n is not None: n.setdefault('applies', []).append({'project': p, 'text': txt})
for n in list(nodes.values()):
    if n['type'] == 'feature':
        edge(n['id'], 'p:' + n['project'], 'part_of', 2)
        for g in n['gov']: edge(n['id'], 'c:' + g['concept'], 'gov_' + (g['status'] or 'met'), 1.5)
# verifier verdicts (review/verify-*.jsonl): the latest judgment per item is shown on its sheet
for f in sorted(x for x in glob.glob(P('review', 'verify-*.jsonl')) if not re.search(r'\.\d\.jsonl$', x)):
    for l in open(f):
        if not l.strip(): continue
        v = json.loads(l); n = nodes.get('c:' + str(v.get('concept')))
        if n is not None: n.setdefault('verify', []).append({k: v.get(k) for k in ('batch', 'action', 'verdict', 'failure', 'should_be', 'why', 'log_line')})
fixed = {(x.get('concept'), x['batch'][2:]) for x in log() if str(x.get('batch', '')).startswith('f-')}
import completion; _rs = {}
import coverage as _cov  # effective sign-off coverage (existing owner rule), the process's view; the page computes its own and a page test compares them
_C = _cov.Coverage()
for _n in nodes.values():
    if _n.get('type') in ('idea', 'evidence', 'technique') and _n.get('slug') in _C.items: _n['cov'] = _C.of(_n['slug'])['effective']; _n['rev'] = _C.items[_n['slug']]['rev']
# a decision agreement binds to this build only when the content it shows is exactly a commit: buildCommit is HEAD when the
# inputs are clean, else null (the Atlas then refuses to record a bundle and says why)
_dirty = subprocess.run(['git', 'status', '--porcelain', '--untracked-files=all', '--', 'concepts', 'evidence', 'decisions', 'hubs', 'themes', 'consumption/projects',
                         'review/owner-questions.json', 'review/answer-applications.json', 'review/assessed-additions.jsonl', 'review/rewording-proposals.jsonl'],
                        cwd=ROOT, capture_output=True, text=True).stdout.strip()
_build_commit = None if _dirty else subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()
_assessed, _answer_apps = _C.receipts, [e for e in _cov.load_applications() if _cov.proposal_frozen(e, _C.proposals)]  # the Atlas checks the live answer record itself
def repair_status(b):
    if b not in _rs: _rs[b] = completion.batch_status(b)
    return _rs[b]
def bnum(b): m = re.match(r'b(\d+)$', b or ''); return int(m.group(1)) if m else -1
for n in nodes.values():
    vs = sorted(n.get('verify') or [], key=lambda v: bnum(v.get('batch')))
    if not vs: continue
    last = vs[-1]
    if last['verdict'] == 'correct': n['vstate'] = None
    elif last['verdict'] == 'wrong' and (n.get('slug'), last.get('batch')) in fixed:
        # a fix line means the repair was recorded, not that it was verified: the label comes from the trusted completion
        # status (completion.batch_status, the audit's checks except lint and fixgap); legacy batches were never verified
        st = repair_status(last.get('batch'))
        mine = {f'line-{v.get("log_line")}' for v in [last] if v.get('log_line') is not None}
        n['vstate'] = ('repair_failed' if set(st.get('not_resolved') or []) & mine or (st.get('not_resolved') and not mine) else
                       'repair_confirmed' if st.get('confirmed') else 'repair_recorded')
        n['vstatus'] = st.get('status')
    else: n['vstate'] = last['verdict']
    # page size: keep wrong/unclear verdicts in full, count the correct ones
    n['vcorrect'] = sum(1 for v in vs if v.get('verdict') == 'correct')
    n['verify'] = [v for v in vs if v.get('verdict') != 'correct']
for n in nodes.values():  # page size: the last 3 History lines; the full history is in the store file
    h = n.get('history') or []
    if len(h) > 3: n['hist_total'] = len(h); n['history'] = h[-3:]
srcs = set()
for n in list(nodes.values()):
    for s in n.get('sources', []): srcs.add(s)
for s in sorted(srcs):
    r = cov.get(s, {})
    nodes['s:' + s] = {'id': 's:' + s, 'type': 'source', 'label': r.get('title', s.split('/')[-1]), 'url': r.get('url'), 'kind': r.get('kind'), 'published': r.get('published')}

for n in list(nodes.values()):
    if n['type'] == 'idea':
        edge(n['id'], 'hub:' + (n['hub'] or ''), 'hub', 3)
        if n.get('hub2'): edge(n['id'], 'hub:' + n['hub2'], 'hub2', 1)
        if n.get('parent'): edge(n['id'], 'c:' + n['parent'], 'parent', 2.5)
    for a in n.get('attachedTo', []): edge(n['id'], 'c:' + a['to'], a['as'], 2)
    for to, ty in n.get('_rels', []): edge(n['id'], 'c:' + to, ty, 1)
    for s in n.get('sources', []): edge(n['id'], 's:' + s, 'source', 0.6)
    n.pop('_rels', None)

# PageRank (undirected, weighted)
ids = list(nodes); adj = collections.defaultdict(dict)
for e in edges:
    if e['kind'] == 'part_of' or e['kind'].startswith('gov_'): continue  # consumption edges do not change brain-layer centrality
    adj[e['s']][e['t']] = adj[e['s']].get(e['t'], 0) + e['w']; adj[e['t']][e['s']] = adj[e['t']].get(e['s'], 0) + e['w']
pr = {i: 1 / len(ids) for i in ids}
for _ in range(60):
    nx = {i: 0.15 / len(ids) for i in ids}
    for i in ids:
        tot = sum(adj[i].values())
        if not tot: nx[i] += 0.85 * pr[i]; continue
        for j, w in adj[i].items(): nx[j] += 0.85 * pr[i] * w / tot
    pr = nx

# Louvain, local moving phase, deterministic. Hub nodes are excluded so detected clusters are an
# independent check on the designed hubs: they come only from concept links and shared sources.
core = [i for i in ids if nodes[i]['type'] not in ('hub', 'project', 'feature')]
A = {i: {j: w for j, w in adj[i].items() if nodes[j]['type'] not in ('hub', 'project', 'feature')} for i in core}
m2 = sum(sum(v.values()) for v in A.values()) or 1
k = {i: sum(A[i].values()) for i in core}
com = {i: n for n, i in enumerate(core)}
tot = collections.Counter({com[i]: k[i] for i in core})
moved = True
while moved:
    moved = False
    for i in core:
        ci = com[i]; tot[ci] -= k[i]
        links = collections.Counter()
        for j, w in A[i].items(): links[com[j]] += w
        best, gain = ci, links.get(ci, 0) - tot[ci] * k[i] / m2
        for c, w in sorted(links.items()):
            g = w - tot[c] * k[i] / m2
            if g > gain + 1e-12: best, gain = c, g
        com[i] = best; tot[best] += k[i]
        if best != ci: moved = True
remap = {c: n for n, c in enumerate(sorted(set(com.values()), key=lambda c: -sum(1 for i in core if com[i] == c)))}
for i in core: nodes[i]['cluster'] = remap[com[i]]
for i in ids:
    nodes[i]['pr'] = round(pr[i] * len(ids), 3)
    if nodes[i]['type'] in ('hub', 'project', 'feature'): nodes[i]['cluster'] = -1
clusters = []
for c in sorted(set(remap.values())):
    mem = [i for i in core if nodes[i]['cluster'] == c]
    ideas = [i for i in mem if nodes[i]['type'] == 'idea'] or [i for i in mem if nodes[i]['type'] != 'source'] or mem
    center = max(ideas, key=lambda i: sum(A[i].get(j, 0) for j in mem) + pr[i])
    hubs = collections.Counter(nodes[i].get('hub') for i in mem if nodes[i]['type'] == 'idea')
    clusters.append({'id': c, 'size': len([i for i in mem if nodes[i]['type'] != 'source']), 'center': center, 'hubs': [h for h, _ in hubs.most_common(3) if h],
                     'hubNodes': [i for i in mem if nodes[i]['type'] == 'hub']})

# rewording proposals for signed-off ideas (agents never edit signed text; the owner accepts or rejects here)
props = [json.loads(l) for l in open(P('review', 'rewording-proposals.jsonl')) if l.strip()] if os.path.exists(P('review', 'rewording-proposals.jsonl')) else []
DECS = json.load(open(P('review', 'proposal-decisions.json'))) if os.path.exists(P('review', 'proposal-decisions.json')) else {}
stmt = lambda c: C[c].statement if c in C else None
props = proposal_groups(props, DECS, stmt) + [p for p in props if (DECS.get(p['id']) or DECS.get(p['id'].replace('@', '__'))) and stmt(p['concept']) == p['before']]
# counter-evidence that arrived after the owner signed: suggest a re-read (evidence- files created after the sign-off time)
AG = agreed()
created = {}
cur = None
for l in subprocess.run(['git', 'log', '--diff-filter=A', '--name-only', '--format=@%cI', '--', 'evidence'], cwd=ROOT, capture_output=True, text=True).stdout.split('\n'):
    if l.startswith('@'): cur = l[1:]
    elif l.strip().startswith('evidence/') and l.strip() not in created: created[l.strip()] = cur
from datetime import datetime
def ts(s):
    try: return datetime.fromisoformat(s.replace('Z', '+00:00'))
    except Exception: return None
for s, d in V.items():
    for a in d.fm.get('attached_to') or []:
        if a.get('as') != 'evidence-' or AG.get(a.get('to'), {}).get('state') != 'agreed': continue
        t_ev, t_sig = ts(created.get(f'evidence/{s}.md') or ''), ts(AG[a['to']].get('at') or '')
        n = nodes.get('c:' + a['to'])
        if n is not None and t_ev and t_sig and t_ev > t_sig: n.setdefault('reread', []).append(s)
data = {'built': __import__('datetime').date.today().isoformat(), 'buildCommit': _build_commit, 'assessed': _assessed, 'answerApps': _answer_apps, 'nodes': list(nodes.values()), 'edges': edges, 'proposals': props,
        'clusters': clusters, 'hubs': [{'slug': s, 'problem': d.statement, 'ideas': [i for i, c in C.items() if primary_hub(c) == s]} for s, d in sorted(H.items())],
        'dropped': [f"{d.fm.get('name')} ({s}): {d.fm.get('dropped_why')}" for s, d in load('concepts')[0].items() if d.fm.get('status') == 'dropped']}
# shape: per hub, how many ideas and evidence items it holds, how much is own-run evidence, and which projects cite it
import glob as _g
_cites = collections.defaultdict(set)
for _f in _g.glob(P('consumption', 'projects', '*', 'features', '*.md')):
    _d = Doc(_f)
    for _x in _d.fm.get('governed_by') or []:
        if _x.get('concept'): _cites[_x['concept']].add(_f.split('/')[-3])
_projs = sorted({p for s in _cites.values() for p in s})
_evof = collections.defaultdict(list)
for _s, _d in V.items():
    for _a in _d.fm.get('attached_to') or []:
        _t = V.get(_a.get('to'))  # a finding on a technique counts under the technique's idea
        for _to in ([x.get('to') for x in _t.fm.get('attached_to') or []] if _t is not None else [_a.get('to')]): _evof[_to].append(_d)
def _hub_row(h):
    ids = [i for i, c in C.items() if primary_hub(c) == h]
    ev = {id(d): d for i in ids for d in _evof[i]}.values()
    return {'hub': h, 'ideas': len(ids), 'signed': sum(1 for i in ids if AG.get(i, {}).get('state') == 'agreed'),
            'evidence': len(ev), 'own': sum(1 for d in ev if any('sources/runs/' in x for x in d.sources())),
            'cited': {p: sum(1 for i in ids if p in _cites[i]) for p in _projs}}
# themes (THEMES.md): the top layer, each a long reading over several hubs; the Atlas opens on them
import html as _html, themes_pack as _tp
def _md(t):
    def inline(s):
        s = _html.escape(s, quote=False)
        s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
        s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
        def lk(m):
            k = m.group(1); d = C.get(k) or V.get(k)
            nm = (d.fm.get('name') if d else None) or k; st = d.statement if d else ''
            signed = ' signed' if AG.get(k, {}).get('state') == 'agreed' else ''
            return f'<a class="cite{signed}" href="#" data-go="c:{k}" title="{_html.escape(nm + ": " + st)}">{_html.escape(nm)}</a>'
        return re.sub(r'\[\[([a-z0-9-]+)\]\]', lk, s)
    out, para, lst = [], [], []
    def flush():
        if para: out.append('<p>' + inline(' '.join(para)) + '</p>'); para.clear()
        if lst: out.append('<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in lst) + '</ul>'); lst.clear()
    for line in t.split('\n'):
        if line.startswith('#'):
            flush(); n = len(line) - len(line.lstrip('#')); out.append(f'<h{n + 1}>{inline(line.lstrip("#").strip())}</h{n + 1}>')
        elif re.match(r'\s*[-*] ', line): (para and flush()); lst.append(re.sub(r'^\s*[-*] ', '', line))
        elif not line.strip(): flush()
        elif lst and line.startswith('  '): lst[-1] += ' ' + line.strip()
        else: (lst and flush()); para.append(line.strip())
    flush(); return '\n'.join(out)
_themes = []
for _t, _name in _tp.THEMES.items():
    _f = P('themes', _t + '.md')
    if not os.path.exists(_f): continue
    _d = Doc(_f); _body = _d.text.split('\n---\n', 1)[-1]
    _summary = _body.strip().split('\n## ')[0].strip(); _main = _body.split('\n## History')[0]
    _rest = _main.strip()[len(_summary):]
    _ids = [i for i, c in C.items() if _tp.theme_of(c) == _t]
    _hs = sorted(collections.Counter(primary_hub(C[i]) for i in _ids), key=lambda h: -sum(1 for i in _ids if primary_hub(C[i]) == h))
    _themes.append({'slug': _t, 'sk': 'theme:' + _t, 'name': _d.fm.get('name') or _name, 'hubs': _hs, 'status': _d.fm.get('status'),
                    'summary': _summary, 'html': _md(_rest), 'statement': _main.strip(),
                    'ideas': len(_ids), 'signedIdeas': sum(1 for i in _ids if AG.get(i, {}).get('state') == 'agreed'),
                    'cites': len(set(re.findall(r'\[\[([a-z0-9-]+)\]\]', _main))),
                    'words': len(re.sub(r'\[\[[^\]]+\]\]', 'x', _rest).split()),
                    'history': [l[2:] for l in _d.lines('History')]})
_mf = P('themes', 'map.md')
if os.path.exists(_mf):  # the page above the seven (THEMES.md v3): first card, signed off like a theme (db key theme:map)
    _d = Doc(_mf); _body = _d.text.split('\n---\n', 1)[-1]; _main = _body.split('\n## History')[0]
    _summary = _main.strip().split('\n## ')[0].strip()
    _themes.insert(0, {'slug': 'map', 'sk': 'theme:map', 'isMap': True, 'name': _d.fm.get('name') or 'Map', 'hubs': [], 'status': _d.fm.get('status'),
                       'summary': _summary, 'html': _md(_main.strip()[len(_summary):]), 'statement': _main.strip(), 'ideas': 0, 'signedIdeas': 0,
                       'cites': len(set(re.findall(r'\[\[([a-z0-9-]+)\]\]', _main))), 'words': len(re.sub(r'\[\[[^\]]+\]\]', 'x', _main).split()),
                       'history': [l[2:] for l in _d.lines('History')]})
# decisions (owner choice 2026-11-23): each theme's design decisions, the unit features roll up to and the owner signs (db key decision:<id>)
import decisions as _dc
_gov = _dc.governance(); _dec_by = collections.defaultdict(list); _qid = {}
_decs = _dc.load()
for _id, _x in _decs.items(): _qid[_x['question']] = _id
def _decref(t):  # [decision: "<question>"] cross-references in v2 text -> a link to that decision
    return re.sub(r'\[decision: "([^"]+)"\]', lambda m: f'[[decision:{_qid[m.group(1)]}]]' if m.group(1) in _qid else m.group(0), t)
def _dmd(t):
    h = _md(_decref(t))
    return re.sub(r'\[\[decision:([a-z-]+/\d+)\]\]', lambda m: f'<a class="nl" href="#" data-odec="{m.group(1)}">{_html.escape(_decs[m.group(1)]["question"])}</a>', h)
for _id, _x in _decs.items():
    _main, _open, _hist = _dc.sections_of(_x); _ids = _x['ideas']; _loose = _x['loose']
    _roll = collections.defaultdict(lambda: {'met': 0, 'partial': 0, 'gap': 0})
    for _s in _ids + _loose:
        for _p, _st in _gov.get(_s, []):
            if _st in ('met', 'partial', 'gap'): _roll[_p][_st] += 1
    _pr = _x.get('principle') or ''; _ck = _x.get('check') or ''
    # the signed text: principle, Default / Why / Changes when, check (audit notes under "## Open" are not signed text)
    _stmt = '\n'.join(t for t in (_pr, _main, ('**Check:** ' + _ck) if _ck else '') if t)
    _dec_by[_x['theme']].append({'id': _id, 'sk': 'decision:' + _id, 'question': _x['question'], 'principle': _pr, 'statement': _stmt, 'rev': _cov.h16(_stmt),
                                 'html': _dmd(re.sub(r'\n(?=\*\*(Default|Why|Changes when|Exception):)', '\n\n', _main)),
                                 'check': _dmd(_ck) if _ck else '', 'audit': _x.get('audit'), 'openHtml': _dmd(_open) if _open else '',
                                 'ideas': _ids, 'loose': _loose, 'governing': sum(1 for _s in _ids + _loose if _s in _gov), 'roll': dict(_roll), 'status': _x.get('status'),
                                 'history': _hist})
for _th in _themes:
    _th['decisions'] = sorted(_dec_by.get(_th['slug'], []), key=lambda d: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', d['id'])])
data['themes'] = _themes
# owner question cards (review/owner-questions.json): answered in the Atlas, stored as db doc q:<id> in the state collection
_oq = json.load(open(P('review', 'owner-questions.json'))) if os.path.exists(P('review', 'owner-questions.json')) else {}
data['questions'] = [q for q in _oq.get('questions') or [] if q.get('status') in (None, 'open')]
# priority is explicit on every card: blocking (something waits on the answer) or can-wait; anything else stops the build
_bad = [q.get('id') for q in data['questions'] if q.get('priority') not in ('blocking', 'can-wait')]
if _bad: sys.exit(f'review/owner-questions.json: priority must be blocking or can-wait on every open question; missing or unknown on {_bad}')
data['questionsClosed'] = _oq.get('closed_or_moot') or []
data['shape'] = {'projects': _projs, 'rows': sorted((_hub_row(h) for h in H), key=lambda r: -r['ideas'])}
os.makedirs(P('site'), exist_ok=True)
json.dump(data, open(P('site/graph.json'), 'w'))
# Page-size split (Atlas at the 16 MB artifact limit, 2026-11-19): the per-item panel detail goes to site/detail.json,
# published beside the page and loaded after first paint; the graph, statements and themes stay inline.
DETAIL = ('impl', 'verify', 'history')
detail = {}
for n in data['nodes']:
    d = {k: n.pop(k) for k in DETAIL if k in n}
    n.pop('sources', None)  # not read by the page
    if d: detail[n['id']] = d
json.dump(detail, open(P('site/detail.json'), 'w'), separators=(',', ':'))
tpl = open(P('site/template.html')).read()
open(P('site/index.html'), 'w').write(tpl.replace('/*__DATA__*/null', json.dumps(data, separators=(',', ':')).replace('</', '<\\/')))
print(f"nodes {len(nodes)} ({collections.Counter(n['type'] for n in nodes.values())}), edges {len(edges)}, clusters {len(clusters)}")
for c in clusters: print(f"  cluster {c['id']}: {c['size']} nodes, center {nodes[c['center']]['label'][:50]!r}, hubs {c['hubs']}")
