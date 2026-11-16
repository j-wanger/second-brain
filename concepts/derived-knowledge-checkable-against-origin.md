---
name: Derived knowledge must be checkable against its origin
aliases: [raw record stays the source of truth]
kind: principle
parent: null
hubs:
  - {hub: derived-memory-drifts, role: primary}
relations: []
---
Anything derived, such as a note, summary or view, points back to its origin and never replaces it, so it can be checked and corrected later, not only when written.

## Implementations
- Article: a wrong note was fixed against the transcript
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse repo recomputes its 675 published numbers from raw per-task rows in CI
- notes/items/gh-coldteadotai-abide.md: Abide's compiled rubric quotes each rule's source line and hashes the source files; a changed hash asks for a recompile
- notes/items/gh-earendil-works-pi.md: pi sessions are append-only JSONL trees; compaction adds a summary entry and the original entries stay in the file (unmeasured)
- notes/items/gh-openai-openai-agents-python.md: two-phase memory consolidates rollouts into an always-loaded summary, a grep-able handbook, skills and rollout summaries, with raw rollouts kept as immutable evidence (unmeasured)
- notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md: the README and a config comment contradicted the code on how submit works; the note checked the code, which won (the case to avoid)
- notes/items/arxiv-org-abs-2608-20664.md: an append-only raw episode log beside a derived store with provenance, scope and status; maintenance never touches raw evidence (unmeasured; the pipeline did not beat a verbatim store)
- +7 more like these: notes/items/earendil-com-posts-compaction-in-pi.md (grading reads the raw session file, never the compaction summary, unmeasured); notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md (editor reads unverified LLM trace digests before raw traces, case to avoid); notes/items/gh-langfuse-langfuse.md; notes/items/gh-akitaonrails-ai-memory.md; notes/items/gh-basicmachines-co-basic-memory.md; notes/items/gh-ark0n-codeman.md (fix in one copy only; avoid); notes/items/gh-rtk-ai-rtk.md (condensed output called complete; avoid, inferred)
- bound: notes/items/nx-dev-docs-concepts-sync-generators.md: a freshness check on generated files is honest only when the generator is deterministic across machines; otherwise it flaps, as in Nx's Docker-only drift
- +8 more like these: notes/items/earendil-com-posts-compaction-in-pi.md (grading reads the raw session file, never the compaction summary, unmeasured); notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md (editor reads unverified LLM trace digests before raw traces, case to avoid); notes/items/gh-langfuse-langfuse.md; notes/items/gh-akitaonrails-ai-memory.md; notes/items/gh-basicmachines-co-basic-memory.md; notes/items/gh-ark0n-codeman.md (fix in one copy only; avoid); notes/items/gh-rtk-ai-rtk.md (condensed output called complete; avoid, inferred); notes/items/arxiv-org-abs-2607-03100.md (judge sees only the recorded trace)
- notes/items/gh-rtk-ai-rtk.md: an agent-facing note says condensed output is complete and to bypass it only when empty, contradicting the exit code or garbled, possibly hiding the symptom a fix needs (inferred; the case to avoid)
- +6 more like these: notes/items/earendil-com-posts-compaction-in-pi.md (grading reads the raw session file, never the compaction summary, unmeasured); notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md (editor reads unverified LLM trace digests before raw traces, case to avoid); notes/items/gh-langfuse-langfuse.md; notes/items/gh-akitaonrails-ai-memory.md; notes/items/gh-basicmachines-co-basic-memory.md; notes/items/gh-ark0n-codeman.md (fix in one copy only; avoid)

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b2: refined with the memory-collapse study (reported numbers checked against raw rows in CI; statement unchanged); derive-from-raw-not-prior-summaries placed as child
- 2026-11-15 s1: added "and never replaces it" so raw-value-summary-key and note-what-the-record-lacks become children (their overlaps both named the raw record as the source of truth); project content moved to consumption layer
- 2026-11-15 b3: quote-bound-judgment placed as child (TellOnce)
- 2026-11-16 s2: hub review v2 applied (signed off): hub derived-memory-drifts
- 2026-11-16 b5: refined with Abide; statement unchanged; a source hash detects when the derived copy is out of date
- 2026-11-16 b7: refined with pi; statement unchanged
- 2026-11-16 b14: committed-copies-drifted (evidence+) attached from Taskmaster; statement unchanged
- 2026-11-16 b14: refined with the OpenAI Agents SDK; statement unchanged
- 2026-11-16 b14: refined with rtk; statement unchanged
- 2026-11-16 b15: refined with the SWE-agent review_on_submit_m study; statement unchanged
- 2026-11-16 b15: unsourced-constraint-diff (technique) attached from OpenAI's compaction-summary misalignment reports; statement unchanged
- 2026-11-16 b18: refined with DreamBench-SWE; statement unchanged
- 2026-11-16 b20: rederive-flags-at-read (technique) attached from the token-waste paper; statement unchanged
- 2026-11-16 b20: refined with How Compaction Works in Pi; statement unchanged
- 2026-11-16 b21: refined with the AHE repo (counted line); statement unchanged
- 2026-11-16 b21: hash-check-copied-grader-code (technique) attached from SWE-sweep; statement unchanged
- 2026-11-16 b22: refined with Langfuse (counted line); statement unchanged
- 2026-11-16 b23: trajectory-rewritten-every-step (technique) attached from mini-swe-agent; statement unchanged
- 2026-11-16 b31: memory-citations-checked-before-use (technique) attached from the Copilot Memory docs; statement unchanged
- 2026-11-16 b31: refined with ai-memory (counted line); statement unchanged
- 2026-11-16 b31: refined with Basic Memory (counted line; one older gloss shortened for room, wording only); statement unchanged
- 2026-11-16 b36: refined with Codeman (counted line); ask-the-runner-what-it-collects (technique) attached; one older gloss shortened for room, wording only; statement unchanged
- 2026-11-16 b38: dangling-marker-fails-build (technique) attached from StrictDoc; statement unchanged
- 2026-11-16 f-b31: earendil counted-entry gloss gets back 'file' (verifier b31, log 4081: the b31 refine edited another source's gloss); rtk line reworded one word shorter for room, content kept; statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: self-rewriting-generation-test and regenerate-to-temp-and-compare (technique) attached from matklad's self-modifying code post; statement unchanged
- 2026-11-16 b39: bounded with the Nx sync generators docs; dry-run-overlay-drift-check (technique) attached; statement unchanged
- 2026-11-16 b40: summary-plus-link-trailer (technique) attached from public-inbox; statement unchanged
- 2026-11-16 b42: refined with Flow-A11y (counted line); statement unchanged
- 2026-11-16 f-m-b35: rtk entry unfolded back to its full line (verifier m-b35, log 5372); count +7 to +6; statement unchanged
