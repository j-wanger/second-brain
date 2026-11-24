---
name: "When memories disagree, pick the one fit for the query"
aliases: [memory conflict types, fitness for use, dynamic / static / conditional conflict]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: one-hypothesis-per-quantity, type: overlaps, why: "shared: a stored claim holds only for its condition; differs: that one sets how finely a learner stores what it does not yet know"}
  - {to: abstain-when-unsupported, type: supports, why: an unresolved conflict is a case to flag rather than answer confidently}
  - {to: append-only-memory, type: supports, why: keeping all versions lets a later check choose among them}
  - {to: state-precedence-between-instruction-files, type: overlaps, why: "both choose among stored guidance that disagrees; that idea covers instruction files loaded together, ranked by stated precedence"}
---
A stored memory is valid for a query only if it is current, true and applies to the query's condition. Newest-wins is right only for real updates; a later false claim must not overwrite a fact, and conditional values coexist.

## Implementations
- notes/items/arxiv-org-abs-2605-20926.md: MemConflict plants dynamic (true update), static (false later claim) and conditional (value per condition) conflicts, and scores whether systems notice them
- notes/items/arxiv-org-abs-2606-30306.md: always-on survey's skill shadowing: a stored procedure that once worked is reused after the goal changed, without re-testing (applicability lost)
- notes/items/docs-github-com-en-copilot-concepts-agents-copilot-memory.md: seeded wrong memories were corrected by citation checks and votes, reported only qualitatively on a simulated pool
- notes/items/gh-basicmachines-co-basic-memory.md: recall is filtered by repository metadata so one checkout never sees another branch's notes, keeping memories to the query's condition (unmeasured)
- notes/items/gh-openclaw-openclaw.md: user directives are dated and marked active or superseded, superseded in place rather than appending a contradiction (unmeasured)
- notes/items/gh-homy-xu-memtrace.md: MemTrace stamps each memory with a content hash of the workspace it came from and restores it only at that revision, or labels it historical; no results published (unmeasured)
- notes/items/liao-gg-blog-agents-dont-need-memory.md: transcript-replay memory ranks snippets by similarity, which is not currency, so an old decision and its replacement both surface and the past is treated as true while the code moves on (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a recalled memory is background, true when written; any file, function or flag it names is re-checked to still exist before it is recommended (unmeasured)
- +7 more like these: sources/repos/QoderAI__better-harness.md; sources/repos/TaoZhen1110__MemConflict.md; sources/repos/aerovato__operator-memory.md; sources/repos/basicmachines-co__basic-memory.md; sources/repos/getzep__graphiti.md; sources/repos/rsi-gear__gear.md
- sources/repos/QoderAI__better-harness.md: memory ranks below current instructions and verified state as a recall lead; a conflict keeps the current source and records stale-or-conflicting rather than merging (unmeasured)
- sources/repos/TaoZhen1110__MemConflict.md: the benchmark's README splits tests into dynamic (current state after true updates), static (stable facts despite later false contradictions) and conditional (condition-value pairs) conflicts
- sources/repos/aerovato__operator-memory.md: the repo's comparison doc: similarity ranks an obsolete decision beside its replacement and nothing marks which is current, so truth is kept by updating its canonical file (unmeasured)
- sources/repos/basicmachines-co__basic-memory.md: memory defrag resolves a contradiction only when a source dates the change, records changed facts as closed validity ranges, and leaves deletions and merges proposed unless told (unmeasured)
- sources/repos/getzep__graphiti.md: the contradiction prompt forbids marking a fact contradicted unless the new fact explicitly makes it false, never from recency, dates or status-update headings alone (unmeasured)
- sources/repos/getzep__graphiti.md: a planned or promised future fact is valid from the statement's reference time, and a soft deadline is not an invalidation time (unmeasured)
- sources/repos/rsi-gear__gear.md: evolved workflow guidance reconciles instructions by authority, applicability, effective date and explicit supersession, so a newer message does not automatically override the controlling procedure or user constraints (unmeasured)
- sources/repos/avtak__divan.md: the deadlines file holds only absolute dates, never a countdown, since 'tomorrow' is true for one day; a session-start hook computes today, tomorrow, in N days or overdue fresh (unmeasured)

## History
- 2026-11-15 b3: created from MemConflict as the general case of drop-stale-before-exposure, which covers only true updates
- 2026-11-15 b3: refined with the always-on agents survey; statement unchanged; the applies-to-the-condition test holds for stored procedures too
- 2026-11-16 s2: hub review v2 applied (signed off): hub stale-or-conflicting-facts
- 2026-11-16 b18: retrieval-gate-named-rejections (technique) attached from DreamBench-SWE; statement unchanged
- 2026-11-16 b31: refined with the Claude Code memory docs; statement unchanged
- 2026-11-16 b31: refined with the Copilot Memory docs; statement unchanged
- 2026-11-16 b31: refined with OpenClaw; statement unchanged
- 2026-11-16 f-b31: Claude Code memory docs line moved to the new partial idea state-precedence-between-instruction-files (verifier b31, log 4039: conflicting instruction files are not this idea's query-fitness test); overlaps relation added; statement unchanged
- 2026-11-16 f-b31: refined with Basic Memory, moved from a Sources line on retrieval-gate-named-rejections (verifier b31, log 4085: a repo filter applies to the query's condition); statement unchanged
- 2026-11-16 b40: three-week-history-window-best (evidence+) attached from Google's speculative testing paper; statement unchanged
- 2026-11-16 b40: ground-dates-record-old-and-new (technique) attached from the mem0 repo; statement unchanged
- 2026-11-16 b44: stamp-status-with-launch-generation (technique) attached from agent-deck; statement unchanged
- 2026-11-16 b53: refined with MemTrace; statement unchanged
- 2026-11-16 b61: refined with Liao's agent-memory post; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 f-b96: overlaps relation added to the new idea one-hypothesis-per-quantity (verifier b96, missed item); statement unchanged
- 2026-11-17 b103: refined with the better-harness repo study; statement unchanged
- 2026-11-17 b106: refined with the MemConflict repo; statement unchanged
- 2026-11-17 b110: refined with the operator-memory repo study; statement unchanged
- 2026-11-17 b116: refined from the Basic Memory repo note; statement unchanged
- 2026-11-17 b127: refined; Implementations line from the Graphiti repo study; statement unchanged
- 2026-11-17 b127: refined; Implementations line from the Graphiti repo study; statement unchanged
- 2026-11-17 b132: single-valued-slot-blocks-weak-overwrite (technique) attached from the STALE repository; statement unchanged
- 2026-11-17 b132: supersede-only-on-shared-identifier (technique) attached from the dsh-soul repository note; statement unchanged
- 2026-11-17 b132: similarity-matchers-missed-reversals (evidence+) attached from the dokimi repository; statement unchanged
- 2026-11-18 f-b153: Implementations line from the Gear repo study (verifier b153 missed item): the source states the newest-wins limit this idea holds; only the readback part had been logged; statement unchanged
- 2026-11-18 c: reverify-memory-by-drift-and-cost demoted to technique reverify-memory-by-drift-and-cost, attached here ('Re-check a remembered fact before using it when it is likely to drift and cheap to verify' is how to test the 'current' condition in 'a stored memory is valid for a query only if it is current, true and applies'.)
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-23 b178: timeless-contradiction-judge-flagged-updates (evidence+) attached from the gbrain repo study; statement unchanged
- 2026-11-23 b181: refined with the divan repo study; statement unchanged
