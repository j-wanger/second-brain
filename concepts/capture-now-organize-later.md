---
name: "Capture now, organize later"
aliases: [reflection pass, consolidation]
kind: process
parent: null
theme: agent-memory
io: {input: raw session logs, operation: "later consolidation pass, triggered offline or by an event (step count, compaction)", output: organized notes}
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: precompute-before-the-question, type: overlaps, why: "shared: a separate, later pass turns raw material into notes; differs: that one digests context before a question to cut answer cost"}
  - {to: persist-state-before-context-loss, type: contrasts, why: that one forces capture at a context threshold; this one defers organizing to a later pass (via memory-pressure-warning)}
---
Recording and organizing are separate jobs done at separate times. Capture cheaply while working; organize in a later pass.

## Implementations
- bound: notes/items/liao-gg-blog-agents-dont-need-memory.md: the working agent writes the docs while it still holds the full context, with no background curator, on the view that a later pass has lost that context (unmeasured)
- Article: dreaming runs offline over logs
- notes/items/arxiv-org-abs-2310-08560.md: letta-code runs a reflection pass on step count or a compaction event
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse study: one-shot consolidation of the whole pool kept value; streaming updates lost it
- notes/items/gh-pydantic-pydantic-ai.md: repo agent docs hold rules mined afterwards from PR review comments, each with a stable ID and a "rule, reason" form (unmeasured)
- notes/items/gh-affaan-m-ecc.md: hooks watch tool calls and a background model writes per-project instincts with confidence 0.3-0.9, later clustered into skills (unmeasured)
- sources/repos/basicmachines-co__basic-memory.md: a scheduled reflection folds recent raw notes into topic notes from the last reflection checkpoint, keeps raw notes, and edits only the revision it read (unmeasured)
- sources/repos/gastownhall__beads.md: work an agent discovers mid-task is filed as a new task linked by a discovered-from edge, and the main task continues (unmeasured)
- +3 more like these: sources/repos/icyaaaww__dsh-soul.md; sources/repos/langchain-ai__langmem.md; sources/repos/mem0ai__mem0.md
- sources/repos/icyaaaww__dsh-soul.md: storing experience is free, putting it in context is paid, and letting it into a release needs a causal paired check; observing and adopting are separate gates (unmeasured)
- sources/repos/langchain-ai__langmem.md: the docs say memory written by agent tool calls in the hot path adds latency and burdens tool choice, while reflecting after the conversation does neither and gives higher recall (unmeasured)
- sources/repos/mem0ai__mem0.md: a coding-agent plugin's hooks save session activity with no model call; a detached worker extracts memories later, every 5 exchanges or before compaction and session end (unmeasured)

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined with letta-code; io now names event triggers, not only offline
- 2026-11-15 b2: refined with the memory-collapse study; statement unchanged; condition added that frequent organizing passes degrade memory
- 2026-11-15 s1: overlaps with induce-routines-from-successes turned into parent; project content moved to consumption layer
- 2026-11-16 s2: hub review v2 applied (signed off): hub store-fills-with-the-wrong-things
- 2026-11-16 b14: refined with Pydantic AI; statement unchanged
- 2026-11-16 b20: refined with ECC; statement unchanged
- 2026-11-16 b21: free-observation-then-cluster (technique) attached from dsh-soul; statement unchanged
- 2026-11-16 b31: forked-review-agent (technique) attached from Hermes Agent; statement unchanged
- 2026-11-16 b35: sort-memory-to-its-source (technique) attached from Agent Memory, Revisited; statement unchanged
- 2026-11-16 b61: bound added from Liao's agent-memory post; statement unchanged
- 2026-11-17 b116: refined from the Basic Memory repo note; statement unchanged
- 2026-11-17 b127: refined; Implementations line from the beads repo study; statement unchanged
- 2026-11-17 b132: refined with the dsh-soul repository note; statement unchanged
- 2026-11-18 b137: refined with the langmem repo study; statement unchanged
- 2026-11-18 f-b132: icyaaaww__dsh-soul line removed (verifier b132, log 18224): one repository's design is now stored on the same idea as a technique and as an Implementations line
- 2026-11-18 b140: Implementations line from the Mem0 repo study; statement unchanged
- 2026-11-18 b141: child gate-consolidation-on-replayed-tasks created from the SkillOpt repo study; statement unchanged
- 2026-11-18 b147: gated-dream-consolidation (technique) attached from the OpenDev repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
