---
name: "Edits to agent instruction files rarely draw review discussion"
aliases: [unreviewed AGENTS.md edits, instruction files as code]
kind: principle
parent: null
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
relations: []
status: dropped
demoted_to: review-instruction-file-edits
---
Edits to the instruction files that steer coding agents rarely draw review discussion, and fewer still discuss a known instruction-file smell.

## Implementations
- notes/items/arxiv-org-abs-2606-15828.md: names six AGENTS.md smells from grey literature, including Init Fossilization (the generated file is never revised); harms unmeasured

## History
- 2026-11-17 f-fix-b63: created (verifier fix-b63, log 10321): no idea covered edits to agent instruction files going unreviewed (f-b59 store_gap), which makes the outcome new; instruction-file-prs-rarely-discussed restored and attached
- 2026-11-17 f-fix-b67: statement and name reworded (verifier fix-b67, log 11005): the paper prescribes no review practice, so 'Review them like code changes' was a rule not in the source, and 'largely unreviewed' overstated 'no real discussion'
- 2026-11-17 b81: instruction-files-rarely-edited (evidence+) attached from the instruction-file template study; statement unchanged
- 2026-11-18 c: demoted to finding review-instruction-file-edits on govern-agent-config-like-ci: "Edits to the instruction files ... rarely draw review discussion" is an observed result with no rule; it supports govern-agent-config-like-ci ("govern them like packages and CI: maintained").
