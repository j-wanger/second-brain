---
name: Govern agent config files like packages and CI
aliases: [ungoverned agent rules files, config copied and left unmaintained]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
  - {hub: agent-changes-what-steers-it, role: also}
relations:
---
Agent config files that steer coding agents are often copied between repositories, in some corpora edited only once, and declare no permissions, unlike CI workflows. Govern them like packages and CI: maintained, and declaring what they permit.

## Implementations
- notes/items/arxiv-org-abs-2606-26924.md: Rel(AI)Build's author wants agent rules files governed like packages and CI, with permission tiers checked as a compile error (control plane described, not evaluated)

## History
- 2026-11-17 f-fix-b87: created (verifier fix-b87, log 13468): f-b84 dropped agent-config-files-rarely-maintained on a 'no idea covers config files left ungoverned' store_gap, which PROCESS resolves as new; the corpus finding restored as evidence+
- 2026-11-18 b150: agent-files-mostly-multi-commit (evidence-) attached from the agent-file census site; statement hedged: 'edited once' became 'in some corpora edited only once'
- 2026-11-18 c: review-instruction-file-edits demoted to finding review-instruction-file-edits, attached here ("Edits to the instruction files ... rarely draw review discussion" is an observed result with no rule; it supports govern-agent-config-like-ci ("govern them like packages and CI: maintained").)
