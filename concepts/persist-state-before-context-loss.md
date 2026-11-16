---
name: Save working state before context is lost
aliases: [write state to disk before eviction]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: capture-now-organize-later, type: contrasts, why: forces capture at a fixed point rather than deferring it}
  - {to: knowledge-moves-between-layers, type: supports, why: the saved state is the layer that survives eviction}
---
Before context is dropped by eviction, compaction or a session end, the agent writes what it must keep to durable storage, so the work can continue from it.

## Implementations
- bound: notes/items/arxiv-org-abs-2606-04329.md: MPBench: compaction summaries written to memory carry untrusted text unfiltered, and an attacker can push the compaction trigger
- notes/items/code-claude-com-docs-en-scheduled-tasks.md: a resume drops background tasks and their exit notices can be lost, so a recurring check reconciles state from durable records rather than waiting for notifications (unmeasured)
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: a compression model condenses long history into key details, events and decisions; the vendor calls it hard to get right and fine-tuned smaller models for it (unmeasured)

## History
- 2026-11-15 s1: created as the unstated shared idea of checkpoint-at-milestones and memory-pressure-warning (their overlaps relation named it: "the agent writes state to disk before losing context")
- 2026-11-15 b3: bounded with MPBench; statement unchanged; the forced write is also an injection channel
- 2026-11-16 s2: hub review v2 applied (signed off): hub context-budget
- 2026-11-16 b7: refined with the scheduled-tasks docs; statement unchanged
- 2026-11-16 b9: refined with Cognition's multi-agent posts; statement unchanged
- 2026-11-16 b10: Agent Skills spec: implementation or technique added; statement unchanged
