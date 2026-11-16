---
name: "Run the proof on base and change; every other outcome gets a fixed note"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Run a proving test once on the base and once on the change, in a container with no network or secrets. Only fails-on-change and passes-on-base counts; every other outcome gets a fixed note such as "could not run".

## Sources
- notes/items/gh-saphan-ai-proven.md: Proven internal/testrun/container.go; notes: passed on the change, failed on the base, not found, could not run

## History
- 2026-11-16 b28: created, from Proven
