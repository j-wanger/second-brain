---
name: Agents used about 4x the tokens of chat, multi-agent systems about 15x
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
In one vendor's use, agents used about 4x the tokens of chat and multi-agent systems about 15x; the authors judge this worth it only for parallel, high-value tasks, not most tightly coupled coding.

## Sources
- notes/items/anthropic-com-engineering-multi-agent-research-system.md: internal figures; the coding caveat is the authors' judgment

## History
- 2026-11-16 b41: created from Anthropic's multi-agent research system post
- 2026-11-19 b170: moved from cost-beside-accuracy to fan-out-only-for-separable-work (consolidation): a 15x token cost judged worth it only for parallel work, not tightly coupled coding, is the fan-out-pays-only-when-work-separates claim; the finding carries no accuracy beside the cost
