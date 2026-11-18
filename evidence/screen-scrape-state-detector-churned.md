---
name: A screen-reading agent state detector kept breaking
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
A detector inferring an agent's state from its rendered terminal lines took 21 commits, including two revert pairs, in seven months, and needed a 1.5 s unchanged-screen wait against false idles; its test file is 1,171 lines for 254.

## Sources
- notes/items/gh-kbwo-ccmanager.md: src/services/stateDetector/claude.ts, 2026-01-03 to 2026-08-10; one repo

## History
- 2026-11-16 b37: created from ccmanager
- 2026-11-17 b134: Sources line from the CCManager repo study
- 2026-11-18 f-b134: kbwo__ccmanager line removed (verifier b134, log 18468): the same file of the same repository is cited twice for one finding
