---
name: Report unfiltered pass beside the filtered score
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
When a scorer drops generated tests that fail on the real code, also report whether every generated test passed, so tests rejecting valid code stay visible instead of being discarded at no cost.

## Sources
- notes/items/arxiv-org-abs-2410-00752.md: TestGenEval's "unfiltered pass" field; the note prefers scoring the suite as written or penalizing false failures
- notes/items/gh-facebookresearch-testgeneval.md: swebench_docker/evaluate_instance.py runs each generated test alone on the correct code, drops failures, reruns the survivors, and logs all pass@1 separately

## History
- 2026-11-16 b25: created from TestGenEval
- 2026-11-16 b27: Sources line from the TestGenEval repo
