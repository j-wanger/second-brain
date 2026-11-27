---
name: Visible responsibilities let parallel agents pick roles
aliases: [self-owned role file, role roster without assignment]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: shared-work-view-carries-coordination, type: overlaps, why: "shared: a record every agent reads carries the coordination; differs: that one is a view of each other's actual work, this one visible responsibilities from which agents pick roles"}
  - {to: same-model-swarms-fail-together, type: contrasts, why: "there prompted roles change correlated failure little; here agents choose complementary roles themselves from a shared record (unmeasured)"}
---
Parallel agents can specialize without assigned roles when each can see what the others are responsible for, through a roster, task records or shared artifacts; no particular roster file is required.

## Implementations
- sources/repos/proteus-evolve__Proteus.md: CORAL-style research workers keep a self-owned public role file citing real artifacts; a periodic consolidation audits role, lane and posture coverage into a roster all read at planning time (unmeasured)

## History
- 2026-11-18 f-b150: created (verifier b150, log 20012): b150's store_gap said no idea covers role specialization, which makes the outcome new; the Proteus line moved here from same-model-swarms-fail-together, whose correlated-failure claim it does not instance
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/8 (sources/owner/2026-11-26-walkthrough-harness-engineering-8-concurrent-work.md); reviewer-accepted wording (review/harness-engineering-8-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to shared-work-view-carries-coordination)
