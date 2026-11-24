---
id: improving-the-harness/5
theme: improving-the-harness
question: What evidence accepts a candidate change?
principle: Accept a candidate only on the shipping agent's runs over tasks the search never saw, gaining on the strict metric beyond run-to-run noise without regressing earlier task sets.
check: 'Pull the acceptance record for the last accepted change. PASS: it ran the shipping configuration (same model id, prompt hash, decoding, hooks) on a task set whose outcomes never reached the proposer, with repeated runs giving a paired difference whose interval excludes zero, plus a re-run of earlier task sets showing no drop beyond noise; any deleted instruction or safeguard carries a person''s approval or a hard-task, weaker-model check; and the diff touches no safety or boundary control. PARTIAL: shipping configuration and gain test present, but earlier sets not re-run, the acceptance set overlaps the search set, or a pre-filter skipped candidates with no randomly evaluated share. GAP: accepted on proxy scores, another model, a single run, or with no paired run, or the accepted diff weakens a safety or boundary control.'
status: proposed
ideas:
- select-changes-with-the-deployed-agent
- search-on-denser-proxy
- regularize-search-moves
- promote-loosely-select-at-the-end
- rescore-earlier-tasks-after-evolving
- gates-erode-redundant-safeguards
- flat-curve-is-not-convergence
- evaluate-some-of-what-the-filter-skips
loose: []
from:
- improving-the-harness/7
audit: passes
---
**Default:** Accept a candidate only on the shipping agent's runs over tasks the search never saw, gaining on the strict metric beyond run-to-run noise without regressing earlier task sets. Shipping agent means the same model, prompt, history handling, decoding and production hooks; a denser proxy, a cheaper model or loose per-goal promotion may steer the search, but the gate is applied once, to the final candidate, on the shipping agent. Re-score earlier task sets against their original failures, counting repairs, relapses and new regressions, since a flat curve is not convergence; a pre-filter that skips full evaluation fully evaluates a fixed random share of what it skips. This gate is necessary, not sufficient: deleting instruction text also needs [decision: "Who may delete or cut instruction text, and on what evidence?"], and a candidate that removes or weakens a safety or boundary control is out of scope whatever it scores, per [decision: "What wins when the automated improvement loop and a safety control disagree?"].
**Why:** Searches adopted round after round while test scores stayed flat, a binary score made one search effectively random, and evolving on a new task erased earlier gains. A gate keeping edits whenever a batch showed no harm deleted one of two overlapping safeguards unseen, a loss that showed only under a weaker model.
**Changes when:** Accepting every edit beats the gate on held-out tasks for your target model (it did for the strongest target in one study, rarely for weak ones): loosen only the performance gate, never the deletion and safety checks. A cheaper model's ranking is shown to transfer for your model pair: let it rank more candidates, still confirming on the shipping agent.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
