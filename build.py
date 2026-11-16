# build.py: turns the store into graph data for the consumption-layer viewer.
# Inputs: review/hubs-v2.json (hub layer and idea set), review/intents.jsonl, concepts/*.md,
#         ~/na-na-research/coverage.jsonl (source titles and URLs).
# Output: site/graph.json, and site/index.html with the data inlined (from site/template.html).
# Communities: Louvain (one level, repeated until stable), deterministic order. Centrality: PageRank.
import json, re, glob, os, collections, math

ROOT = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, *a)
v2 = json.load(open(P('review/hubs-v2.json')))
intents = {j['concept']: j for j in map(json.loads, filter(str.strip, open(P('review/intents.jsonl'))))}
cov = {}
for l in open(os.path.expanduser('~/na-na-research/coverage.jsonl')):
    r = json.loads(l); cov[r['note']] = r

def concept(slug):
    f = P('concepts', slug + '.md')
    if not os.path.exists(f): return None
    t = open(f).read()
    _, fm, body = t.split('---', 2)
    name = re.search(r'^name:\s*(.+)$', fm, re.M)
    parent = re.search(r'^parent:\s*(\S+)', fm, re.M)
    rels = re.findall(r'\{to:\s*([\w-]+),\s*type:\s*(\w+)', fm)
    sec = lambda h: (body.split('## ' + h)[1].split('\n## ')[0] if '## ' + h in body else '')
    lines = lambda s: [x[2:].strip() for x in s.strip().split('\n') if x.startswith('- ')]
    return {'name': name.group(1).strip() if name else slug,
            'parent': parent.group(1) if parent and parent.group(1) not in ('null', '~') else None,
            'relations': rels, 'impl': lines(sec('Implementations')), 'history': lines(sec('History')),
            'sources': sorted(set(re.findall(r'notes/items/[\w.-]+\.md', body)))}

nodes, edges = {}, []
def edge(a, b, kind, w):
    if a in nodes and b in nodes and a != b: edges.append({'s': a, 't': b, 'kind': kind, 'w': w})

for h in v2['hubs']:
    nodes['hub:' + h['slug']] = {'id': 'hub:' + h['slug'], 'type': 'hub', 'label': h['slug'].replace('-', ' '), 'problem': h['problem']}
ideaset = {i['slug'] for i in v2['ideas']}
for i in v2['ideas']:
    c = concept(i['slug']) or {'name': i['slug'].replace('-', ' ').capitalize(), 'parent': None, 'relations': [], 'impl': [], 'history': [], 'sources': []}
    it = intents.get(i['slug'], {})
    nodes['c:' + i['slug']] = {'id': 'c:' + i['slug'], 'type': 'idea', 'label': c['name'], 'slug': i['slug'],
        'statement': i['statement'], 'new': i.get('new', False), 'hub': i.get('primary_hub'), 'hub2': i.get('secondary_hub'),
        'parent': i.get('parent') or c['parent'], 'impl': c['impl'], 'history': c['history'],
        'problem': it.get('problem'), 'intent': it.get('intent'), 'intentWhy': it.get('why'), 'cls': it.get('class'),
        'framing': it.get('note_framing_issue'), 'sources': c['sources'], '_rels': c['relations']}
for a in v2['attached']:
    s = a['from']
    if 'c:' + s in nodes: continue
    c = concept(s) or {'name': s, 'impl': [], 'history': [], 'sources': [], 'relations': [], 'parent': None}
    it = intents.get(s, {})
    st = open(P('concepts', s + '.md')).read().split('---', 2)[2].strip().split('\n## ')[0] if os.path.exists(P('concepts', s + '.md')) else ''
    nodes['c:' + s] = {'id': 'c:' + s, 'type': 'evidence' if a['as'].startswith('evidence') else 'technique', 'label': c['name'], 'slug': s,
        'statement': st, 'impl': c['impl'], 'history': c['history'], 'problem': it.get('problem'), 'cls': it.get('class'),
        'intent': it.get('intent'), 'intentWhy': it.get('why'), 'framing': it.get('note_framing_issue'), 'sources': c['sources'], 'attachedTo': [], '_rels': []}
for a in v2['attached']:
    n = nodes.get('c:' + a['from'])
    if n is not None: n['attachedTo'].append({'to': a['to'], 'as': a['as']}) if 'attachedTo' in n else None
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
core = [i for i in ids if nodes[i]['type'] != 'hub']
A = {i: {j: w for j, w in adj[i].items() if nodes[j]['type'] != 'hub'} for i in core}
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
    if nodes[i]['type'] == 'hub': nodes[i]['cluster'] = -1
clusters = []
for c in sorted(set(remap.values())):
    mem = [i for i in core if nodes[i]['cluster'] == c]
    ideas = [i for i in mem if nodes[i]['type'] == 'idea'] or [i for i in mem if nodes[i]['type'] != 'source'] or mem
    center = max(ideas, key=lambda i: sum(A[i].get(j, 0) for j in mem) + pr[i])
    hubs = collections.Counter(nodes[i].get('hub') for i in mem if nodes[i]['type'] == 'idea')
    clusters.append({'id': c, 'size': len([i for i in mem if nodes[i]['type'] != 'source']), 'center': center, 'hubs': [h for h, _ in hubs.most_common(3) if h],
                     'hubNodes': [i for i in mem if nodes[i]['type'] == 'hub']})

data = {'built': __import__('datetime').date.today().isoformat(), 'nodes': list(nodes.values()), 'edges': edges,
        'clusters': clusters, 'hubs': v2['hubs'], 'dropped': v2.get('dropped', [])}
os.makedirs(P('site'), exist_ok=True)
json.dump(data, open(P('site/graph.json'), 'w'))
tpl = open(P('site/template.html')).read()
open(P('site/index.html'), 'w').write(tpl.replace('/*__DATA__*/null', json.dumps(data).replace('</', '<\\/')))
print(f"nodes {len(nodes)} ({collections.Counter(n['type'] for n in nodes.values())}), edges {len(edges)}, clusters {len(clusters)}")
for c in clusters: print(f"  cluster {c['id']}: {c['size']} nodes, center {nodes[c['center']]['label'][:50]!r}, hubs {c['hubs']}")
