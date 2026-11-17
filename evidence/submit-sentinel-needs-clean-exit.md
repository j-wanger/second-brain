---
name: Count a submission only from a command that exited cleanly
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
End the run only when a command prints a fixed submit string as its first output line and exits 0; require creating or viewing the patch and submitting it as separate commands, verifying again after any later change.

## Sources
- sources/repos/SWE-agent__mini-swe-agent.md: environments/local.py and swebench.yaml (unmeasured)

## History
- 2026-11-17 b104: created from the mini-swe-agent repo study
