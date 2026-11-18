---
name: Give the ingredient perfectly to find the ceiling
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
aliases: [oracle control, ground-truth memory arm, upper bound]
---
The rung is the ingredient supplied perfectly. If even perfect content adds little, the bottleneck is applying it, and improving the element is wasted work.

## Sources
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 groundtruth backend hands the agent the true preference text beside null, full-context, rewrite and RAG arms
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval oracle setting gives the reader only the evidence sessions
- notes/items/arxiv-org-abs-2607-09691.md: act-context study gives the gold patch's files as oracle edit locations, so only the code representation varies across arms
- notes/items/arxiv-org-abs-2607-24882.md: seed pilot arms none, random non-gold, three retrievers and oracle gold, with tool calls and read tokens fixed
- notes/items/arxiv-org-abs-2603-25226.md: WebTestBench hands the detection agent the gold checklist, separating what to test from whether it can check
- sources/repos/KaiserWhoLearns__ReasoningEffortLLM.md: an oracle router picks per instance the cheapest effort that solved it, a bound on what per-instance effort routing can save, not a policy
- sources/repos/friedrichor__WebTestBench.md: defect_detection_based_gold.py gives the gold item descriptions only, so the agent infers actions and expected behavior; scoring aligns by checklist order

## History
- 2026-11-15 b3: created from VitaBench 2.0 as a child of ablation-ladder; LongMemEval's oracle setting, already cited in long-context-degrades, added as a second instance
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to ablation-ladder (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 f-b18: act-context study added as a source, moved from separate-retrieval-from-use (verifier b18: an oracle arm, not an unmeasured instance)
- 2026-11-16 b30: Sources line from Agent Retrieval Bench; statement unchanged
- 2026-11-16 b55: Sources line added, from the WebTestBench paper note
- 2026-11-17 b97: Sources line from the ReasoningEffortLLM repo
- 2026-11-17 b125: Sources line added from the WebTestBench repo study
