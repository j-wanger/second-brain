---
name: Order a port by functions whose callees are already ported
kind: technique
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: technique}
---
Pair source and target functions by embedding to measure port progress, and give the agent a ready list: unmatched functions whose callees all have a counterpart, most called first.

## Sources
- sources/repos/kucherenko__jscpd.md: skills/code-migration/SKILL.md and compare/mod.rs (unmeasured)

## History
- 2026-11-18 b136: created from the jscpd repo study
