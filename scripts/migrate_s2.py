# One-off migration (batch s2, 2026-11-16): promote review/hubs-v2 (agreed by Jake) into the store.
# - concepts/ keeps only ideas; statements set to the agreed text; parent and hubs from v2.
# - findings and techniques move to evidence/ with attached_to.
# - the dropped item gets status: dropped.
# - hubs/ v1 files move to hubs/superseded/; the 13 v2 hubs are written.
# Every change is appended to log.jsonl. Run with: uv run --with pyyaml python scripts/migrate_s2.py
import json, os, re, glob, yaml, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
v2 = json.load(open('review/hubs-v2.json'))
names = dict((s, n) for n, s in re.findall(r'\*\*(.+?)\*\* \((?:NEW )?([\w-]+)\)', open('review/hubs-v2.md').read()))
DATE, B = '2026-11-16', 's2'
log = open('log.jsonl', 'a')
def L(**k): log.write(json.dumps({'batch': B, 'source': None, 'candidates_checked': [], 'store_gap': None, **k}) + '\n')

def read(path):
    t = open(path).read(); _, fm, body = t.split('---', 2)
    try: return yaml.safe_load(fm) or {}, body.strip('\n')
    except yaml.YAMLError: pass
    # repair: quote top-level scalars that contain ': ' (written by agents without quoting)
    fx = '\n'.join(re.sub(r'^(\w+): (?![\[{"\'])(.*: .*)$', lambda m: f'{m.group(1)}: ' + json.dumps(m.group(2)), l) for l in fm.split('\n'))
    return yaml.safe_load(fx) or {}, body.strip('\n')
def q(v):
    if v is None: return 'null'
    s = str(v)
    return json.dumps(s) if re.search(r'[:,#\[\]{}"\']|^\s|\s$', s) or s == '' else s
def flow(d): return '{' + ', '.join(f'{k}: {q(v)}' for k, v in d.items()) + '}'
def write(path, fm, body):
    out = ['---']
    for k, v in fm.items():
        if isinstance(v, list) and v and isinstance(v[0], dict):
            out.append(f'{k}:'); out += [f'  - {flow(x)}' for x in v]
        elif isinstance(v, list): out.append(f'{k}: [' + ', '.join(q(x) for x in v) + ']')
        elif isinstance(v, dict): out.append(f'{k}: {flow(v)}')
        else: out.append(f'{k}: {q(v)}')
    out.append('---')
    open(path, 'w').write('\n'.join(out) + '\n' + body.rstrip('\n') + '\n')
def split(body):
    st = body.strip().split('\n## ')[0].strip()
    secs = dict((s.split('\n', 1)[0].strip(), s.split('\n', 1)[1] if '\n' in s else '') for s in ('\n' + body).split('\n## ')[1:])
    return st, secs
def lines(s): return [x for x in s.strip().split('\n') if x.startswith('- ')]

ideas = {i['slug']: i for i in v2['ideas']}
att = {}
for a in v2['attached']: att.setdefault(a['from'], []).append(a)
dropped = set(v2.get('dropped', []))
moved_to = {s: a[0]['to'] for s, a in att.items()}

# 1. evidence/
os.makedirs('evidence', exist_ok=True)
for s, al in att.items():
    fm, body = read(f'concepts/{s}.md'); st, secs = split(body)
    kind = 'technique' if al[0]['as'] == 'technique' else 'finding'
    nfm = {'name': fm.get('name', s), 'kind': kind, 'attached_to': [{'to': a['to'], 'as': a['as']} for a in al]}
    if fm.get('aliases'): nfm['aliases'] = fm['aliases']
    impl = [l for l in lines(secs.get('Implementations', '')) if not l.startswith('- child:')]
    hist = lines(secs.get('History', '')) + [f'- {DATE} {B}: moved from concepts/ to evidence/ as a {kind} attached to {", ".join(a["to"] for a in al)} (hub review v2, agreed by Jake); hub links and concept relations dropped']
    nb = st + '\n\n## Sources\n' + '\n'.join(impl) + '\n\n## History\n' + '\n'.join(hist) + '\n'
    subprocess.run(['git', 'mv', f'concepts/{s}.md', f'evidence/{s}.md'], check=True)
    write(f'evidence/{s}.md', nfm, nb)
    L(concept=s, action='move', why=f'non-idea ({kind}) moved to evidence/, attached to {", ".join(a["to"] for a in al)}')

# 2. ideas
for s, i in ideas.items():
    p = f'concepts/{s}.md'
    if os.path.exists(p): fm, body = read(p); st, secs = split(body)
    else:
        fm, st = {'name': names.get(s, s.replace('-', ' ').capitalize()), 'aliases': [], 'kind': 'principle'}, None
        srcs = sorted({l for a in v2['attached'] if a['to'] == s for l in lines(split(read(f'evidence/{a["from"]}.md')[1])[1].get('Sources', ''))})
        secs = {'Implementations': '\n'.join(srcs), 'History': ''}
    nfm = {'name': fm.get('name'), 'aliases': fm.get('aliases') or [], 'kind': fm.get('kind', 'principle'), 'parent': i.get('parent')}
    if fm.get('io'): nfm['io'] = fm['io']
    nfm['hubs'] = [{'hub': i['primary_hub'], 'role': 'primary'}] + ([{'hub': i['secondary_hub'], 'role': 'also'}] if i.get('secondary_hub') else [])
    rels, dropped_rels = [], []
    for r in fm.get('relations') or []:
        to = r.get('to')
        if to in ideas and to != s: rels.append(r)
        elif to in moved_to and moved_to[to] != s: rels.append({**r, 'to': moved_to[to], 'why': (r.get('why') or '') + f' (via {to})'})
        else: dropped_rels.append(to)
    nfm['relations'] = rels
    impl = [l for l in lines(secs.get('Implementations', '')) if not l.startswith('- child:')]
    hist = lines(secs.get('History', ''))
    if st is None:
        hist.append(f'- {DATE} {B}: created in hub review v2 (agreed by Jake); sources taken from its attached evidence')
        L(concept=s, action='new', why='idea created in hub review v2, agreed by Jake 2026-11-16', statement_after=i['statement'])
    else:
        changed = st != i['statement']
        hist.append(f'- {DATE} {B}: hub review v2 applied (agreed by Jake): hub {i["primary_hub"]}' + (f', also {i["secondary_hub"]}' if i.get('secondary_hub') else '') +
                    (f', parent {i["parent"]}' if i.get('parent') != fm.get('parent') else '') + ('; statement replaced by the agreed text' if changed else '') +
                    (f'; relations to {", ".join(map(str, dropped_rels))} dropped' if dropped_rels else ''))
        if changed: L(concept=s, action='refine', why='statement set to the text Jake agreed in hub review v2', statement_before=st, statement_after=i['statement'])
        if i.get('parent') != fm.get('parent'): L(concept=s, action='parent', why=f'parent {fm.get("parent")} -> {i.get("parent")} per hub review v2')
    body = i['statement'] + '\n\n## Implementations\n' + '\n'.join(impl) + '\n\n## History\n' + '\n'.join(hist) + '\n'
    write(p, nfm, body)

# 3. dropped
for s in dropped:
    fm, body = read(f'concepts/{s}.md')
    fm = {'status': 'dropped', 'dropped_why': 'not a concept: a loop-plumbing detail lifted to a pattern (hub review v2, agreed by Jake)', **fm}
    fm.pop('hubs', None)
    write(f'concepts/{s}.md', fm, body.rstrip() + f'\n- {DATE} {B}: dropped in hub review v2\n')
    L(concept=s, action='drop', why='not a concept (hub review v2)')

# 4. hubs
os.makedirs('hubs/superseded', exist_ok=True)
for f in glob.glob('hubs/*.md'): subprocess.run(['git', 'mv', f, 'hubs/superseded/'], check=True)
for h in v2['hubs']:
    mem = [s for s, i in ideas.items() if i['primary_hub'] == h['slug']]
    also = [s for s, i in ideas.items() if i.get('secondary_hub') == h['slug']]
    body = h['problem'] + '\n\n## Ideas\n' + '\n'.join(f'- {s}' for s in mem) + ('\n\n## Also relevant\n' + '\n'.join(f'- {s}' for s in also) if also else '') + \
           f'\n\n## History\n- {DATE} {B}: created in hub review v2, agreed by Jake\n'
    write(f'hubs/{h["slug"]}.md', {'type': 'problem', 'name': h['slug'].replace('-', ' '), 'aliases': [], 'status': 'agreed'}, body)
    L(concept=None, action='hub', why=f'{h["slug"]}: created from hub review v2 (agreed by Jake); v1 hubs moved to hubs/superseded/')
print('ok')
