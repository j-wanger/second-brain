---
url: https://www.anthropic.com/engineering/april-23-postmortem
title: "April 23 postmortem (Claude Code quality reports)"
publisher: "Anthropic"
published: "2026-04-23"
fetched: 2026-11-24
source_type: postmortem
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: April 23 postmortem (Claude Code quality reports) (Anthropic, 2026-04-23).

## Items

### 1. finding: A Claude Code change passed multiple weeks of internal testing with no regressions on the evaluations run, yet users soon reported it felt less intelligent; a broader eval later showed a 3% drop for Opus 4.6 and 4.7, and Anthropic committed to soak periods, a broader eval suite and gradual rollouts.
url: https://www.anthropic.com/engineering/april-23-postmortem
> After multiple weeks of internal testing and no regressions in the set of evaluations we ran
> One of these evaluations showed a 3% drop for both Opus 4.6 and 4.7.
> neither our internal usage nor evals initially reproduced the issues identified.
> Soon after rolling out, users began reporting that Claude Code felt less intelligent.
> we'll add soak periods, a broader eval suite, and gradual rollouts so we catch issues earlier
> we'll ensure that a larger share of internal staff use the exact public build of Claude Code
limits: One vendor's incident report, not a controlled study. The 3% is from one broader eval run after the fact. Internal testing missed the thinking-clearing bug partly because staff ran different builds and unrelated internal experiments. Soak periods and gradual rollouts are commitments, not yet measured.
decision: improving-the-harness/6 (supports): Harness changes that passed offline gates still regressed live; the fix adopted is staged rollout plus soak, matching the Default's shadow-then-promote, with user feedback as the de facto guard signal.
