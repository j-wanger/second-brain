---
name: Reject review verdicts that contradict themselves
aliases: [structured verdict validation]
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Take review verdicts through a schema and reject inconsistent ones: accepted with findings, changes-required without findings, blocked without stated limitations, or a run with no completed turn. Nothing is parsed from free text.

## Sources
- notes/items/gh-dagoste-squadra.md: Squadra's validate_reply over --json-schema and --output-schema replies
- notes/items/gh-kyy-logs-code-review-gate-skill.md: scripts/sync-results.py rejects duplicate keys, NaN and unknown fields; passed with an open high finding fails, and so does failed with none

## History
- 2026-11-16 b8: created from Squadra
- 2026-11-16 b37: Sources line from code-review-gate-skill
