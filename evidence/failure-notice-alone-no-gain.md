---
name: Saying only that a previous attempt failed did not help a retry
kind: finding
attached_to:
  - {to: memory-can-raise-task-outcomes, as: evidence+}
---
A retry prompt saying only that a previous attempt failed, with no content, did not beat a plain retry. The raw failure record beat that notice for a small model, but not distinguishably for a larger one.

## Sources
- sources/repos/Weypher__agent-failure-memory.md: m3 analysis files; control added after an internal review; small-model part partial (156 of 181 failures, 46 tasks), larger-model part 85 failures; one retry per arm

## History
- 2026-11-17 b108: created from the failure-memory study's repo
