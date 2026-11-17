---
name: Put test-writing rules in the skills agents write tests with
status: dropped
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When agents write most tests, put the suite's constraints, such as which files may share state and what teardown they need, into the skills agents use to write tests, so generated tests follow them by default.

## Sources
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Linear updated its agent skills for the opt-in shared-state rule; no check enforcing the opt-in comment is described
- notes/items/linear-app-now-ci-bottleneck-reworked.md: the post's bolded point: agent skills updated so generated tests follow the constraints by default

## History
- 2026-11-16 b39: created from Linear's CI post
- 2026-11-16 b39: Sources line added from the second Linear note
- 2026-11-16 f-b39: dropped (verifier b39, log 5484): skill text is prompt advice with no check at the action point; now Implementations lines on enforce-advice-at-action-points marked avoid (logs 5484, 5491)
