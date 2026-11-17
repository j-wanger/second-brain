---
name: Instruction phrasing changed one host's tool-call count, not another's
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
For one discovery task, an instruction to walk each changed file's ancestor folders took 14 tool calls on one host against 2 for find-all-then-filter; another host used 2 either way.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: a single comparison, trial count not given

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
