---
name: Paraphrase fixed task prompts so an optimizer cannot key on their wording
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Vary the wording of task prompts so an optimizer cannot learn a branch keyed on template phrases. With one fixed prompt, a harness evolver learned such a branch; paraphrasing the prompts removed that shortcut.

## Sources
- notes/items/arxiv-org-abs-2611-03219.md: Appendix B (_TEST_DELIVERABLE_HINTS); observation with no measured size
- sources/repos/THU-Agent__continual-harness-evolution.md: the README says SWT-bench task wrappers were paraphrased because the identical template could act as a shortcut; no measured size

## History
- 2026-11-16 b20: created from the continual harness-evolution paper
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
