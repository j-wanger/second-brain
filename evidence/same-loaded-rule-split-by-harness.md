---
name: The same always-loaded rule held differently under two harnesses
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
With one local model, a rule in always-loaded AGENTS.md broke 8/8 runs under pi and 3/8 under Codex. With the rule only in docs, 16/16 broke in both; as lint rules plus the loop, 1 of 16.

## Sources
- sources/repos/clirimajeti__agent-rules-bench.md: exploratory, one model, 8 runs per cell; the harnesses also differ in shell and guard, so they are not one setup; the pi 8/8 arm is also in weak-model-ignored-loaded-prose

## History
- 2026-11-17 b119: created from the agent-rules-bench repo study
- 2026-11-17 f-b119: verifier b119 (log 16651): moved from rule-channel-changes-compliance (the rule's channel was the same in both arms) to record-harness-version (harness changed compliance with model and file fixed); enforce-advice-at-action-points kept
