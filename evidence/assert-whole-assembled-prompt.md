---
name: Assert the whole assembled prompt in tests
status: dropped
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Prompt-assembly tests assert the entire assembled system and user prompt, never substrings, so any change to the prompt's structure, formatting or content fails a test.

## Sources
- sources/repos/cyrusagents__cyrus.md: CLAUDE.md testing rule; partial checks are called too weak (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
- 2026-11-17 f-b121: dropped, folded into the new idea assert-the-whole-assembled-prompt as its Implementations line (verifier b121, log 16850)
