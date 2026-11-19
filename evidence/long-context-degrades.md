---
name: More context lowers accuracy
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: reading-is-a-stage, as: evidence+}
  - {to: measure-effective-context-length, as: evidence+}
aliases: [context rot]
---
A model reads worse as irrelevant material around the evidence grows, even when everything fits in the window. This holds for what a memory system retrieves too: more retrieved items can hurt.

## Sources
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval long-context GPT-4o fell about 30% from oracle to the S haystack
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench multi-hop conflict resolution solvable at 6K, fails at 32K
- notes/items/arxiv-org-abs-2603-23231.md: PERMA scores fall between right-after and end-of-history checkpoints; raising retrieval top-k from 10 to 20 hurts memory systems, helps only RAG
- notes/items/arxiv-org-abs-2605-20926.md: MemConflict scores fall with history length, inserted distractors and the distance between conflicting memories
- notes/items/anthropic-com-engineering-effective-context-engineering-for-ai-agents.md: Chroma context-rot report via the post: across 18 models, focused LongMemEval prompts of about 300 tokens beat full ones of about 113k for every model; in needle tests, distractors hurt and four hurt more than one
- notes/items/gh-xiaowu0162-longmemeval.md: repo study restating the abstract's about 30% loss; not rechecked
- notes/items/arxiv-org-abs-2606-19380.md: ClayBuddy padded context with CPython files; instruction-following then failed in 56/100 and 70/100 samples, mostly synthetic transcripts
- notes/items/gh-chroma-core-context-rot.md: recounted GPT-4.1 results: 267 of 306 LongMemEval questions right with only relevant turns, 191 with the full history; one needle pair fell from 11 of 11 at 5k tokens to 2 at 10k
- conflicts with: no-dilution-loss-to-100k-tokens

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b1: refined with MemoryAgentBench; statement unchanged, adds that multi-step reasoning over the context degrades fastest
- 2026-11-15 b2: refined with PERMA; statement extended from the full window to retrieved context, since memory systems decay the same way as unrelated material or retrieved items grow
- 2026-11-15 s1: supports relation retargeted from small-always-loaded-layer to its new parent keep-loaded-context-small
- 2026-11-15 b3: refined with MemConflict; statement unchanged; distance between related items is a further factor
- 2026-11-16 s2: moved from concepts/ to evidence/ as a finding attached to keep-loaded-context-small, reading-is-a-stage (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b58: Sources line from Anthropic's context engineering post (Chroma report); statement unchanged
- 2026-11-17 b69: attached the LongMemEval repo study
- 2026-11-17 b73: Sources line from ClayBuddy
- 2026-11-17 b81: Sources line from Chroma's context-rot repo; statement unchanged
- 2026-11-18 b158: conflicts-with line to no-dilution-loss-to-100k-tokens added; statement unchanged
- 2026-11-18 f-assess: attached to measure-effective-context-length as evidence+ (assessment item 2); accuracy fell as irrelevant context grew within the window, so usable length on a workload sits below the advertised window; existing attachments kept, as the finding still bears on them
