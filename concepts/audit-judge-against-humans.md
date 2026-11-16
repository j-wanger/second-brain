---
name: Check a model grader against independent labels
aliases: [judge audit, human agreement rate, fixture-gated check activation]
kind: process
parent: independent-verifier
io: {input: "a model grader or check", operation: "compare its verdicts with labels made without it: humans relabel a sample, or a separate model labels comply / violate / not-applicable cases blind", output: "an error rate reported with results, or a gate the check must pass before use"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "trusting LLM-judged scores", conditions: "a human sample checks agreement, not bias shared by humans and judge", evidence: "pi-Bench: 1.48% intent-status and 2.66% checklist disagreement on 120 trajectories; STALE: 95.8% human agreement; TellOnce: each check must reproduce 3-9 blind labels before activation, three revision rounds, then demoted to guidance", cost: "human time on a sample, or a labelled fixture set per check"}
relations:
  - {to: grader-surfaces-uncertainty, type: supports, why: "both keep a grader from reporting more confidence than it has"}
---
Compare a model grader's verdicts with labels made without it: humans relabel a sample, or blind-labelled cases it must reproduce before activation. Report the disagreement as its measured error.

## Implementations
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench humans re-checked intent statuses and checklist items on 120 trajectories
- notes/items/arxiv-org-abs-2605-06527.md: STALE reports 95.8% human agreement with its LLM judge
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce has a separate model label comply, violate and not-applicable cases blind; a check is activated only if it reproduces every label
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench judge agreed with two annotators on 90.6% and 91.8% of 500 records

## History
- 2026-11-15 b3: created from pi-Bench as a child of independent-verifier (it measures the checker); STALE's agreement figure added from the store
- 2026-11-15 b3: refined with TellOnce; widened from human relabelling to any independent labels, including blind-labelled fixtures used as an activation gate; name changed to match
- 2026-11-15 b3: refined with MemSecBench; statement unchanged
