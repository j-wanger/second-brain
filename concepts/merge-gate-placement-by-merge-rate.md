---
name: Where to test agent changes depends on the merge rate
aliases: [pre-merge versus post-merge testing, merge queue lock]
kind: tradeoff
parent: null
theme: verification
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: enforce-advice-at-action-points, type: supports, why: "a pre-merge gate is a check at the action point that sends work back to its author"}
  - {to: parallel-tasks-collide-in-shared-files, type: overlaps, why: "shared: many agents merging into one repository; differs: that one is about conflicts at merge, this one about where tests run as merges grow"}
---
Testing every change before merge returns a failure to the writing agent while its context is alive, but serializes merges. At very high merge rates one company dropped the global lock and tests after merge and before deploy.

## Implementations
- notes/items/anthropic-com-engineering-redesigning-source-control.md: at over 30,000 merges a day Anthropic could not keep a global merge-queue lock, so it tests after merge and before deploy, with Claude fixing conflicts and automated bisect and revert (no red-main or latency rates; the link to bisect and revert is inferred)

## History
- 2026-11-16 b64: created from Anthropic's source-control post and the exe.dev merge-queue post; the exe.dev store_gap (no idea weighs pre-merge against post-merge testing) is answered here
- 2026-11-17 f-b64: exe.dev Implementations line removed (verifier b64, log 9990): the same rules are the technique all-tests-before-merge-no-daily-tier, now attached here
- 2026-11-17 f-b64: statement made neutral (verifier b64, log 9989): reliance on bisect and revert is the note's inference, and 'keeps main green' is limited by place-dependent-reds-passed-pre-merge, now attached as evidence-
- 2026-11-17 f-b64: merges-grew-twelvefold-in-four-months detached and dropped (verifier b64, log 9991): context already in the Anthropic line
