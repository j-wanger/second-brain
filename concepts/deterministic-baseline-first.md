---
name: "Deterministic first: code before model judgment"
aliases: [rule before LM, deterministic first]
kind: principle
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations: []
---
Where code can do a step, use code rather than model judgment. Build the rule-based version first and add a model call only if it beats that baseline; where both run, cheap code checks gate the paid model step.

## Implementations
- notes/items/arxiv-org-abs-2409-07429.md: AWM rule-based workflow induction (dedupe by action sequence) nearly tied LM induction on one benchmark
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning: plain embedding retrieval (0.630) beat LLM reranking (0.598) and LLM rewriting of memories (0.608)
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros commit gate runs version coherence, syntax and hermetic tests before any paid reviewer is called
- notes/items/gh-hamelsmu-evals-skills.md: evals-skills: per failure category, fix it directly first, then prefer a code check over an LLM judge
- notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md: Stripe's blueprints are code state machines where linting and pushing are plain code nodes and only implement and fix steps are agent loops; known CI failure types get code autofixes before the agent sees anything (unmeasured)
- notes/items/testdesiderata-com.md: a test linter checks six or seven of twelve test properties with static pattern rules and sends only the subjective two to a model reviewer; the rules are proxies that can punish legitimate tests (unmeasured)
- notes/items/anthropic-com-engineering-equipping-agents-for-the-real-world-with-agent-skills.md: skills ship deterministic work as scripts the agent runs, not reads; their output enters context, their source does not, since code is cheaper and more repeatable than token generation (unmeasured)
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: code quality of passing agent code is scored by deterministic metrics, since model judges gave random-looking scores whose preferences flipped under renaming (unmeasured)

## History
- 2026-11-15 b1: created from AWM, partial overlap with deterministic-memory-validator
- 2026-11-15 b2: refined with Memory Transfer Learning; statement unchanged; a second case where the added model step lost to the simpler one
- 2026-11-15 s1: widened from "order to try methods in" to "deterministic first" generally, so deterministic-memory-validator becomes its child; project content moved to consumption layer
- 2026-11-15 b3: refined with Ouroboros; statement adds ordering: code checks gate the model step
- 2026-11-16 s2: hub review v2 applied (signed off): hub wasted-model-calls
- 2026-11-16 b4: refined with evals-skills; statement unchanged
- 2026-11-16 b6: refined with Darwin Godel Machine; statement unchanged; validity-gate-before-scoring attached
- 2026-11-16 f6: DGM line removed; the same technique is the evidence item validity-gate-before-scoring (verifier b6: one outcome per item)
- 2026-11-16 b7: refined with Stripe's Minions posts; statement unchanged
- 2026-11-16 b10: refined with Test Desiderata; statement unchanged
- 2026-11-16 b10: refined with Anthropic's Agent Skills post; statement unchanged
- 2026-11-16 b10: bm25-beat-most-neural-zero-shot (evidence+) attached from BEIR; statement unchanged
- 2026-11-16 b11: refined with Measuring Code Sloppiness; statement unchanged
