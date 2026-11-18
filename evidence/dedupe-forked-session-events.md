---
name: Count a forked session's copied calls once
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When counting events from session transcripts, count calls a forked session copied from its parent once, by event id, and filter by each record's timestamp, not the file's modification time.

## Sources
- notes/items/gh-ryanalberts-best-of-agent-harnesses-tree-main-skills-rules-to-guards.md: unique_events and --since in scripts/transcripts.py; unmeasured
- sources/repos/ccusage__ccusage.md: ccusage drops sidechain replays of parent messages, keyed by message plus request ID, and drops a fork's leading prefix that matches the parent up to the fork time; unclear lineage keeps all usage

## History
- 2026-11-16 b47: created from the rules-to-guards study
- 2026-11-17 b118: Sources line from the ccusage repo (Claude, Codex and pi adapters); statement unchanged
