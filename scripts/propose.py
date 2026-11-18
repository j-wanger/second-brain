# propose.py: file a rewording of a signed-off statement for the owner to accept or reject in the Atlas.
# Agents never edit a signed-off statement; they attach the evidence and propose. Reads one JSON object:
#   ./sb propose <<'JSON'
#   {"batch": "b51", "concept": "<slug>", "after": "<new statement>", "why": "<what the source corrects or widens>", "evidence": ["<evidence slug>", ...]}
#   JSON
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__)); from store import *
x = json.loads(sys.stdin.read())
miss = [k for k in ('batch', 'concept', 'after', 'why') if not x.get(k)]
if miss: sys.exit(f'propose: missing {miss}')
A = agreed().get(x['concept'])
if not A or A.get('state') != 'agreed': sys.exit(f'propose: {x["concept"]} is not signed off; edit its statement directly as PROCESS.md says')
after = ' '.join(x['after'].split())
if after == A['statement']: sys.exit('propose: the new wording equals the signed-off text')
if len(after.split()) > 40: sys.exit(f'propose: {len(after.split())} words (cap 40)')
for e in x.get('evidence') or []:
    if not os.path.exists(P('evidence', e + '.md')) and not os.path.exists(P('concepts', e + '.md')): sys.exit(f'propose: evidence {e} does not exist')
p = {'id': f'{x["concept"]}@{x["batch"]}', 'batch': x['batch'], 'concept': x['concept'], 'before': A['statement'], 'after': after,
     'why': x['why'], 'evidence': x.get('evidence') or []}
f = P('review', 'rewording-proposals.jsonl')
old = [json.loads(l) for l in open(f) if l.strip()] if os.path.exists(f) else []
if any(o['id'] == p['id'] for o in old): sys.exit(f'propose: {p["id"]} already filed')
dp = P('review', 'proposal-decisions.json'); dec = json.load(open(dp)) if os.path.exists(dp) else {}
pend = proposal_groups(old, dec, lambda c: A['statement'] if c == x['concept'] else None)
if pend and pend[0]['after'] == after:
    sys.exit(f'propose: this wording is already pending as {pend[0]["id"]}; attach your evidence to the idea and do not file it again')
if pend: print(f'note: supersedes pending wording {pend[0]["id"]}; the owner will see only yours, with both reasons and evidence')
with open(f, 'a') as fh: fh.write(json.dumps(p, ensure_ascii=False) + '\n')
print('proposed', p['id'])
