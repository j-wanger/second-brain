---
id: agent-memory/3
theme: agent-memory
question: Which candidate entries are worth admitting to memory?
principle: Admit a written memory entry only when a future session would act differently because of it and no existing record the agent would consult, such as the code, repository or logs, already shows it; views rebuilt from a record are not admitted entries.
check: 'Read the admission rule, the organizing pass, the writer of each generated context file, and 20 sampled stored entries. For each entry test: (a) it restates a fact that a record the agent consults in its normal work already shows: code or repository docs it reads, or a log, index or view its harness loads or its tools return (a fact found only by a text search of a record the agent does not consult does not fail (a)); an index, summary or current-state view is exempt only if a script or CI job generates it from the record and it carries no hand edits, shown by regenerating it from the record and getting it back unchanged; (b) it records one-off task state (a specific task id, line number, temporary path or exact error); (c) it is phrased as an instruction or advice and stored outside the lesson pipeline. Met: a written admission test is applied by the organizing pass (or write path), an ungated-store baseline was run on the eval, at most 2 of 20 entries fail (a)-(c), and every generated file the agent loads as instructions is written by a harness or CI job. Partial: the test exists but 3 or more of 20 fail, or no ungated baseline was run. Gap: every candidate is stored with no test, or the agent itself writes a generated file it later loads as instructions. A view that differs from its regeneration counts as a hand-admitted entry and is tested by (a)-(c).'
status: proposed
ideas:
- gate-writes-by-expected-lifespan
- note-what-the-record-lacks
- hand-notes-hold-what-rarely-changes
- learned-context-states-facts-not-advice
- capture-now-organize-later
loose:
- keep-a-reason-with-each-action
from:
- agent-memory/3
audit: passes
---
**Default:** Admit a written memory entry only when a future session would act differently because of it and no existing record the agent would consult, such as the code, repository or logs, already shows it; views rebuilt from a record are not admitted entries. Where the record holds a fact in a place the agent would not consult, serve it through an index, summary or current-state view that code generates from the record and rebuilds from it, rather than copying it into a hand-admitted entry. The record and its history stay the authority under [decision: "What form is memory kept in, and what is the authority?"]. Capture cheaply into a raw log while working, and apply this test in a later organizing pass over the pooled log rather than on every update. Admitted entries state facts the environment can confirm; an entry saying how the agent should behave is a lesson and goes to [decision: "How do runs become reusable lessons, and how far may a lesson reach?"] instead. Hand-written notes over a changing record hold only what rarely changes (coarse map, boundaries, invariants), with fast-changing detail generated from the record; where the generated file is one the agent loads as instructions (such as AGENTS.md), a harness or CI job writes it, not the agent, per [decision: "Who may write the instructions, config and code an agent loads to steer itself?"], which takes precedence. Keep the ungated store as a baseline, since a gate that guesses poorly does worse than storing everything.
**Why:** An append-everything memory degraded under irrelevant experience while one that rejected unrelated content at write held, and generated repository context files helped (+2.7 points) only once the repository's own docs were deleted. A poorly guessing gate did worse than storing everything, and one-shot consolidation of a pool kept value where streaming updates lost it. Implementations keep generated maps and rule files out of hand edits: one CI job writes them or they are rebuilt each build. That a fact buried in a record the agent does not consult is not shown to it is this decision's reading, not a measured result.
**Changes when:** An ablation on your eval shows the ungated, accumulating store beating the gated one (an accumulated playbook beat a concise optimized prompt). Entries written in-session by the working agent hold facts the later pass misses (one design writes while full context is held, unmeasured): compare the two and admit at write time if so.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-24: corrected after independent review: a record counts as showing a fact only where the agent would find it; derived indexes, summaries and current-state views rebuilt from the record are allowed and exempt from the admission test
- 2026-11-24: second correction after review check: check (a) now fails an entry only when a record the agent consults shows the fact, not when any text search would find it; the view exemption requires the view to be generated by code and to match its regeneration; the long-log claim is stated as the decision's reasoning, not evidence
