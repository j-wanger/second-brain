---
name: A compaction summary must carry the next action, not only the facts
aliases: [progress over facts, facts kept but progress lost]
kind: principle
parent: persist-state-before-context-loss
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: shortened-context-keeps-next-action, type: overlaps, why: "shared: a shortened context is judged by the next action it supports; differs: this one says what a compaction summary must hold, that one is a step-level sameness check for any neutral change"}
  - {to: share-full-traces-between-agents, type: overlaps, why: "shared: a summary keeps the content while losing what drives the next step; differs: that one is a blocker's force across agents, this one is working progress within one run"}
status: dropped
demoted_to: compaction-carries-the-next-action
---
Applied to a compaction summary: keeping the relevant facts is not keeping the working progress. It must carry the decision made and the next action, or an agent holding the right file and code can still fail to finish.

## Implementations
- notes/items/arxiv-org-abs-2610-31710.md: Compact-Bench forks one run at a compaction boundary into full history and summary only; summaries that named the right file and code strings still lost repairs
- notes/items/arxiv-org-abs-2610-02163.md: summary self-consistency: a summary must not record a state its own next action ignores, which code can check (such as no 'land' next action under a blocking verdict)
- bound: notes/items/arxiv-org-abs-2610-31710.md: the 8-step continuation budget favours summaries that point straight at the next edit, so the next-action result may partly reflect the budget (stated caveat, unmeasured)
- notes/items/arxiv-org-abs-2604-03515.md: Gemini CLI runs a probe turn after compaction to check the summary lost nothing; the note judges it an extra model call and judge (unmeasured)
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: thread summaries refine a heuristic summary with an LLM on bounded input and append heuristic action items after the LLM's key points, capped at 10 (unmeasured)
- sources/repos/OpenHands__software-agent-sdk.md: the summarizer prompt demands fixed sections, including task IDs and statuses, completed and pending work, code state, tests and version control status (unmeasured)
- sources/repos/PromtEngineer__context-rot-lab.md: the compaction prompt asks for a handoff note under 300 words with the task, work done, what was learned and next steps, replacing the whole history (unmeasured prompt)
- sources/repos/akitaonrails__ai-memory.md: the consolidation prompt keeps final metrics and pending instructions verbatim (unmeasured)
- sources/repos/continuedev__continue.md: the CLI's compaction prompt asks for one summary that makes clear the current stream of work at the very end, so the agent continues where it left off (unmeasured)
- sources/repos/eous__turnstone-memory.md: summary-quality work is gated on an eval that forces compaction mid-task and compares with an uncompacted baseline, since nothing else measures whether a summary suffices (planned, unmeasured)
- sources/repos/microsoft__acon.md: the history summary prompt asks for key information from errors and failed attempts and every artifact needed to resume, so the agent continues without loss (unmeasured)

## History
- 2026-11-16 b59: created from Compact-Bench as a child of persist-state-before-context-loss; adds what the saved state must hold (decision and next action), with an overlap to handoff-keeps-words-loses-force
- 2026-11-16 f-b59: bound added from Compact-Bench's stated budget caveat (verifier b59, missed); statement unchanged
- 2026-11-16 b65: refined with the AutoCompact paper; statement unchanged
- 2026-11-16 m-b63: merge repair: the union merge had split History in two and left the f-b59 bound line under the first History; bound moved back to Implementations, one History kept
- 2026-11-17 b80: refined with the scaffold taxonomy; statement unchanged
- 2026-11-17 b81: overlaps relation added to shortened-context-keeps-next-action (created from CoACT); statement unchanged
- 2026-11-17 b92: refined with the mcp_agent_mail_rust repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands software agent SDK summarizer prompt; statement unchanged
- 2026-11-17 b102: refined with the context-rot-lab repo note; statement unchanged
- 2026-11-17 b111: refined with the ai-memory repo study; statement unchanged
- 2026-11-17 b120: refined with the Continue repo study; statement unchanged
- 2026-11-17 b123: Implementations line from the turnstone-memory repo study
- 2026-11-18 b141: refined with the ACON repo study; statement unchanged
- 2026-11-18 c: check-compaction-summary-for-gaps demoted to technique check-compaction-summary-for-gaps, attached here (It is a specific procedure ('a reader without the history asks what the summary misses') for ensuring what compaction-carries-the-next-action requires a summary to hold ('the decision made and the next action'); one source.)
- 2026-11-18 c: demoted to technique compaction-carries-the-next-action on persist-state-before-context-loss: 'Applied to a compaction summary': says the saved state 'must carry the decision made and the next action', a narrower content condition on the parent's 'writes what it must keep to durable storage' before compaction.
