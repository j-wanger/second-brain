---
name: Score a known-green and a known-red control before any model run
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before any model runs, score the harness on one control that must pass in full and one that must fail in full, such as the hidden suite (46/46) and the visible suite (0/46).

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: the study's pre-run validation; the note proposes the same for flake records
- notes/items/arxiv-org-abs-2611-06946.md: E1 calibration on known-correct patches and unfixed baselines; per run it also asserts the same input hash, model, effort and baseline tree, and never regrades a turn that already saw feedback
- notes/items/arxiv-org-abs-2610-33389.md: the note applies the paper's easy controls as a clean change that must pass and a planted bug that must block, rerun whenever a reviewer's model or launcher changes (unmeasured)
- notes/items/gh-sohailtsm-requirements-as-the-oracle.md: the harness's 106 reference tests passed 100% on the correct services and caught 100% of planted bugs before scoring; the baseline was repeated 3 times to size noise
- sources/repos/besionisrael__assure-harness.md: inspect_eval/task.py scorer control tasks

## History
- 2026-11-16 b27: created from the independent verifier study
- 2026-11-16 b34: Sources line from the software-factory boundary study
- 2026-11-16 f-b34: Sources line from OneCodeReviewBench, moved from the dropped duplicate easy-controls-on-reviewer-change (verifier b34, log 4505), with its run-on-roster-change trigger; statement unchanged
- 2026-11-16 b57: Sources line from requirements-as-the-oracle
- 2026-11-17 b116: Sources line from the assure-harness repo note; statement unchanged
