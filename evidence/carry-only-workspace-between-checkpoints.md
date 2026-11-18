---
name: Carry only the workspace between checkpoints
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
In an iterative benchmark, run each checkpoint in a fresh container and carry forward only the workspace, not the prior conversation, with the tests hidden, so the agent must read its own code.

## Sources
- notes/items/arxiv-org-abs-2603-24755.md: SlopCodeBench section 2.2, fresh Docker container per checkpoint
- sources/repos/SprocketLab__slop-code-bench.md: runner.py resets the agent's context at each checkpoint, swaps in a continuation prompt, and stops the run once a checkpoint fails its pass policy
- sources/repos/amazon-agi__BOBA-bench.md: each request opens a fresh conversation holding only the system prompt and that request's spec; the repository is the only carried state

## History
- 2026-11-16 b51: created from the SlopCodeBench paper
- 2026-11-17 b105: Sources line from the SlopCodeBench repo study
- 2026-11-17 b113: Sources line from the BOBA-bench repository; statement unchanged
