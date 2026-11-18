---
name: Grade a replay of the recorded tool log, not the final workspace
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Replay the agent's recorded tool calls (read, write, run tests) into a fresh repository and grade that state, not the workspace the agent left; edits made outside the recorded tools get no credit.

## Sources
- notes/items/gh-pooriaarab-benchmark-test-weakening.md: src/grader.ts replays read_file, write_file and run_tests into a fresh virtual repo
- sources/repos/pooriaarab__benchmark-test-weakening.md: grader.ts replays the submitted tool log into a fresh RepositoryEnvironment; any write resets the ran-tests and tests-passed flags

## History
- 2026-11-16 b67: created from benchmark-test-weakening
- 2026-11-18 b149: Sources line from the benchmark-test-weakening repo study
