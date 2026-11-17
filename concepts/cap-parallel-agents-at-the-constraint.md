---
name: Cap parallel agent lanes at the shared constraint
aliases: [work-in-progress limit for agents, WIP cap, pull by capacity]
kind: tradeoff
parent: null
hubs:
  - {hub: work-split-across-agents, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: parallel-tasks-collide-in-shared-files, type: overlaps, why: "shared: parallel agent lanes cost more than their count suggests; differs: that one is merge conflicts in shared files, this one queueing at shared reviewers, runners or CPU"}
  - {to: judge-part-changes-by-whole-run, type: borrows_from, why: "a cap is judged by end-to-end lead time, measured over the full span"}
---
Agents lose no time switching tasks as people do, so limiting lanes in flight helps only through queueing at shared constraints: a reviewer, CI runners or CPU. Set the cap from the scarcest one, not free slots.

## Implementations
- notes/items/pureadmin-qub-ac-uk-ws-portalfiles-portal-724967-lean-software-management-bbc-wo.md: a note applying a lean case study to parallel coding-agent lanes; the transfer to agents is the note author's inference, not measured

## History
- 2026-11-16 b48: created from a note on the BBC Worldwide lean case study; no idea covered how many agent lanes to run at once; no hub fits (closest wasted-model-calls), added to the work-split-across-agents proposal
- 2026-11-16 m-b47: primary hub moved to work-split-across-agents (b48 named it in the hub proposal the verifier accepted; promoted by f-b43 while b48 ran)
