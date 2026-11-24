---
name: How the agent reads what it retrieved is its own stage
aliases: []
kind: principle
parent: memory-index-retrieve-read
theme: context-engineering
hubs:
  - {hub: memory-recall-misses, role: primary}
  - {hub: context-budget, role: also}
relations: []
---
Retrieving the right item does not mean using it: irrelevant neighbours can mislead, and more retrieved items can hurt. How the agent reads retrieved material (filter it, note each item, allow "nothing relevant") is a design choice of its own.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval long-context GPT-4o fell about 30% from oracle to the S haystack
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench multi-hop conflict resolution solvable at 6K, fails at 32K
- notes/items/arxiv-org-abs-2603-23231.md: PERMA scores fall between right-after and end-of-history checkpoints; raising retrieval top-k from 10 to 20 hurts memory systems, helps only RAG
- notes/items/arxiv-org-abs-2605-20926.md: MemConflict scores fall with history length, inserted distractors and the distance between conflicting memories
- notes/items/neurips-cc-virtual-2026-169590.md: a repair-memory system retrieves rarely, verifies the top candidate with a second model and injects nothing by default, claiming selection and abstention decide whether memory helps
- notes/items/cognition-com-blog-swe-grep.md: SWE-grep scores retrieval by F0.5, weighting precision over recall, on the stated belief that context pollution costs more than missing some context (unmeasured)
- sources/repos/eous__turnstone-memory.md: for proactive memory injection a reranker's payoff is a score floor, since BM25 always returns something and its scores do not compare across queries; only the floor lets injection send nothing (unmeasured)
- sources/repos/tobi__qmd.md: the skill says snippets are only leads: fetch the full source and answer from it with path or docid citations (unmeasured)
- +2 more like these: notes/items/arxiv-org-abs-2410-10813.md; notes/items/neurips-cc-virtual-2026-169590.md
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval reading step uses Chain-of-Note, one extra call per chunk
- notes/items/neurips-cc-virtual-2026-169590.md: the note's design rule: a memory gate that can abstain logs its reject rate, so a null result shows whether the gate does anything (unmeasured)

## History
- 2026-11-16 s2: created in hub review v2 (signed off); sources taken from its attached evidence
- 2026-11-16 b11: each-experience-form-adds-a-failure and similar-distractors-hurt-picking (evidence+), retrieval-diagnostics-diverge-from-success (evidence-) attached; statement unchanged
- 2026-11-16 b18: memory-systems-hurt-by-volume (evidence+) attached from VibeMemBench; statement unchanged
- 2026-11-16 b22: chunk-transcript-with-task-header (technique) attached from METR inspect-agents; statement unchanged
- 2026-11-16 b30: retrieved-skills-below-no-skill (evidence+) attached from the skills-in-the-wild benchmark; statement unchanged
- 2026-11-16 b30: inline-text-cut-file-reads (evidence+) attached from the LSP-versus-grep study; statement unchanged
- 2026-11-16 b30: delivered-memory-rarely-acted-on (evidence+) attached from MemUse; statement unchanged
- 2026-11-16 b30: unopened-distractor-check (technique) attached from LangChain's Evaluating Skills; statement unchanged
- 2026-11-16 b31: distractor-skill-cost-points (evidence+) attached from the SkillsBench repo; statement unchanged
- 2026-11-16 b36: repo-context-lowered-review-f1 (evidence+) attached from AACR-Bench; statement unchanged
- 2026-11-16 f-b62: memory-gate reject-rate line moved here from log-whether-policy-fired (verifier b62, log 9626); statement unchanged
- 2026-11-17 b74: correct-graph-shallow-traversal attached as evidence+ from RIG; statement unchanged
- 2026-11-17 b81: ranked-shortlist-primacy-bias (evidence+) attached from the enterprise tool-routing paper; statement unchanged
- 2026-11-17 b81: refined with Cognition's SWE-grep post; statement unchanged
- 2026-11-17 b98: judge-history-head-tail-summary (technique) attached from METR inspect-agents; statement unchanged
- 2026-11-17 b116: dated-title-restored-relative-dates (evidence+) attached from the Basic Memory repo note; statement unchanged
- 2026-11-17 b123: Implementations line from the turnstone-memory repo study
- 2026-11-17 b125: summarize-retrieved-memory-against-task (technique) attached from the PAHF repo study; statement unchanged
- 2026-11-18 f-b134: memory-gate-required-reads-and-citations detached and dropped; the gate bundled four changes and counts full reads as a pass criterion, so it credits nothing to reading (verifier b134, log 18479); statement unchanged
- 2026-11-18 b160: Implementations line from the qmd repo study; statement unchanged
- 2026-11-16 p: owner accepted proposal reading-is-a-stage@f-b158; statement replaced
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-23 b177: hybrid-memory-low-precision-fewer-repeats (mixed) attached from DreamBench-SWE; statement unchanged
- 2026-11-23 b177: reader-wrong-with-complete-evidence (evidence+) attached from gbrain; statement unchanged
