---
name: Re-run the baseline beside each candidate
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Re-run the baseline in the same comparison as the candidate instead of reusing a stored baseline score, so drift in the model endpoint between runs does not count as the candidate's effect.

## Sources
- notes/items/gh-cryer-agent-eval.md: agent-eval's CI job runs a worktree of the base branch beside the PR on every comparison; the drift benefit is the note's inference, unmeasured

## History
- 2026-11-16 b68: created from agent-eval; no technique covered re-running the baseline rather than trusting a stored score
