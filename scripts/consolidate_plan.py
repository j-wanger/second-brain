# consolidate_plan.py: turn consolidation proposals and two verifier votes into a plan, and apply it.
#   ./sb consolidate_plan            write review/consolidation/plan.json and print a summary
#   ./sb consolidate_plan --apply    apply the unsigned part of the plan with ./sb consolidate, in a safe order
# A decision enters the plan only if both verifiers accept it. Conflicts (a target that is itself merged, demoted or
# dropped, two ideas merging into each other) are listed for an arbiter and not applied.
import sys, os, json, glob, subprocess
sys.path.insert(0, os.path.dirname(__file__)); from store import *
D = P('review', os.environ.get('CONS_DIR', 'consolidation'))
props, votes = {}, {}
for f in sorted(glob.glob(os.path.join(D, 'g*.jsonl'))):
    base = os.path.basename(f)
    rows = [json.loads(l) for l in open(f) if l.strip()]
    if '.v' in base:
        for r in rows: votes.setdefault(r['idea'], []).append(bool(r.get('accept')))
    else:
        for r in rows: props[r['idea']] = r
arb = os.path.join(D, 'arbiter.jsonl')
if os.path.exists(arb):
    for l in open(arb):
        if l.strip():
            r = json.loads(l); props[r['idea']] = {**props.get(r['idea'], {}), **r, 'arbitrated': True}
live = ideas(); AG = agreed()
change = {k: p for k, p in props.items() if p.get('decision') in ('merge', 'demote', 'drop')}
accepted = {k: p for k, p in change.items() if p.get('arbitrated') or (len(votes.get(k, [])) >= 2 and all(votes[k]))}
rejected = sorted(k for k in change if k not in accepted)
conflicts = []
for k, p in list(accepted.items()):
    t = p.get('into')
    why = None
    if k not in live: why = 'not a live idea'
    elif p['decision'] != 'drop' and t not in live: why = f'target {t} is not a live idea'
    elif p['decision'] != 'drop' and t in accepted: why = f'target {t} is itself {accepted[t]["decision"]}d'
    if why and not p.get('arbitrated'): conflicts.append({**p, 'conflict': why}); del accepted[k]
signed = {k: p for k, p in accepted.items() if AG.get(k, {}).get('state') == 'agreed'}
unsigned = {k: p for k, p in accepted.items() if k not in signed}
plan = {'unsigned': list(unsigned.values()), 'signed_for_owner': list(signed.values()), 'conflicts': conflicts, 'rejected_by_verifiers': rejected,
        'counts': {'ideas_judged': len(props), 'keep': sum(1 for p in props.values() if p.get('decision') == 'keep'), 'proposed_change': len(change),
                   'accepted': len(accepted), 'unsigned': len(unsigned), 'signed': len(signed), 'conflicts': len(conflicts), 'rejected': len(rejected),
                   'missing_votes': sum(1 for k in change if len(votes.get(k, [])) < 2)}}
json.dump(plan, open(os.path.join(D, 'plan.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(plan['counts']))
if '--apply' in sys.argv:
    sb = [sys.executable, os.path.join(os.path.dirname(__file__), 'consolidate.py')]
    order = sorted(unsigned.values(), key=lambda p: {'merge': 0, 'demote': 1, 'drop': 2}[p['decision']])
    done, failed = 0, []
    for p in order:
        a = {'merge': ['merge', p['idea'], p.get('into'), p['why']], 'demote': ['demote', p['idea'], p.get('into'), p.get('as'), p['why']], 'drop': ['drop', p['idea'], p['why']]}[p['decision']]
        r = subprocess.run(sb + a, capture_output=True, text=True)
        if r.returncode: failed.append({'idea': p['idea'], 'why': (r.stderr or r.stdout).strip()[-200:]})
        else: done += 1
    print(json.dumps({'applied': done, 'failed': failed}))
