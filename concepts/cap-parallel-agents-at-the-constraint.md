---
name: Bound parallel work by what the workflow supports
aliases: [work-in-progress limit for agents, WIP cap, pull by capacity]
kind: tradeoff
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
  - {hub: wasted-model-calls, role: also}
relations:
  - {to: parallel-tasks-collide-in-shared-files, type: overlaps, why: "shared: parallel agent lanes cost more than their count suggests; differs: that one is merge conflicts in shared files, this one queueing at shared reviewers, runners or CPU"}
  - {to: judge-part-changes-by-whole-run, type: borrows_from, why: "a cap is judged by end-to-end lead time, measured over the full span"}
---
Limiting agent lanes in flight can help through queueing at shared constraints such as a reviewer, CI runners or CPU (inferred from a human-team case). Bound parallel work by what the whole workflow supports, adjusting at bottlenecks.

## Implementations
- notes/items/pureadmin-qub-ac-uk-ws-portalfiles-portal-724967-lean-software-management-bbc-wo.md: a note applying a lean case study to parallel coding-agent lanes; the transfer to agents is the note author's inference, not measured
- bound: notes/items/gh-nukesor-pueue.md: a per-process slot, as in pueue's group limit, frees the slot between builder and reviewer when one lane spans builder, checks, reviewer and CI waits; the cap must count the lane (inferred from the code)
- sources/repos/BretFisher__agent-concurrency.md: agents open stacked PRs faster than CI finishes, so a 10-PR stack runs 10 copies of one workflow; the action cancels runs on lower PRs to cut queueing (unmeasured)
- sources/repos/mikolalysenko__instant-factory.md: in one agent factory CI capacity and GitHub reliability bounded output; running agents more often only grew the queue of issues and PRs (unmeasured)
- sources/repos/peteromallet__desloppify.md: run review subagents in waves of 3-5 and retry only failed batches; launching 20+ at once can exhaust API quota and return nothing usable (unmeasured)
- sources/repos/VectorSpaceLab__AgentSWE.md: live runs per host are capped at 4 by default because more concurrent runs created enough per-case Docker networks to trigger a udevd storm (unmeasured)

## History
- 2026-11-16 b48: created from a note on the BBC Worldwide lean case study; no idea covered how many agent lanes to run at once; no hub fits (closest wasted-model-calls), added to the work-split-across-agents proposal
- 2026-11-16 m-b47: primary hub moved to work-split-across-agents (b48 named it in the hub proposal the verifier accepted; promoted by f-b43 while b48 ran)
- 2026-11-16 f-b48: statement hedged (verifier b48, log 7151): no claim that agents lose no switching time; marked inferred from a human-team case
- 2026-11-17 b85: bound from pueue (count the unit the constraint sees); count-live-children-for-slots (technique) attached; statement unchanged
- 2026-11-17 b90: refined with the agent-concurrency repo; statement unchanged
- 2026-11-18 f-b142: verifier b142 (log 19295): Implementations line from the instant-factory repo study, moved from review-only-the-anomalies; statement unchanged
- 2026-11-18 b149: refined with the Desloppify repo study; statement unchanged
- 2026-11-18 b156: admit-by-model-on-shared-router (technique) attached from the Prospero repo study; statement unchanged
- 2026-11-23 b181: refined with the AgentSWE repo study; statement unchanged
- 2026-11-24 b182: team-runs-hit-container-startup-timeout attached as evidence+ from the CooperBench repo study; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/8 (sources/owner/2026-11-26-walkthrough-harness-engineering-8-concurrent-work.md); reviewer-accepted wording (review/harness-engineering-8-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
