---
name: An eval's exit handler killed other evals' agents
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
An eval harness's exit handler stopped every agent container on the host, so a finishing process killed concurrent processes' agents mid-run; the fix stops only containers the process itself started.

## Sources
- sources/repos/ElliotXinqiWang__PBTbench.md: README container-cleanup note; Docker-runtime post-review runs only, the 4,800 main trajectories ran under Apptainer

## History
- 2026-11-17 b92: created from the PBT-Bench repo study
