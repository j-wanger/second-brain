---
name: Run tests randomized and repeated in CI to surface flakes
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Run the end-to-end subset in CI in random order with each test repeated three times, so flaky tests surface, and fix the flake rather than re-running CI to get green.

## Sources
- notes/items/gh-kenryu42-cc-safety-net.md: --randomize --rerun-each 3; AGENTS.md says "fix the flake, never re-run CI to get green"

## History
- 2026-11-16 b37: created from CC Safety Net
