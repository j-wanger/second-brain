---
name: Add a test only for a concrete failure it names
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Tell the agent to run the relevant tests and add a new test only for a concrete consequential failure, explaining the failure it catches, while CI still runs the whole suite.

## Sources
- notes/items/gh-cyrusagents-cyrus.md: verify-and-ship skill; PR #1503 says rules demanding full-suite runs and a test per change piled up scaffolding, and cut one file from 22 cases to 3 (no measured effect on defects)

## History
- 2026-11-16 b45: created from the Cyrus study
