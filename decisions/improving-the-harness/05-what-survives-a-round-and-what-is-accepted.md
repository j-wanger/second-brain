---
id: improving-the-harness/5
theme: improving-the-harness
question: What survives a round, and what is accepted
status: proposed
ideas:
- flat-curve-is-not-convergence
- gates-erode-redundant-safeguards
- promote-loosely-select-at-the-end
- regularize-search-moves
- rescore-earlier-tasks-after-evolving
---
**Default:** Keep survival and acceptance apart. With several goals, such as quality and cost, promote a candidate that improves any goal within tolerance, and apply the deployment preference once, at the end [[promote-loosely-select-at-the-end]]. To accept, regulate the moves: few edits per candidate, no gain inside run-to-run noise, no added cost without gain [[regularize-search-moves]]. After each later stage, re-score every earlier task set [[rescore-earlier-tasks-after-evolving]]. Make safety text read-only to the optimizer [[freeze-safety-text]], though neighbouring text can still reverse a frozen rule [[neighbour-text-reversed-a-rule]] (agent boundaries owns what the optimizer may not edit). A flat curve is not convergence: track repairs, relapses and regressions before widening the search [[flat-curve-is-not-convergence]].
**Why:** A search can adopt round after round while test scores stay flat [[adoptions-on-flat-test-scores]], and evolving on a new task can erase earlier gains. A gate that keeps an edit when a batch shows no harm can delete one of two overlapping safeguards unseen; the loss shows when a weaker or different model runs the harness [[gates-erode-redundant-safeguards]].
**Changes when:** the target model is strong. Accepting every edit beat a fully gated baseline for the strongest target but rarely for a weak one [[accept-every-edit-beat-gate-strong-model]], so a looser performance gate is worth testing there; the finding does not touch frozen safety text.

## History
- 2026-11-23: extracted verbatim from themes/improving-the-harness.md section 5; ideas placed by the principles dry run (review/principles/)
