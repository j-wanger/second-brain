---
name: Review the patch and its test as two separate verdicts
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
A reviewer gives two yes-or-no verdicts, is the patch correct and is the test correct, told that both may be wrong; each no carries analysis and advice routed to the patcher or the test writer, up to 5 rounds.

## Sources
- notes/items/arxiv-org-abs-2408-02232.md: agent_reviewer.py, review_manage.py
- notes/items/gh-autocoderoversg-auto-code-rover.md: the released repo ships this loop opt-in (reproduce_and_review defaults to False); no ablation against a plain rewrite found
- sources/repos/AutoCodeRoverSG__auto-code-rover.md: the reviewer also sees the reproducer test's output before and after the patch

## History
- 2026-11-16 b49: created from SpecRover
- 2026-11-16 b53: Sources line from the AutoCodeRover repo
- 2026-11-17 b88: Sources line from the AutoCodeRover repo copy; statement unchanged
