---
id: harness-engineering/11
theme: harness-engineering
question: What does an agent continuing another's work receive?
principle: Give an agent that continues another's work the earlier turns and tool calls verbatim, not a summary or only the task message.
check: 'Inspect the payload each successor (resume, takeover, downshift, handoff) receives, and how specialists are invoked. Met: each successor gets the predecessor''s turns and tool calls verbatim, except a stronger model (original task) or a run flagged fixated (short note); consulted specialists are called as tools and return a result; checker agents receive no maker trace. Partial: a successor gets anything less than the verbatim turns and tool calls (a summary, only the task message, or dropped tool results) with the full trace reachable on request; or a specialist or checker is set up otherwise than Met says. Gap: a successor gets anything less than verbatim with no trace reachable. A summary with the trace reachable is Partial rather than Gap because the verbatim trace rests on one handoff study.'
status: proposed
ideas:
- share-full-traces-between-agents
- agent-as-tool-or-handoff-by-turn-owner
loose: []
audit: passes
---
**Default:** Give an agent that continues another's work the earlier turns and tool calls verbatim, not a summary or only the task message. Continuing covers resume, takeover, downshift and handoff: call a specialist as a tool when it does a bounded subtask and the caller keeps the conversation, and hand off with the full trace when it should own the rest of the turn. A checker is not a successor and gets only what [decision: "Who checks the work, and what are they given?"] names; a session taking a new listed unit orients from the list under [decision: "How does long or failed work keep its progress?"].
**Why:** Earlier turns and tool calls carry decisions a copied task leaves out: rewritten or compressed handoffs kept a blocker's words while losing its force, and in one handoff study the raw trace was the best handoff. Handoff filters that collapse prior turns into a summary drop exact tool output (the case to avoid).
**Changes when:** The successor is a stronger model taking over: start it from the original task (one router does this, citing that the weaker model's reasoning biases it toward the same mistakes; cited, not measured). The run being continued is fixated on one hypothesis or subtask: [decision: "How does the running context change as a session goes on, fills up or fixates?"] takes precedence and the successor starts from a short note.

## Open
- Cross-reference note 2026-11-26 for the owner-approved context-engineering/7 (sources/owner/2026-11-26-walkthrough-context-engineering-7-session-continuity.md): this decision's text says that decision takes precedence for a fixated run and that the restart carries a short note, but context-engineering/7 no longer makes a short-note reset the default for fixation; a reset is one proportionate recovery option, chosen after diagnosis. Flagged for this decision's own turn, not adopted here; its substantive policy is unchanged and pending.
- Conflict (harness-engineering/4 vs harness-engineering/11): A unit's pre-merge check fails after its session has ended, and the unit is reopened. harness-engineering/4 (and verification/5) give the fresh session the raw failure. harness-engineering/11 treats resume as continuing another's work and requires the predecessor's turns and tool calls verbatim, grading a successor without them as PARTIAL or GAP. new-1 exempts only a new listed unit and a fixated run, not a reopened one, so the same handoff passes one check and fails the other.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-24: corrected after independent review: check scores a summarized handoff with the trace reachable as partial, not gap, since verbatim handoff rests on one study
- 2026-11-24: second correction after review check: Met/Partial/Gap now cover every case: verbatim turns and tool calls is Met, a summary with the trace reachable on request is Partial, a summary or task message with no trace reachable is Gap; the "noted, not a gap" wording replaced by Partial
- 2026-11-24: check closed per review checker: Partial and Gap now cover every less-than-verbatim payload
- 2026-11-26: Open note added on the changed context-engineering/7 fixation default; body and audit unchanged.
