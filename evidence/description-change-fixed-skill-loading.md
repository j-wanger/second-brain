---
name: One description change got weaker models to open a skill
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
  - {to: keep-loaded-context-small, as: mixed}
---
Two weaker models rarely opened a skill; one change to its description raised runs passed from 78% to 98% and from 85% to 100%, while two models already at 100% stayed there, over 924 sessions costing $2.68.

## Sources
- sources/repos/nicobailon__skill-diet.md: README.md first trial; one skill for messaging between agent sessions, four models

## History
- 2026-11-18 b144: created from the skill-diet repo
- 2026-11-18 f-b144: also attached as evidence- to small-always-loaded-layer (verifier b144, log 19452): weaker models rarely fetched the on-request skill until the description changed, the idea's own failure condition
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): description wording changed whether the agent loaded the skill
- 2026-11-19 f-b169: verifier b169 (log 22787): restored to keep-loaded-context-small (mixed, as owner-ruled), kept on tool-interface-is-context: the fetch-on-request condition it bears on was absorbed into that idea
