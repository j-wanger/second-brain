---
name: A screen-reading agent state detector kept breaking
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
A detector inferring an agent's state from its rendered terminal lines took 21 commits, including two revert pairs, in seven months, and needed a 1.5 s unchanged-screen wait against false idles; its test file is 1,171 lines for 254.

## Sources
- notes/items/gh-kbwo-ccmanager.md: src/services/stateDetector/claude.ts, 2026-01-03 to 2026-08-10; one repo
- sources/repos/kbwo__ccmanager.md: repo study, stateDetector/claude.ts: the 1500 ms debounce is commented as a workaround for false idle transitions

## History
- 2026-11-16 b37: created from ccmanager
- 2026-11-17 b134: Sources line from the CCManager repo study
