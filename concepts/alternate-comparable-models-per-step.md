---
name: Switching models per step can beat either alone
aliases: [model roulette, per-step model switching]
kind: pattern
parent: mix-models-only-of-comparable-quality
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: cost-beside-accuracy, type: supports, why: "a mixed run's gain is judged against each model alone at its cost; at matched cost team gains shrink"}
---
Switching between two models of similar strength across one agent run's steps scored above either alone on one coding benchmark; a pair far apart in strength landed between them. Judge any pairing as a combination.

## Implementations
- sources/repos/OpenAgentEval__SWE-ABS.md: a vendored mini-swe-agent post switches GPT-5 and Sonnet 4 at random each step, and alternates them on the full set
- sources/repos/SWE-agent__mini-swe-agent.md: roulette.py picks one configured model at random on every call, or interleaves them; the docs link the switching post, with no numbers in the repo

## History
- 2026-11-17 b100: created from the SWE-ABS repo study (vendored mini-swe-agent posts); no idea covered mixing models within one run
- 2026-11-17 b104: refined with the mini-swe-agent repo study; statement unchanged
- 2026-11-24 b187: parent set to mix-models-only-of-comparable-quality, its general case (which models a multi-model component combines); statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/6 (sources/owner/2026-11-26-walkthrough-harness-engineering-6-models-effort-and-limits.md); reviewer-accepted wording (review/harness-engineering-6-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
