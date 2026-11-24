---
name: On 240 open-source projects, three coding agents' unit-test suites beat human suites on coverage mostly by writing more tests
kind: finding
attached_to:
  - {to: agent-tests-judged-per-test-not-by-author, as: evidence+}
---
On 240 projects, Cursor, Claude Code and Codex test suites far exceeded human suites, largely by test count: a human test covered 8.5 production lines, Cursor's 3.7, Claude Code's 2.2; agent test quality fell sharply with project size.

## Sources
- sources/web/arxiv-2611-21797.md: open-source repositories only, no enterprise-scale codebases; each agent with its native frontier model at high reasoning effort; coverage-type metrics favour volume

## History
- 2026-11-24 b184: created; evidence+ on the technique agent-tests-judged-per-test-not-by-author: a suite-level comparison credited volume, while per-test coverage favoured human tests
