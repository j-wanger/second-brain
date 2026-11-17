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
- notes/items/gh-rtk-ai-rtk.md: an agent-facing note says condensed output is complete and to bypass it only when empty, contradicting the exit code or garbled, possibly hiding the symptom a fix needs (inferred; the case to avoid)
- bound: notes/items/nx-dev-docs-concepts-sync-generators.md: a freshness check on generated files is honest only when the generator is deterministic across machines; otherwise it flaps, as in Nx's Docker-only drift
- notes/items/dev-to-rulestack-claudemd-rule-vs-pretooluse-hook-both-held-5-of-5-then-the-user.md: mark a rule tool-held only after reading the tool's code and a test of its real entry point; the author's prose claimed guards that never shipped
- notes/items/gh-nodejs-node-pull-65562.md: an agent helped triage flaky tests, and every count it posted is re-checkable from the linked reports
- +6 more like these: notes/items/earendil-com-posts-compaction-in-pi.md (grading reads the raw session file, never the compaction summary, unmeasured); notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md (editor reads unverified LLM trace digests before raw traces, case to avoid); notes/items/gh-langfuse-langfuse.md; notes/items/gh-akitaonrails-ai-memory.md; notes/items/gh-basicmachines-co-basic-memory.md; notes/items/gh-ark0n-codeman.md (fix in one copy only; avoid)
- notes/items/gh-re-cinq-shift-log.md: attaches the agent conversation that produced each commit to that commit as git notes, shared through normal push and pull
- notes/items/arxiv-org-abs-2608-25202.md: names two drifts between spec and code, implementation drift while building and spec decay after later changes; a consistency check finds the disagreement but cannot say which side is wrong (unmeasured)
- notes/items/gh-garrytan-gbrain.md: skill routing reads each skill's frontmatter triggers; the resolver table is only a readable copy, not the routing source (unmeasured)
- notes/items/gh-tigerless-labs-agent-memory.md: memory lives as one Markdown file per item; the full-text index is a cache, and a test pins that deleting and rebuilding it works
- notes/items/gh-zhen-bo-smell-check.md: dismissed audit findings stay in the record with a removal reason, so the auditor's dismissals can be checked later (unmeasured)
- notes/items/github-blog-ai-and-ml-github-copilot-building-an-agentic-memory-system-for-githu.md: naming staleness, not retrieval, as the memory problem, the builders rejected an offline curation service and moved the check to read time
- notes/items/anthropic-com-engineering-managed-agents.md: the session event log is not the context window; the harness reads positional slices, and compaction applies only on the way into the window, so the log is never replaced (unmeasured)
- notes/items/gh-anthropics-claude-code-issues-92264.md: a harness's state files (in-flight counters, last-activity time) were wrong after the session settled; read liveness from the transcript, their origin
- notes/items/gh-yzhao062-agentpile.md: agentpile normalizes many agent-trace datasets into one record and never invents what the source did not record; a config with no execution becomes its own record, not a trajectory with invented steps (unmeasured)
- notes/items/go-dev-s-generatedcode.md: Go defines a generated file as one that can be deleted and regenerated with zero diff; its DO NOT EDIT line is a claim, regenerate-and-diff the evidence (unmeasured)
- notes/items/gh-gastownhall-beads.md: Beads has a cheap model summarize issues closed over 30 or 90 days, keeping a snapshot first (unmeasured)
- notes/items/gh-automazeio-ccpm.md: task state kept both in local frontmatter and in issues, synced by hand with neither as origin, drifts (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2510-24702.md: keep raw agent logs beside any normalized copy, since normalization rewrites tool names, arguments and duplicate call ids and loses audit and contamination evidence (unmeasured)
- notes/items/harborframework-com-docs-trajectory-format.md: one interchange record per agent run, converted from each agent's native log after the run by 30 adapters; native entry ids stay in an extra field, pointing back to the source log
- notes/items/arxiv-org-abs-2602-20426.md: a model rewriting tool descriptions from the schema may invent value ranges the server does not enforce, and their precision was not measured; a wrong constraint steers the agent confidently wrong (unmeasured)
- notes/items/arxiv-org-abs-2611-02383.md: copies of one rule kept in two instruction files drift apart, mostly by scope, so keep one source per rule (the note's rule)
- notes/items/docs-github-com-en-repositories-working-with-files-managing-files-customizing-ho.md: keep one list of generated paths and have every guard read it; a second copy in another config file would drift (unmeasured)
- notes/items/harborframework-com-docs-trajectory-format.md: one interchange record per agent run, converted from each agent's native log after the run by 30 adapters; one adapter keeps the native entry ids in an extra field, pointing back to the source log
- notes/items/agent-trace-dev.md: Agent Trace, an open data spec, records per line range whether a human or AI wrote it, with the model ID and a link to the conversation; storage, rebase and merge are left open (unmeasured)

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
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 2 lane count line(s) merged into one
- 2026-11-16 m-b39: rtk line (fix lane) moved up to the 8th counted slot and the b39 Nx bound line moved below it (27 words, uncounted); lane count line rebuilt from the fix-lane entries plus b42's 2607-03100, restoring codeman's 'avoid)' lost in the code merge; statement unchanged
- 2026-11-16 b44: refined with the rulestack rule vs hook post; statement unchanged
- 2026-11-16 b46: refined with Node PR 65562; statement unchanged
- 2026-11-16 f-b42: 2607-03100 entry removed (verifier b42, log 5912): a judge citing paths code resolves is quote-bound-judgment; that idea is at its 250-word cap, so the entry is held only in the log; statement unchanged
- 2026-11-16 f-fix-b43: the 2607-03100 entry now sits on quote-bound-judgment as its 9th, uncounted line (verifier fix-b43, log 6880); statement unchanged
- 2026-11-16 b51: fact-fields-plus-checked-model-notes (technique) attached from Handoff Debt; statement unchanged
- 2026-11-16 b52: evidence attached from Skill Dreaming; statement unchanged
- 2026-11-16 f-b47: refined with the shift-log study (verifier b47, log 6940: the b47 line was logged but never written); statement unchanged
- 2026-11-16 m-b51: validate-examples-against-specs (technique) moved from the dropped pair-guides-with-sensors (b54 lane attached it after the f-b48 drop): guide examples derived from specs are checked against them; statement unchanged
- 2026-11-16 b56: refined with the spec-driven development study; statement unchanged; specs-rarely-reviewed-or-revised attached
- 2026-11-16 f-b54: mirrored-detector-thresholds-drifted (evidence+) attached, split from committed-copies-drifted (verifier b54, log 8149); statement unchanged
- 2026-11-16 f-m-b51: validate-examples-against-specs moved to enforce-advice-at-action-points (verifier m-b51, logs 8338, 8342): the m-b51 reading that the examples derive from the specs is not in the source; statement unchanged
- 2026-11-16 b60: refined with gbrain; summary-over-append-only-timeline attached; statement unchanged
- 2026-11-16 b61: refined with tigerless-labs/agent-memory; statement unchanged
- 2026-11-16 f-b57: refined with smell-check's removal reason on dismissed findings, moved from raw-findings-kept-before-grouping (verifier b57, log 8766); statement unchanged
- 2026-11-16 b63: refined with GitHub's Copilot memory post; flag-memories-citing-missing-paths (technique) attached; statement unchanged
- 2026-11-16 b64: refined with Anthropic's Managed Agents post; statement unchanged
- 2026-11-16 b64: run-record-in-its-commit (technique) attached from the datalad run manual; statement unchanged
- 2026-11-16 b65: refined with the Claude Code idle-session park issue; statement unchanged
- 2026-11-17 b69: refined with agentpile; statement unchanged
- 2026-11-17 b71: refined with Go's generated-code convention; statement unchanged
- 2026-11-17 b72: refined with Beads; statement unchanged
- 2026-11-17 b73: refined with the CCPM repo study; statement unchanged
- 2026-11-17 b74: store-one-direction-derive-reverse (technique) attached from tk (wedow/ticket); statement unchanged
- 2026-11-17 b74: evidence-backed-map-validator (technique) attached from RIG; statement unchanged
- 2026-11-17 b76: refined with the Agent Data Protocol repo; statement unchanged
- 2026-11-17 b78: refined with Harbor's ATIF; mark-context-changes-in-trajectory (technique) attached; statement unchanged
- 2026-11-17 b80: refined with Trace-Free+; statement unchanged
- 2026-11-17 b81: refined with the instruction-file template study; divergent-copies-differ-in-scope (evidence+) attached; statement unchanged
- 2026-11-17 b82: refined with the GitHub linguist-generated docs study; regen-all-then-clean-tree (technique) attached; statement unchanged
- 2026-11-17 f-b78: verifier b78 (log 11914): Harbor line says only one adapter is shown keeping native ids, not all 30; statement unchanged
- 2026-11-17 b83: refined with the Agent Trace spec; statement unchanged
- 2026-11-17 f-b83: git-notes-attribution-loses-records attached as evidence- (verifier b83, log 12702); statement unchanged
