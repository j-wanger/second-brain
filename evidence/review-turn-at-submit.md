---
name: Intercept the done claim for one bounded review turn
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When the agent submits, intercept it once: return its own diff and a short checklist instead of submitting, count the round, and let submission pass through once the configured rounds (one by default, reset per attempt) are used.

## Sources
- notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md: SWE-agent's review_on_submit_m bundle, default config; no ablation found; the round counter sits in a file inside the agent's sandbox, so the agent could reset it (inferred, not observed)
- notes/items/arxiv-org-abs-2405-15793.md: the first submit returns the full diff and asks to rerun and delete the reproduction script and revert test files; only a forced submit ends the run
- notes/items/gh-stanford-iris-lab-meta-harness-tbench2-artifact.md: first done returns task, state and checklist
- notes/items/gh-swe-agent-swe-agent.md: same submit bundle

- sources/repos/IBM__Issue-Test-Localizer.md: tools/swe_agent_config.yaml: the first submit shows the full diff and asks to rerun the regression tests and revert edited test files
- sources/repos/SWE-agent__SWE-agent.md: review_on_submit_m; default.yaml checklist includes reverting edited test files

## History
- 2026-11-16 b15: created from the SWE-agent review_on_submit_m study
- 2026-11-16 b49: Sources line from SWE-agent; statement unchanged
- 2026-11-16 b60: Sources line from the Terminal-Bench 2 artifact study; statement unchanged
- 2026-11-16 b60: Sources line from the SWE-agent repo study; statement unchanged
- 2026-11-17 b95: Sources line from the Issue-Test-Localizer repo study
- 2026-11-17 b104: Sources line from the SWE-agent repo study
