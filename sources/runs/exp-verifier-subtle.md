---
type: run
id: exp-verifier-subtle
preregistered: true
tests: [union-of-checkers-catches-more, rerun-one-checker-and-merge, independent-verifier]
feature: dual-verifier-merge
artifacts: [scripts/exp_verifiers.py, review/runs/exp-verifier-subtle/]
status: planned
---
## Question
exp-verifier-one-vs-two hit a ceiling: single verifier runs caught 0.975 of 20 planted errors, because the plants had giveaways. On subtle errors only, does merging two verifier runs catch more than one?

## Design
- Store copy at the b150 ingest commit (a repo-study batch). The planting agent is a different model from the verifiers (Sonnet; verifiers run on the session model).
- 20 subtle errors, only on log lines the production pass judged correct, with no giveaways: no owner or project names, no change to a signed-off statement, no retrieval plant whose existing item appears in the batch's extraction candidates, no change a lint check would catch. Kinds: support 5 (a hedge, scope or number shifted slightly), use 5, kind 3, wording 4 (unsigned statements, meaning changed by a few words), retrieval 3.
- Four verifier runs (A to D), production prompt and the copy's VERIFY.md. Scored by scripts/exp_verifiers.py: hit = wrong or unclear on a planted line; single arm = each run; pair arm = the 6 pairs, hit if either hits; false alarms and the base rate as before.

## Prediction
Single runs catch between 0.40 and 0.85 of the plants on average, and merged pairs catch 0.05 to 0.25 more than single runs. Wrong if single runs catch more than 0.85 (ceiling again) or the pair gain falls outside 0.05 to 0.25.
