# apply.py: apply the b176 second-source decisions both verifiers accepted (agents only proposed).
#   uv run ... python review/second-source/apply.py plan|apply
import sys, os, json, re, subprocess
sys.path.insert(0, 'scripts'); import store as S
DAY, B = '2026-11-22', 'b176'
P = {p['idea']: p for p in json.load(open('review/second-source/proposals.json'))}
v1 = {v['idea']: v for v in json.load(open('review/second-source/verify-1.json'))}
v2 = {v['idea']: v for v in json.load(open('review/second-source/verify-2.json'))}
ok = [i for i in P if v1[i]['verdict'] == 'accept' and v2[i]['verdict'] == 'accept']
NO_PARENT_HOLD = [i for i in ok if P[i]['outcome'] == 'demote' and not P[i].get('parent')]  # retiring needs the owner; held
todo = [i for i in ok if i not in NO_PARENT_HOLD]
L = S.log()
def ev_quote(slug):
    for x in reversed(L):
        if x.get('concept') == slug and x.get('quote') and x.get('source'): return x['source'], x['quote']
    return None, None
plan = []
for i in todo:
    p = P[i]
    if p['outcome'] == 'line': plan.append(('line', i, p['source'], p['quote'], p['line'], p['why']))
    elif p['outcome'] == 'attach':
        src, q = ev_quote(p['evidence']); assert src, p['evidence']
        plan.append(('attach', i, src, q, p['evidence'], p['as'], p['why']))
    elif p['outcome'] == 'demote': plan.append(('demote', i, p['parent'], p['as'], p['why']))
held = [i for i in P if i not in todo]
if sys.argv[1] == 'plan':
    print(json.dumps(sorted({x[2] for x in plan if x[0] in ('line', 'attach')}))); sys.exit()
def logl(**x): open('log.jsonl', 'a').write(json.dumps({'batch': B, **x, 'store_gap': None}, ensure_ascii=False) + '\n')
def hist(path, line):
    t = open(path).read().rstrip('\n') + f'\n- {DAY} {B}: {line}\n'; open(path, 'w').write(t)
for x in plan:
    if x[0] == 'line':
        _, i, src, q, line, why = x
        line = line if line.startswith('- ') else '- ' + line
        path = f'concepts/{i}.md'; t = open(path).read()
        m = re.search(r'^## Implementations\n(?:\n)?((?:- .*\n)*)', t, re.M); assert m, i
        t = t[:m.end()] + line + '\n' + t[m.end():]; open(path, 'w').write(t)
        hist(path, f'second independent source {src} (second-source pass; both verifiers accepted)')
        logl(source=src, concept=i, action='refine', why='second-source pass: independent second case of the rule. ' + why[:300], quote=q)
    elif x[0] == 'attach':
        _, i, src, q, ev, as_, why = x
        path = f'evidence/{ev}.md'; t = open(path).read()
        fm_end = t.index('\n---\n', 4)
        head = t[:fm_end]
        head = re.sub(r'(attached_to:\n(?:  - .*\n?)*)', lambda m: m.group(1).rstrip('\n') + f'\n  - {{to: {i}, as: {as_}}}\n', head, count=1).rstrip('\n')
        t = head + t[fm_end:]; open(path, 'w').write(t)
        hist(path, f'also attached to {i} as {as_} (second-source pass: an independent second source for that idea; both verifiers accepted)')
        hist(f'concepts/{i}.md', f'{ev} attached as {as_}: second independent source {src} (second-source pass)')
        logl(source=src, concept=i, action='attach', why=f'second-source pass: {ev} gives {i} an independent second source. ' + why[:300], quote=q)
for x in plan:
    if x[0] == 'demote':
        _, i, parent, as_, why = x
        r = subprocess.run(['uv', 'run', '-q', '--offline', '--with', 'pyyaml', 'python', 'scripts/consolidate.py', 'demote', i, parent, as_,
                            'second-source pass: one source, and ' + why[:250]], env={**os.environ, 'SB_DAY': DAY, 'SB_BATCH': B}, capture_output=True, text=True)
        print(r.stdout.strip(), r.stderr.strip()[-300:])
json.dump({'applied': [x[:2] for x in plan], 'held_single_source': {i: (v1[i].get('why') if v1[i]['verdict'] != 'accept' else 'retire needs the owner: no idea can hold it') for i in held}},
          open('review/second-source/result.json', 'w'), indent=1, ensure_ascii=False)
print(len(plan), 'applied;', len(held), 'held')
