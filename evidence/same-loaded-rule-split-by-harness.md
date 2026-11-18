---
name: The same always-loaded rule held differently under two harnesses
kind: finding
attached_to:
  - {to: rule-channel-changes-compliance, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
With one local model, a rule in always-loaded AGENTS.md broke 8/8 runs under pi and 3/8 under Codex. With the rule only in docs, 16/16 broke in both; as lint rules plus the loop, 1 of 16.

## Sources
- sources/repos/clirimajeti__agent-rules-bench.md: exploratory, one model, 8 runs per cell; the harnesses also differ in shell and guard, so they are not one setup

## History
- 2026-11-17 b119: created from the agent-rules-bench repo study
