---
name: On a weak model the edit-tool gap doubled and runs cost about 7x
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
On a weaker model the old edit tools' cost and latency penalty roughly doubled, and runs cost about 7x more than on a stronger model despite cheaper tokens, since it made 38-66 model calls against 5.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/editbench/README.md; 2 runs each on two tasks, all passed

## History
- 2026-11-18 b151: created from the Ouroboros repo study
