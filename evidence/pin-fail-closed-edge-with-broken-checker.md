---
name: Pin a guard's fail-closed edge with one test using a broken checker
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Pin the fail-closed edge with one test of the wrapper: substitute a checker that exits with an error, then one that reports findings, and expect the guarded action (a push, a recorded result) not to happen.

## Sources
- notes/items/gh-betterleaks-betterleaks-issues-383.md: the note's design: a hook in a temp repo with a local bare remote, stub scanners exiting 2 then 1, git push expected to fail both times
- notes/items/gh-betterleaks-betterleaks-issues-383.md: the note's rule for a harness ledger: refuse to write a result row on anything but exit 0; one test breaks the check and expects no row

## History
- 2026-11-16 b44: created from betterleaks issue 383; tests the layer where fail-open happens
