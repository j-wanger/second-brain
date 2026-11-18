---
name: "Edits to agent instruction files rarely draw review discussion"
kind: finding
attached_to:
  - {to: govern-agent-config-like-ci, as: evidence+}
---
Edits to the instruction files that steer coding agents rarely draw review discussion, and fewer still discuss a known instruction-file smell.

## Sources
- notes/items/arxiv-org-abs-2606-15828.md: names six AGENTS.md smells from grey literature, including Init Fossilization (the generated file is never revised); harms unmeasured

## History
- 2026-11-18 c: demoted from idea review-instruction-file-edits: "Edits to the instruction files ... rarely draw review discussion" is an observed result with no rule; it supports govern-agent-config-like-ci ("govern them like packages and CI: maintained").
