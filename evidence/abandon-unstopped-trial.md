---
name: Abandon, never grade, a trial whose agent has not stopped
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
If the agent is still running after its timeout plus a grace period, abandon the trial instead of verifying it, since its workspace may still be changing under the grader.

## Sources
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: runner.py, 30 s grace for in-process agents; the note infers a detached process in a live container could still alter files during verification

## History
- 2026-11-16 b22: created from lgtm-agent-eval-harness
