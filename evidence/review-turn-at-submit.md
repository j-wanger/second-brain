---
name: Intercept the done claim for one bounded review turn
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When the agent submits, intercept it once: return its own diff and a short checklist instead of submitting, count the round, and let submission pass through once the configured rounds (one by default, reset per attempt) are used.

## Sources
- notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md: SWE-agent's review_on_submit_m bundle, default config; no ablation found; the round counter sits in a file inside the agent's sandbox, so the agent could reset it (inferred, not observed)

## History
- 2026-11-16 b15: created from the SWE-agent review_on_submit_m study
