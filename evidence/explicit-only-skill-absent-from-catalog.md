---
name: An explicit-only skill flag removed the skill from one CLI catalog
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
On one CLI version, 0.163.0, a skill flagged explicit-only was absent from the model-visible implicit skill catalog; the probe checked discovery filtering only, not explicit or parent-to-child invocation.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: docs/CODEX_POLICY_AUDIT.md; one CLI version, two control skills

## History
- 2026-11-18 b163: created from a second ARIS repo study; probe of an explicit-only flag
