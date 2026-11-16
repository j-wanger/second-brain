---
name: A tests-pass gate runs the suite itself and fails on a missing report
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
  - {to: grade-by-world-evidence, as: technique}
---
The gate runs the suite itself after deleting any old report; a missing report or a timeout is never green. Reruns come from config (default 0), merged per test id: a pass anywhere wins, fail-then-pass is flaky.

## Sources
- notes/items/gh-veriker-admit-only-what-rederives.md: the relyable gate's runner; read, not run; the note warns best-of-N without history reads a real race as flaky forever; tri-state-gate-result labels a timeout inconclusive instead

## History
- 2026-11-16 b15: created from veriker admit-only-what-rederives
