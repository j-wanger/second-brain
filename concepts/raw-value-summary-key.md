---
name: Store raw text; use summaries only to find it
aliases: [summary as key, raw as value]
kind: pattern
parent: derived-knowledge-checkable-against-origin
theme: agent-memory
hubs:
  - {hub: derived-memory-drifts, role: primary}
  - {hub: memory-recall-misses, role: also}
relations:
  - {to: keep-loaded-context-small, type: supports, why: index points to content rather than replacing it}
---
In retrieval, return the raw text. Summaries and extracted facts lose information, so they serve only as extra keys that lead back to it.

## Implementations
- notes/items/gh-kunchenguid-backpass.md: transcripts are distilled by code (turns verbatim, one line per tool call, outputs truncated, secrets redacted) and the raw path is appended as an escape hatch; 96-99% reduction claimed, unverified
- notes/items/gh-litmeb-raw-rag.md: raw history cut into 256-token windows with 32-token overlap, embedded, with no model extraction or summarizing at ingest
- bound: notes/items/gh-championswimmer-pi-context-prune.md: summaries built from each result's first 2000 characters can miss late evidence such as a failing assertion, and the agent may not query the original back (inferred risk)
- bound: notes/items/arxiv-org-abs-2610-30755.md: the authors say rebuilding state from raw windows depends on reader strength, so weaker readers may need more structure (second half the note's inference, unmeasured)
- sources/repos/china-qijizhifeng__agentic-harness-engineering.md: the AHE repo study: a debugger distils over 10M trace tokens per iteration into reports the editor reads as the content; raw traces are a rare fallback (the case to avoid; unmeasured)
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval keys built from raw text plus extracted user facts beat facts alone; summary values lost accuracy
- notes/items/arxiv-org-abs-2604-25850.md: the harness optimizer reads a benchmark overview and per-task reports distilled from traces, with raw and cleaned traces kept for drill-down (unmeasured)
- notes/items/arxiv-org-abs-2610-34073.md: proposed fix: keep a recovery path, retrieving from raw history alongside memory and reranking jointly (unmeasured)
- +7 more like these: notes/items/gh-championswimmer-pi-context-prune.md; notes/items/gh-xiaowu0162-longmemeval.md; notes/items/cognition-com-blog-swe-grep.md; sources/repos/Litmeb__RAW-RAG.md; sources/repos/headroomlabs-ai__headroom.md; sources/repos/icip-cas__LiveMCPBench.md; sources/repos/jennyzzt__dgm.md
- notes/items/gh-championswimmer-pi-context-prune.md: a pruner drops raw tool results from the assembled request, keeps the tool-call blocks, and leaves short summaries ending in refs that a query tool resolves to the original (unmeasured)
- notes/items/gh-xiaowu0162-longmemeval.md: the repo can add extracted user facts as a separate key, merge them into the original key, or replace it; the paper finds fact-augmented keys help
- notes/items/cognition-com-blog-swe-grep.md: a retrieval subagent returns paths and line ranges, not a free-form summary, which is hard to grade (unmeasured)
- sources/repos/Litmeb__RAW-RAG.md: second study of the same repo: 128 cosine candidates over raw windows, cross-encoder rerank to 15, optional chronological order for the reader
- sources/repos/headroomlabs-ai__headroom.md: content handed between agents is stored once and served compressed by default, the original only on request (contrary default, unmeasured)
- sources/repos/icip-cas__LiveMCPBench.md: an offline model writes a short summary of each tool server; the summary is embedded beside the raw description as a second key, and retrieval returns the tools themselves (unmeasured)
- sources/repos/jennyzzt__dgm.md: the Polyglot meta-prompt says not to build error-parsing tools but to hand raw error messages to the agent (unmeasured)

## History
- 2026-11-15 b1: created from LongMemEval, partial overlap with derived-knowledge-checkable-against-origin
- 2026-11-15 b2: relation added to note-what-the-record-lacks (partial overlap)
- 2026-11-15 s1: overlaps turned into parent derived-knowledge-checkable-against-origin; sibling overlap with note-what-the-record-lacks dropped (shared part is the parent); project content moved to consumption layer
- 2026-11-16 s2: hub review v2 applied (signed off): hub derived-memory-drifts, also memory-recall-misses
- 2026-11-16 b11: verbatim-rag-matches-memory-systems attached (MemDelta); statement unchanged
- 2026-11-16 b17: refined with Agentic Harness Engineering; statement unchanged
- 2026-11-16 b18: summaries-lost-behavior-signal (evidence+) attached from the act-context study; statement unchanged
- 2026-11-16 b18: compressed-output-broke-exact-edits (evidence+) attached from Token Reduction Is Not Cost Reduction; statement unchanged
- 2026-11-16 b18: verbatim-memory-matched-typed-pipeline (evidence+) attached from DreamBench-SWE; statement unchanged
- 2026-11-16 b30: each-fixed-context-policy-fails (evidence+) attached from Context Language Models; statement unchanged
- 2026-11-16 b31: refined with backpass; statement unchanged
- 2026-11-16 b40: refined with Memory Tax; raw-rag-beat-memory-systems, memory-construction-lost-facts, memory-needs-more-retrieval-rounds and distilled-lessons-below-no-memory (evidence+) and experiential-memory-beat-raw-on-tau2 (evidence-) attached; statement unchanged (signed off; scoping it is left to the owner)
- 2026-11-16 b51: viewer-returns-line-ranges (technique) attached from SWE-Edit; statement unchanged
- 2026-11-16 b51: handoff-view-failure-modes (evidence+) attached from Handoff Debt; statement unchanged
- 2026-11-16 b51: trajectory-summary-hurt-monitor (evidence+) attached from Fail-Fast, Restart-Smart; statement unchanged
- 2026-11-16 b52: evidence attached from the failure-memory study; statement unchanged
- 2026-11-16 f-b52: failure-memory-arms-on-retry moved to verbal-reflection-on-failure (verifier b52, log 7864): retry memory, not retrieval; statement unchanged
- 2026-11-16 b59: refined with pi-context-prune; statement unchanged
- 2026-11-16 b60: refined with RAW-RAG; raw-windows-beat-extracted-memory and naive-raw-rag-first-in-six-of-seven attached; statement unchanged
- 2026-11-16 b64: memory-systems-differ-in-coverage (evidence+) attached from the RAW-RAG paper note; statement unchanged
- 2026-11-17 b69: refined with the LongMemEval repo; statement unchanged
- 2026-11-17 f-b64: bound from the RAW-RAG paper (verifier b64, missed item): the authors' stated limit that state reconstruction depends on reader strength; statement unchanged
- 2026-11-17 b72: governed-cards-beat-raw-fix-records (evidence-) attached from MemGovern; statement unchanged
- 2026-11-17 b81: refined with Cognition's SWE-grep post; statement unchanged
- 2026-11-17 b98: refined with a second RAW-RAG repo study; freeze-full-chunks-reembed-tail (technique) attached; statement unchanged
- 2026-11-17 f-b98: freeze-full-chunks-reembed-tail detached (verifier b98, log 14205): indexing cost is not returning raw text; statement unchanged
- 2026-11-17 b116: distilled-observations-help-only-added (evidence+) attached from the Basic Memory repo note; statement unchanged
- 2026-11-17 b118: refined with the pi-context-prune repo study; statement unchanged
- 2026-11-17 b118: refined with the AHE repo study; statement unchanged
- 2026-11-17 f-b118: pi-context-prune repo line removed (verifier b118: the b59 note line already holds the same pruner design); statement unchanged
- 2026-11-17 f-b118: AHE line marked the case to avoid (verifier b118: the distilled report is read as the content and raw traces a rare fallback, the opposite of this idea); statement unchanged
- 2026-11-17 b130: refined with the headroom repo study; statement unchanged
- 2026-11-17 b131: Implementations line from the Memory Tax repo study; raw-plus-memory-rerank-cut-tax attached
- 2026-11-17 b132: refined with the LiveMCPBench repository; statement unchanged
- 2026-11-17 b133: fact-extraction-rewrote-exact-token (evidence+) attached from the DreamBench-SWE repo study; statement unchanged
- 2026-11-17 b133: refined with the DGM repo study; statement unchanged
- 2026-11-18 b136: refined twice with the backpass repo study (distiller design, claimed reduction); statement unchanged
- 2026-11-18 f-b131: hexuan21__MemoryTax line removed (verifier b131, log 18108): the three sources of tax are the paper's measured findings already stored as memory-construction-lost-facts, memory-needs-more-retrieval-rounds and cross-model-memory-dropped-more (all in candidates_checked), so restating them as an unmarked Implementations line stores one item twice in two kinds
- 2026-11-18 f-b133: jennyzzt__dgm line removed (verifier b133, log 18386): the source advises against building error-parsing tools so the agent analyses raw errors itself, which is not retrieval; the resolver chose this idea only because the better fit was at its cap
- 2026-11-18 f-b136: kunchenguid__backpass distill.js line removed (verifier b136, log 18708): the earlier note line already holds code distillation with the raw path appended
- 2026-11-18 f-b136: kunchenguid__backpass reduction-claim line removed (verifier b136, log 18709): the earlier note line already records the unverified 96-99% claim
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-23 b177: raw-memory-led-synthesis-pilot (evidence+) attached from DreamBench-SWE; statement unchanged
