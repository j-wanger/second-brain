---
name: "A compaction summary must carry the next action, not only the facts"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea compaction-carries-the-next-action, its lines kept verbatim"
---
Keeping the relevant facts is not keeping the working progress. It must carry the decision made and the next action, or an agent holding the right file and code can still fail to finish.

## Sources

- sources/repos/akitaonrails__ai-memory.md: the consolidation prompt keeps final metrics and pending instructions verbatim (unmeasured)
- sources/repos/OpenHands__software-agent-sdk.md: the summarizer prompt demands fixed sections, including task IDs and statuses, completed and pending work, code state, tests and version control status (unmeasured)
- notes/items/arxiv-org-abs-2604-03515.md: Gemini CLI runs a probe turn after compaction to check the summary lost nothing; the note judges it an extra model call and judge (unmeasured)
- notes/items/arxiv-org-abs-2610-31710.md: Compact-Bench forks one run at a compaction boundary into full history and summary only; summaries that named the right file and code strings still lost repairs
- bound: notes/items/arxiv-org-abs-2610-31710.md: the 8-step continuation budget favours summaries that point straight at the next edit, so the next-action result may partly reflect the budget (stated caveat, unmeasured)
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: thread summaries refine a heuristic summary with an LLM on bounded input and append heuristic action items after the LLM's key points, capped at 10 (unmeasured)
- sources/repos/microsoft__acon.md: the history summary prompt asks for key information from errors and failed attempts and every artifact needed to resume, so the agent continues without loss (unmeasured)
- sources/repos/eous__turnstone-memory.md: summary-quality work is gated on an eval that forces compaction mid-task and compares with an uncompacted baseline, since nothing else measures whether a summary suffices (planned, unmeasured)
- notes/items/arxiv-org-abs-2610-02163.md: summary self-consistency: a summary must not record a state its own next action ignores, which code can check (such as no 'land' next action under a blocking verdict)
- sources/repos/PromtEngineer__context-rot-lab.md: the compaction prompt asks for a handoff note under 300 words with the task, work done, what was learned and next steps, replacing the whole history (unmeasured prompt)
- sources/repos/continuedev__continue.md: the CLI's compaction prompt asks for one summary that makes clear the current stream of work at the very end, so the agent continues where it left off (unmeasured)
## History
- 2026-11-18 c: demoted from idea compaction-carries-the-next-action: 'Applied to a compaction summary': says the saved state 'must carry the decision made and the next action', a narrower content condition on the parent's 'writes what it must keep to durable storage' before compaction.
