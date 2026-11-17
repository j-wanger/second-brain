---
name: "Review edits to agent instruction files like code"
aliases: [unreviewed AGENTS.md edits, instruction files as code]
kind: principle
parent: null
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
relations: []
---
Edits to the instruction files that steer coding agents go largely unreviewed: few pull requests touching them draw any discussion. Review them like code changes.

## Implementations
- notes/items/arxiv-org-abs-2606-15828.md: names six AGENTS.md smells from grey literature, including Init Fossilization (the generated file is never revised); harms unmeasured

## History
- 2026-11-17 f-fix-b63: created (verifier fix-b63, log 10321): no idea covered edits to agent instruction files going unreviewed (f-b59 store_gap), which makes the outcome new; instruction-file-prs-rarely-discussed restored and attached
