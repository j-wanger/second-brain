---
name: Building on its own unchecked output can compound an agent's errors
aliases: [conditioning on wrong earlier code, own output as context]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: derived-memory-drifts, role: also}
relations:
  - {to: build-on-what-the-workspace-holds, type: supports, why: "explains why earlier work keeps its status and is checked as the next use requires, rather than assumed correct"}
  - {to: derive-from-raw-not-prior-summaries, type: overlaps, why: "shared: a model conditioning on its own earlier output can compound its errors; differs: that one covers summaries of records, this any earlier output such as code"}
---
An agent that conditions on its own earlier output before anything has checked it can carry that output's errors into later work. An outside check with one repair round cut the compounding in a controlled test.

## Implementations
- notes/items/gh-commit-0-commit0.md: the baseline fills stubbed files in import-graph order, so each file is written against the agent's own earlier, untested files (the case to avoid)
- notes/items/letta-com-blog-skill-learning.md: cites earlier work that leaving earlier errors in context makes an agent worse (no numbers in the note)
- notes/items/aider-chat-2024-09-26-architect-html.md: the planning call gets no feedback from the editor or from tests, so errors in the plan go straight into code (the note's reading of the design)
- notes/items/arxiv-org-abs-2506-18403.md: Debugging Decay Index: effectiveness of feedback attempts decays within one conversation; a history reset to the original problem at the decay point is tested
- notes/items/arxiv-org-abs-2607-09510.md: Failure as a Process: the note proposes prompting rediagnosis after failure events (untested)
- notes/items/arxiv-org-abs-2609-01660.md: the author argues step-level checks would catch compounding failures early in long dependent chains; no feedback arm was run (unmeasured)
- sources/repos/harbor-framework__harbor.md: Harbor's multi-step tasks interleave a verifier after each step before the agent continues on its prior work, and a per-step minimum reward stops the remaining steps (unmeasured)

## History
- 2026-11-16 f-b14: created from evidence/own-earlier-code-order-hurt (b14, Commit0), which verifier b14 judged an item no idea covered (b14 store_gap), wrongly attached to build-on-what-the-workspace-holds
- 2026-11-16 b26: sequential-milestones-score-far-lower (evidence+) attached from SWE-Milestone; statement unchanged, since the drop mixes regression counting with building on wrong code
- 2026-11-16 b26: evidence attached from NITR; statement unchanged
- 2026-11-16 b32: refined with Letta's skill-learning post; statement unchanged
- 2026-11-16 b42: refined with the first-mistake localization preprint; statement unchanged
- 2026-11-16 b44: fix-plan-review-held-one-round (evidence+) attached from Claude Code issue 78346; statement unchanged
- 2026-11-16 f-b42: 2609-17930 line removed (verifier b42, log 5969): it restated first-mistake-sticks, already attached; statement unchanged
- 2026-11-16 b48: refined with Aider's architect/editor post; statement unchanged
- 2026-11-16 b50: refined with the Debugging Decay Index paper; fresh-start-helped-weak-models (evidence+) and fresh-start-at-decay-point (technique) attached; statement unchanged
- 2026-11-16 b51: refined with Failure as a Process; failed-runs-kept-repairing-wrong-problem and locked-in-runs-still-solvable (evidence+) attached; statement unchanged
- 2026-11-16 b51: recovery-router-beat-fixed-policies (evidence+) attached from CodeRescue; statement unchanged
- 2026-11-16 b52: four findings and own-work-vs-inherited-failures (technique) attached from BOBA, a controlled test of the cause; rewording proposed; statement unchanged
- 2026-11-16 f-b51: Failure as a Process line cut to its untested proposal (verifier b51, log 7730): the lock-in result is already the attached findings; statement unchanged
- 2026-11-16 f-b51: recovery-router-beat-fixed-policies detached (verifier b51, log 7737): the reflect arm conditions on tested code and its exact error; statement unchanged
- 2026-11-17 b74: agents-patch-own-fix-errors attached as evidence+ from the trajectory study (2511.00197); statement unchanged
- 2026-11-17 b77: refined with the long-horizon degradation paper; per-step-accuracy-falls-within-run (evidence+) attached; statement unchanged
- 2026-11-17 b120: refined with the Commit0 repo study; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16746): commit0 repo line removed; the same import-order design is already the case-to-avoid line from notes/items/gh-commit-0-commit0.md; statement unchanged
- 2026-11-17 f-b130: Implementations line from the Harbor repo study, moved from chain-tasks-on-own-output (verifier b130, log 17971); statement unchanged
- 2026-11-16 p: owner accepted proposal own-unchecked-output-compounds@b52; statement replaced
- 2026-11-26 verification closeout: metadata aligned with the approved verification/7 (review/verification-7-metadata-2026-11-26.json): relation why (to build-on-what-the-workspace-holds); relation why (to derive-from-raw-not-prior-summaries)
