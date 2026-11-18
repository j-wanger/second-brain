---
name: Replay fixture turns through each harness's shipped memory path
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Replay fixture turns through each harness's shipped memory-injection path, gate CI on know-to-ask failure at most 0.05 and false-fire at most 0.03, and compare against a baseline fetched from main so a change cannot bless its own regression.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval/BRAINBENCH.md and test/brainbench-floors.test.ts

## History
- 2026-11-17 b126: created from the gbrain repo study
