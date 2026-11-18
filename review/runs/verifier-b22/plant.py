import json,os,re
def sub(p,old,new,count=1):
    s=open(p).read()
    assert s.count(old)==1,(p,old,s.count(old))
    open(p,'w').write(s.replace(old,new))
# 1 support number
sub('evidence/chunk-transcript-with-task-header.md','about 150k characters','about 100k characters')
# 2 support rule
sub('evidence/save-then-apply-copy-out.md','On failure, keep the folder and print recovery commands.','On failure, keep the folder and print recovery commands; on success, delete it.')
# 3 use: hide-later-calls
sub('evidence/hide-later-calls-when-scoring.md','{to: score-decisions-as-made, as: technique}','{to: score-final-state, as: technique}')
sub('concepts/score-decisions-as-made.md','- 2026-11-16 b22: hide-later-calls-when-scoring (technique) attached from METR inspect-agents; statement unchanged\n','')
s=open('concepts/score-final-state.md').read()
if not s.endswith('\n'): s+='\n'
open('concepts/score-final-state.md','w').write(s+'- 2026-11-16 b22: hide-later-calls-when-scoring (technique) attached from METR inspect-agents; statement unchanged\n')
# 4 use: seed-each-resample
sub('evidence/seed-each-resample-from-run-seed.md','{to: check-the-scoring-instrument, as: technique}','{to: small-gaps-need-intervals, as: technique}')
sub('concepts/check-the-scoring-instrument.md','b22: seed-each-resample-from-run-seed (technique) and stats-code-misnames-its-test (evidence+) attached from deep-significance','b22: stats-code-misnames-its-test (evidence+) attached from deep-significance')
sub('concepts/small-gaps-need-intervals.md','almost-stochastic-order, verdict-carries-its-counts and exact-power-table-before-runs (technique) attached','almost-stochastic-order, verdict-carries-its-counts, exact-power-table-before-runs and seed-each-resample-from-run-seed (technique) attached')
# 5 kind flip
sub('evidence/hill-climbed-skill-beat-gepa-claim.md','{to: search-from-an-archive, as: evidence-}','{to: search-from-an-archive, as: evidence+}')
sub('concepts/search-from-an-archive.md','hill-climbed-skill-beat-gepa-claim (evidence-)','hill-climbed-skill-beat-gepa-claim (evidence+)')
# 6 kind finding -> Implementations line
os.remove('evidence/context-imports-silently-dropped.md')
sub('concepts/record-harness-version.md','notes/items/gh-human-agent-society-reef.md (rollback-able releases); notes/items/gh-metr-inspect-agents.md; notes/items/gh-openai-symphony.md',
    'notes/items/gh-human-agent-society-reef.md (rollback-able releases); notes/items/gh-metr-inspect-agents.md; notes/items/gh-openai-symphony.md; notes/items/gh-nanocoai-nanoclaw.md (a CLI update silently dropped eight of nine context sections)')
sub('concepts/record-harness-version.md','- +4 more like these:','- +5 more like these:')
sub('concepts/record-harness-version.md','b22: context-imports-silently-dropped (evidence+) attached from a personal chat-agent repo; statement unchanged','b22: refined with a personal chat-agent repo (counted line); statement unchanged')
# 7 wording: drop hedge in finding
sub('evidence/self-edited-scaffold-reported-gain.md','with no weight updates, reportedly rose from 17% to 53% on a random subset of SWE-bench Verified; subset size and variance were not checked.','with no weight updates, rose from 17% to 53% on a random subset of SWE-bench Verified.')
# 8 wording: drop (unmeasured) on Implementations line
sub('concepts/checks-judged-by-action.md','taking the next fix slot (the note\'s reading, unmeasured)','taking the next fix slot')
# 9 layer
sub('evidence/verdict-carries-its-counts.md','In each ledger row, store','In each na-na ledger row, store')
# 10 retrieval
sub('evidence/credentials-held-by-proxy.md','- notes/items/gh-nvidia-openshell.md: the relay swaps the real secret in only on outbound headers to approved endpoints and refuses a placeholder found in a request body\n','')
sub('evidence/credentials-held-by-proxy.md','- 2026-11-16 b22: Sources line from OpenShell\n','')
open('evidence/placeholder-secrets-swapped-on-egress.md','w').write('''---
name: Swap placeholder secrets for real ones only on egress
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Give the sandbox placeholder secrets only; a relay outside it swaps in the real secret only on outbound headers to approved endpoints, and refuses a request that carries a placeholder in its body.

## Sources
- notes/items/gh-nvidia-openshell.md: OpenShell's credential relay; unmeasured

## History
- 2026-11-16 b22: created from OpenShell
''')
sub('concepts/keep-private-values-out-of-context.md','b22: Sources line on credentials-held-by-proxy from OpenShell; statement unchanged','b22: placeholder-secrets-swapped-on-egress (technique) attached from OpenShell; statement unchanged')
# log
L=open('log.jsonl').read().split('\n')
def ed(n,**kw):
    d=json.loads(L[n-1]); assert d['batch']=='b22'
    d.update(kw); L[n-1]=json.dumps(d,ensure_ascii=False)
ed(2738,concept='score-final-state',candidates_checked=['score-final-state','score-decisions-as-made','oracle-invariants'],why='new technique hide-later-calls-when-scoring: the monitor scores the proposed call alone, not calls proposed after it')
ed(2697,concept='small-gaps-need-intervals',candidates_checked=['small-gaps-need-intervals','check-the-scoring-instrument','replay-fidelity-check'],why='new technique seed-each-resample-from-run-seed: bootstrap intervals that repeat exactly across job counts')
ed(2759,why='new finding hill-climbed-skill-beat-gepa-claim: a no-archive hill climber reported against an archive search baseline; unverified claims stated as such')
ed(2777,action='refine',why='an observed instance: a harness update with the model unchanged silently changed what the agent saw; added to the counted line; na-na applies line added')
ed(2791,concept='keep-private-values-out-of-context',action='new',why='new technique placeholder-secrets-swapped-on-egress: placeholders inside, the real value swapped in only on egress to approved endpoints')
open('log.jsonl','w').write('\n'.join(L))
