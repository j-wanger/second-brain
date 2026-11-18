---
name: Fresh-context review probes file JSON and a script derives the gate
kind: technique
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: technique}
---
Split a code review into a few narrow probes, each run as a fresh-context agent that writes its own JSON findings; a script, not model prose, computes counts, blockers and the merge gate from those records.

## Sources
- sources/repos/kyy-logs__code-review-gate-skill.md: README and SKILL.md; all probes share one model, separation of duties rather than independent adjudication (unmeasured)

## History
- 2026-11-18 b136: created from the code-review-gate-skill repo study
