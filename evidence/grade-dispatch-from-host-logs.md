---
name: Grade subagent dispatch from host logs, not the model's account
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Grading subagent dispatch from host session logs, duplicate entries roughly doubled one host's count and tripled another's until deduplicated by call id; the model's own trailer read none after fourteen dispatches.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: one eval session; host log formats are undocumented and were found by probe runs; the task message is encrypted in one host's logs

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
