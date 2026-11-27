---
name: Let an agent write task helpers when they help
aliases: [in-task tool creation, live tool making, on-the-fly scaffold]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: grow-the-harness-from-agent-asks, type: overlaps, why: "shared: tools are built as needs appear rather than up front; differs: here the agent writes them itself inside one task, and they are discarded when it ends"}
  - {to: select-changes-with-the-deployed-agent, type: supports, why: "the same tool-making prompt helps strong models and hurts weak ones, so its value belongs to the model that runs it"}
---
An agent may write small task-specific helpers and tests inside the approved workspace when useful; check they work and weigh their benefit against existing tools. Weak models can loop on tool-making; no prompt or reminder is required.

## Implementations
- notes/items/arxiv-org-abs-2511-13646.md: Live-SWE-agent adds two prompt blocks to a bash-only loop: a start block telling the agent to write Python tools with informative output, and a per-step reflection nudge; tools die with the task
- bound: notes/items/arxiv-org-abs-2511-13646.md: nothing carries across tasks, and the scaffold itself never changes; persistence is named as future work

## History
- 2026-11-16 b54: created from Live-SWE-agent; no idea held that the agent builds its tools inside one task as a rival to offline harness search; partial overlap with grow-the-harness-from-agent-asks
- 2026-11-17 b100: refined with the Live-SWE-agent repo study; statement unchanged
- 2026-11-17 f-b100: Implementations line from the live-swe-agent repo study (sources/repos) removed (verifier b100, log 14500): the Live-SWE-agent paper line already records the same two prompt blocks; one design counted once (precedent: verifier b92); statement unchanged
- 2026-11-17 f-b100: self-tooling-scaffold-reported-scores dropped (verifier b100, log 14504): in-task-tools-raised-verified holds the ablated results; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/5 (sources/owner/2026-11-26-walkthrough-harness-engineering-5-tool-choices.md); reviewer-accepted wording (review/harness-engineering-5-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to select-changes-with-the-deployed-agent), quoting repair
