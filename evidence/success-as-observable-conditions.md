---
name: State success as observable conditions checked in the environment
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Define success as conditions an observer can check, such as every requested item covered, or no claim a file was saved unless it exists, and run state checks in the harness against the real environment, not over logs afterwards.

## Sources
- notes/items/arize-com-resources-agent-evals-from-traces.md: Arize's tutorial, steps 1 and 6; the artifact check calls exists() on the real filesystem

## History
- 2026-11-16 b15: created from Arize's agent-evals tutorial
