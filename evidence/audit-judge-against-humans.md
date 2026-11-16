---
name: Check a model grader against independent labels
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
aliases: [judge audit, human agreement rate, fixture-gated check activation]
---
Compare a model grader's verdicts with labels made without it: humans relabel a sample, or blind-labelled cases it must reproduce before activation. Report the disagreement as its measured error.

## Sources
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench humans re-checked intent statuses and checklist items on 120 trajectories
- notes/items/arxiv-org-abs-2605-06527.md: STALE reports 95.8% human agreement with its LLM judge
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce has a separate model label comply, violate and not-applicable cases blind; a check is activated only if it reproduces every label
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench judge agreed with two annotators on 90.6% and 91.8% of 500 records
- notes/items/gh-hamelsmu-evals-skills.md: evals-skills validate-evaluator: train/dev/test human labels; true-positive and true-negative rates; Rogan-Gladen correction with a bootstrap interval
- notes/items/arxiv-org-abs-2605-23657.md: human raters gave a model judge's quality verdicts 2.86 of 3 on 100 cases
- notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md: engineers labelled flagged tasks before seeing pipeline output
- notes/items/arxiv-org-abs-2603-00520.md: SWE-ABS mutant judge agreed 98% on 100 hand-labelled mutants

## History
- 2026-11-15 b3: created from pi-Bench as a child of independent-verifier (it measures the checker); STALE's agreement figure added from the store
- 2026-11-15 b3: refined with TellOnce; widened from human relabelling to any independent labels, including blind-labelled fixtures used as an activation gate; name changed to match
- 2026-11-15 b3: refined with MemSecBench; statement unchanged
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to independent-verifier (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b4: Sources line from evals-skills; statement unchanged
- 2026-11-16 b8: Sources line from OpenSkillEval; statement unchanged
- 2026-11-16 b10: Sources line from OpenAI's SWE-bench Pro audit; statement unchanged
- 2026-11-16 b13: Sources line from SWE-ABS; statement unchanged
