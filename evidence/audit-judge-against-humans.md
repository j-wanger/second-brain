---
name: Check a model grader against independent labels
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
aliases: [judge audit, human agreement rate, fixture-gated check activation]
---
Compare a model grader's verdicts with labels made without it: humans relabel a sample, or blind-labelled cases it must reproduce before activation. Report the disagreement as its measured error.

## Sources
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench humans rechecked 120 trajectories
- notes/items/arxiv-org-abs-2605-06527.md: STALE judge: 95.8% human agreement
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce activates a check only once it reproduces another model's blind labels
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench judge agreed 90.6% and 91.8% with two annotators, 500 records
- notes/items/gh-hamelsmu-evals-skills.md: human labels split train/dev/test; LLM judge TPR and TNR; Rogan-Gladen correction
- notes/items/arxiv-org-abs-2605-23657.md: human raters gave a model judge's quality verdicts 2.86 of 3 on 100 cases
- notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md: engineers labelled blind to pipeline output
- notes/items/arxiv-org-abs-2603-00520.md: SWE-ABS mutant judge agreed 98% on 100 hand-labelled mutants
- notes/items/arize-com-resources-agent-evals-from-traces.md: 50-100 human labels; revalidate on change (unmeasured)
- notes/items/arxiv-org-abs-2601-11868.md: Terminal-Bench judge agreed 90%, 120 human-labelled traces
- notes/items/arxiv-org-abs-2507-02825.md: ABC I.c.1
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench claims 96.6% spot agreement (unverified)
- notes/items/arxiv-org-abs-2604-20779.md: 100 gold labels: pushback judge 0.74 (four-class) against human kappa 0.83; humans agreed on session success only at ICC 0.50
- notes/items/arxiv-org-abs-2605-29442.md: human checks: extraction precision 0.93, annotation 0.82, weakest on cause (0.72) and damage (0.64)
- notes/items/arxiv-org-abs-2503-13657.md: MAST o1 failure-mode annotator: 94% accuracy, kappa 0.77 against humans, 0.79 on two unseen systems
- notes/items/gh-cryer-agent-eval.md: agent-eval scores its LLM judge against a human-labelled golden set: accuracy, Cohen's kappa, FPR and FNR
- sources/repos/AltSlate-Labs__cascade-blindspot.md: cascade-blindspot run_phase0.py: a gold-blinded model verifier routes, and a gold oracle is used only to measure how often it accepts wrong answers
- sources/repos/Arize-ai__phoenix.md: phoenix-evals validation guide: 100+ examples, about 50/50 pass/fail, accuracy >80%, TPR and TNR both >70%; agreement between labellers is the ceiling (unmeasured)
- sources/repos/ND-SaNDwichLAB__coding-agent-misalignment.md: repo poster checks the annotation judge against human labels; the result is the finding annotation-judge-near-human-agreement
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: behaviour-scan outputs were checked by hand against transcript samples, and classifiers that failed were excluded from the report; no agreement rate given
- sources/repos/ZhiqiEliWang__compaction-integrity.md: blind human labels on a seeded, class-balanced 50 (25 YES, 25 NO) so both judge directions are tested; the script reports nothing until every row is labelled
- sources/repos/hamelsmu__evals-skills.md: validate-evaluator splits human labels train/dev/test, iterates to TPR and TNR above 90% on dev, runs the test set once

## History
- 2026-11-15 b3: created from pi-Bench as a child of independent-verifier (it measures the checker); STALE's agreement figure added from the store
- 2026-11-15 b3: refined with TellOnce; widened from human relabelling to any independent labels, including blind-labelled fixtures used as an activation gate; name changed to match
- 2026-11-15 b3: refined with MemSecBench; statement unchanged
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to independent-verifier (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b4: Sources line from evals-skills; statement unchanged
- 2026-11-16 b8: Sources line from OpenSkillEval; statement unchanged
- 2026-11-16 b10: Sources line from OpenAI's SWE-bench Pro audit; statement unchanged
- 2026-11-16 b13: Sources line from SWE-ABS; statement unchanged
- 2026-11-16 f-b15: Sources line from Arize's agent-evals tutorial, absorbing judge-labels-split-and-revalidated (verifier b15: the same technique; a second one made for room is a rival node); SWE-bench audit line shortened for room; statement unchanged
- 2026-11-16 f-b15: TellOnce and evals-skills lines shortened for room
- 2026-11-16 b17: Sources line from Terminal-Bench 2.0; statement unchanged
- 2026-11-16 b17: pi-Bench, Arize and OpenAI glosses shortened for room
- 2026-11-16 b26: Sources line from the ABC checklist paper; statement unchanged
- 2026-11-16 b29: Sources line from the ReviewBench post (two glosses shortened for room); statement unchanged
- 2026-11-16 f-b26: verifier b26 (log 3267): 'human' and 'LLM' restored to the evals-skills line, cut unlogged in b26; STALE, TellOnce and MemSecBench lines reworded for room, content kept; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b42: source added from SWE-chat
- 2026-11-16 b42: source added from the coding-agent misalignment study
- 2026-11-16 b50: Sources line from MAST; statement unchanged
- 2026-11-16 b68: Sources line from agent-eval
- 2026-11-17 b87: refined with the cascade-blindspot repo note; statement unchanged
- 2026-11-17 b88: Sources line from the Phoenix repo; statement unchanged
- 2026-11-17 b99: Sources line from the misalignment replication repo
- 2026-11-17 f-b99: misalignment repo-study Sources line restated without numbers (verifier b99, log 14415): a technique's measured result goes in its own finding, annotation-judge-near-human-agreement
- 2026-11-17 b107: Sources line from the sandbox escape bench repo
- 2026-11-17 b109: Sources line from the compaction-integrity repo study
- 2026-11-17 b120: Sources line from the agent-eval repo study; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16821): agent-eval repo Sources line removed; notes/items/gh-cryer-agent-eval.md already cites the golden-set calibration
- 2026-11-17 b130: Sources line from the evals-skills repo study
