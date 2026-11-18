---
name: Build the agent's sandbox by copying in, never by deleting out
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Copy only the workspace into a fresh directory rather than copying everything and deleting answers, then scan it and fail loudly if a hidden grader or reference output appears.

## Sources
- sources/repos/hyang0129__onlycodes.md: adr-0001-artifact-mode.md (unmeasured)

## History
- 2026-11-17 b131: created from the onlycodes repo study
