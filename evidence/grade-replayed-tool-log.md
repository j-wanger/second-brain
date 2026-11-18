---
name: Grade a replay of the recorded tool log, not the final workspace
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Replay the agent's recorded tool calls (read, write, run tests) into a fresh repository and grade that state, not the workspace the agent left; edits made outside the recorded tools get no credit.

## Sources
- notes/items/gh-pooriaarab-benchmark-test-weakening.md: src/grader.ts replays read_file, write_file and run_tests into a fresh virtual repo

## History
- 2026-11-16 b67: created from benchmark-test-weakening
- 2026-11-18 b149: Sources line from the benchmark-test-weakening repo study
- 2026-11-18 f-b149: verifier b149 (log 19940): the b67 note already cites src/grader.ts replay; the earlier note on the same repository already holds this on the item, so one repository was cited twice; pooriaarab__benchmark-test-weakening line removed; statement unchanged
