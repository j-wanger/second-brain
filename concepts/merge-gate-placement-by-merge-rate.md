---
name: Where to test agent changes depends on the merge rate
aliases: [pre-merge versus post-merge testing, merge queue lock]
kind: tradeoff
parent: null
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: enforce-advice-at-action-points, type: supports, why: "a pre-merge gate is a check at the action point that sends work back to its author"}
  - {to: parallel-tasks-collide-in-shared-files, type: overlaps, why: "shared: many agents merging into one repository; differs: that one is about conflicts at merge, this one about where tests run as merges grow"}
---
Testing every change before merge keeps main green and returns a failure to the agent while its context is alive, but serializes merges. At high merge rates, test after merge and rely on automated bisect and revert.

## Implementations
- notes/items/blog-exe-dev-replace-your-ci.md: exe.dev runs every test in a merge queue before merge, with no slow daily tier, and gives agents the same command minus the merge (unmeasured; the company sells VMs)
- notes/items/anthropic-com-engineering-redesigning-source-control.md: at over 30,000 merges a day Anthropic could not keep a global merge-queue lock, so it tests after merge and before deploy, with Claude fixing conflicts and automated bisect and revert (no red-main or latency rates; the link to bisect and revert is inferred)

## History
- 2026-11-16 b64: created from Anthropic's source-control post and the exe.dev merge-queue post; the exe.dev store_gap (no idea weighs pre-merge against post-merge testing) is answered here
