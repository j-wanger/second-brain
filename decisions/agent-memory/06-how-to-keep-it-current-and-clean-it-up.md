---
id: agent-memory/6
theme: agent-memory
question: How to keep it current and clean it up
status: proposed
ideas:
- drop-stale-before-exposure
- memory-fit-for-use
- propagate-invalidation
- selective-repair
---
**Default:** A memory is valid for a query only if it is current, true and applies to the query's condition; newest wins only for real updates, and conditional values coexist [[memory-fit-for-use]]. Retire stale entries before an agent sees them [[drop-stale-before-exposure]]. Record dependencies, and mark dependents stale, or unknown when nothing replaces them [[propagate-invalidation]]. Retire notes whose use leads to bad results [[note-is-a-bet]]. Score every cleanup on both sides: the bad entry stops guiding, and every required good entry survives [[selective-repair]].
**Why:** Agents do not reliably let a newer fact override an older one. A memory that kept older similar facts beside new ones scored lowest on updates [[add-only-memory-lowest-on-updates]]; closing old facts by a text cue was wrong every time [[auto-closed-facts-wrong]]. Collateral deletion is the common cleanup failure.
**Changes when:** The stale text is an instruction file that the code contradicts: one sentence telling agents to follow the code moved most choices to the code, stale file still in place [[code-wins-sentence-fixed-stale-docs]].

## History
- 2026-11-23: extracted verbatim from themes/agent-memory.md section 6; ideas placed by the principles dry run (review/principles/)
