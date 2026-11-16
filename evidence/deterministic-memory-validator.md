---
name: "Check memory rules with code, not a model"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
aliases: [deterministic validators at boundaries]
---
Applied to memory writes: code at the boundary enforces size budgets, depth, read-only files, well-formed updates and duplicates. A malformed update leaves the old memory in place.

## Sources
- notes/items/arxiv-org-abs-2310-08560.md: letta-code validates the memory tree for depth, per-file and total char budgets, and read-only globs against a trusted prior tree
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet keeps the old cheatsheet when curator output fails to parse; its size limit is only a prompt instruction (the gap)
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 dropped LLM-judged UPDATE/DELETE for an MD5-hash dedup in code (reported large gain, unverified)
- notes/items/arxiv-org-abs-2602-16173.md: PAHF gates writes with LLM yes/no checks and merges into the nearest note with no threshold, so any change can rewrite an unrelated note (the case to avoid)
- notes/items/arxiv-org-abs-2604-04759.md: OpenClaw: a prompt approval rule cut harmful self-writes 87% to 5% and legitimate ones to 0.5-13%
- notes/items/gh-kunchenguid-backpass.md: edit cap, token budget in code
- notes/items/gh-letta-ai-letta-code.md, notes/items/gh-letta-ai-letta.md: 

## History
- 2026-11-15 b1: created from MemGPT/letta-code
- 2026-11-15 b1: refined with Dynamic Cheatsheet; added the keep-old-on-bad-update guard, and DC shows a prompt-only cap lets the curator silently drop content
- 2026-11-15 b1: refined with Mem0; added duplicates to what code checks; Mem0's reversal is the first evidence (unverified) rather than design argument
- 2026-11-15 b2: refined with PAHF; statement unchanged; a model-gated, threshold-less merge is a silent corruption path
- 2026-11-15 b2: OpenClaw: a prompt-level guard blocks good and bad writes alike
- 2026-11-15 s1: overlaps with deterministic-baseline-first turned into parent; statement cut to what it adds; project content moved to consumption layer
- 2026-11-15 b3: overlap added to write-provenance-gate (MPBench)
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to deterministic-baseline-first (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b31: Sources line from backpass; statement unchanged
- 2026-11-16 b31: Sources line from Letta Code; statement unchanged
- 2026-11-16 b31: Sources line from the Letta repo joined to the Letta Code line (same validator); backpass gloss shortened for room, wording only; statement unchanged
