---
type: run
id: exp-verifier-subtle
preregistered: true
tests: [union-of-checkers-catches-more, rerun-one-checker-and-merge, independent-verifier]
feature: dual-verifier-merge
artifacts: [scripts/exp_verifiers.py, review/runs/exp-verifier-subtle/]
status: done
---
## Question
exp-verifier-one-vs-two hit a ceiling: single verifier runs caught 0.975 of 20 planted errors, because the plants had giveaways. On subtle errors only, does merging two verifier runs catch more than one?

## Design
- Store copy at the b150 ingest commit (a repo-study batch). The planting agent is a different model from the verifiers (Sonnet; verifiers run on the session model).
- 20 subtle errors, only on log lines the production pass judged correct, with no giveaways: no owner or project names, no change to a signed-off statement, no retrieval plant whose existing item appears in the batch's extraction candidates, no change a lint check would catch. Kinds: support 5 (a hedge, scope or number shifted slightly), use 5, kind 3, wording 4 (unsigned statements, meaning changed by a few words), retrieval 3.
- Four verifier runs (A to D), production prompt and the copy's VERIFY.md. Scored by scripts/exp_verifiers.py: hit = wrong or unclear on a planted line; single arm = each run; pair arm = the 6 pairs, hit if either hits; false alarms and the base rate as before.

## Prediction
Single runs catch between 0.40 and 0.85 of the plants on average, and merged pairs catch 0.05 to 0.25 more than single runs. Wrong if single runs catch more than 0.85 (ceiling again) or the pair gain falls outside 0.05 to 0.25.

## Results
Run 2026-11-18; scored by scripts/exp_verifiers.py (review/runs/exp-verifier-subtle/result.json).
- Planted errors caught: single runs 16, 15, 13 and 13 of 20 (mean 0.713, range 0.65 to 0.80); merged pairs 14 to 16 of 20 (mean 0.775). Gain from merging: 0.062. Wilson 95% interval for the best single run and the best pair (16 of 20): 0.584 to 0.919.
- 12 plants were caught by all four runs, 4 by none: two support plants (a hedge or scope shifted), one use plant (attached to a sibling idea) and one retrieval plant (a duplicate of an item outside the extraction candidates).
- By kind, single mean against pair mean: wording 4.0 and 4.0 of 4; kind 3.0 and 3.0 of 3; use 3.75 and 4.0 of 5; support 2.0 and 2.67 of 5; retrieval 1.5 and 1.83 of 3. All of the merge gain came from support, use and retrieval plants.
- False alarms (called wrong on an unplanted line the production pass judged correct): 0 per single run and 0 per pair. Control, not preregistered: share of the 56 unplanted lines flagged wrong or unclear, 0.201 single and 0.25 pair.

The prediction held: single runs caught 0.713 (inside 0.40 to 0.85), and merged pairs caught 0.062 more (inside 0.05 to 0.25).

## Limits
One batch, 20 plants, one planting model (Sonnet) and one verifying model. The plant set's mix of kinds decides the averages; wording and kind plants were caught by every run. The retrieval plants kept file names that no longer matched their statements, a possible giveaway the planting agent reported. The production pass this compares against was itself two merged runs.

## For each idea
- union-of-checkers-catches-more: supports (weakly): two runs of the same checker caught 0.062 more subtle errors than one, all from the kinds a single run caught least.
- rerun-one-checker-and-merge: supports: on subtle errors, merging two runs added catches with no false alarms on lines judged correct. Read with exp-verifier-one-vs-two, where on easy errors merging added flags and false alarms but not catches.
- independent-verifier: supports, with a limit: independent runs caught 0.65 to 0.80 of subtle errors, and 4 of 20 escaped all four runs, so reruns do not replace a different kind of check for shifted hedges and near-duplicates.
