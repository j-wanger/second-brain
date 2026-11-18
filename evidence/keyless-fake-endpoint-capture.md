---
name: Capture what a harness sends against a fake model endpoint
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Measure what a harness sends by running a real trial with its model traffic pointed at a scripted fake endpoint that logs every request and refuses any key not marked as a dummy, so no real model is called.

## Sources
- sources/repos/garrytan__g-harness-evals.md: docs/harness-anatomy

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
