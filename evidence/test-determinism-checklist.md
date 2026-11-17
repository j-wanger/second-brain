---
name: Give test writers a short determinism checklist
kind: technique
attached_to:
  - {to: flaky-defect-sits-in-the-test, as: technique}
---
Give whoever writes tests a short checklist drawn from flake causes in test logic: no strict wall-clock equality, seed any random input, share no state across tests, await every promise.

## Sources
- notes/items/arxiv-org-abs-2103-02669.md: the note's proposal from the paper's Test Script Logic causes; unmeasured, to be tested before keeping

## History
- 2026-11-17 b76: created from the UI flaky tests study
