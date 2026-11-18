---
name: The reviewer reads the author's account only after its own trace
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A reviewer traces the change itself first and reads the author's narrative of it only afterwards, as testimony, not evidence.

## Sources
- notes/items/gh-bmad-code-org-bmad-method.md: BMAD-METHOD review prompts; unmeasured
- notes/items/gh-tillmeier-claude-code-guardrails.md: the review script has no input for author intent; a conversation brief is written and used only after the review
- sources/repos/eous__turnstone-memory.md: the simplification finder designs the minimal change from the problem statement and diff before reading surrounding code or design notes, since the author's design then looks inevitable
- sources/repos/tillmeier__claude-code-guardrails.md: repo study: the review script has no input for the task brief or author intent; the brief applies only after the review, behind a re-read of the source

## History
- 2026-11-16 b45: created from BMAD-METHOD
- 2026-11-16 f-b47: Sources line from claude-code-guardrails (verifier b47, log 7015: logged but never written)
- 2026-11-17 b123: Sources line from the turnstone-memory repo study
- 2026-11-18 b159: Sources line from the claude-code-guardrails repo study; statement unchanged
