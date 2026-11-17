---
name: Check a tests-pass claim against the last real test run before it
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Check a tests-pass claim against the last real test run before the claim, skipping runs that never started or ran on old code: a failed run contradicts it, a passing one corroborates it, none leaves it uncorroborated.

## Sources
- notes/items/gh-azimuth-labs-git-agent-trace-integrity.md: verdicts.py _check_success
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: verdicts.py; runs while changes are stashed test the original code and are skipped

## History
- 2026-11-16 b44: created from agent-trace-integrity; the command's result, not the claim, decides
- 2026-11-17 b89: Sources line from the repo note
