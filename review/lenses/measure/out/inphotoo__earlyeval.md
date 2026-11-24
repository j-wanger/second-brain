---
repo: inphotoo__earlyeval
lens: measure
docs_read: [earlyeval/experiments/README.md, examples/README.md, README.md]
---
## Items

### finding: In the early-stop predictor's ablation, removing any single feature group within a family moved coverage by at most 1.3 pp on SWE-bench Verified, so outcome signal in agent trajectories is redundantly encoded
file: `README.md`
> Removing any *single* group within a family moves coverage by at most 1.3 pp: the signal is
> redundantly encoded, so missing inputs scale down coverage rather than degrade decision quality.
file: `README.md`
> SWE-bench Verified, threshold 0.95, one family removed at a time:
limits: SWE-bench Verified only (16 agents, mini-SWE-agent scaffold), threshold 0.95, leave-one-agent-out; per-group numbers are not shown in the README, only the bound; code-only release, data not committed.
