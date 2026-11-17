---
name: An inspect-and-validate harness beat a one-turn harness on a handmade suite
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
On three handmade tasks, a one-turn harness scored 0, while a 6-turn harness that inspects inputs and runs a local validation before stopping can score 1 on all three.

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: Harbor Meta-Harness README and inspect_validate.py; "can score", no trial count; default child model gpt-5.4-nano

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
