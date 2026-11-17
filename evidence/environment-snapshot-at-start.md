---
name: Probe the environment once in code and put the snapshot in the first prompt
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: memory-timing-schedule, as: technique}
---
Before the first turn, run one time-boxed compound command (working directory, listing, toolchain versions, memory) and append its output to the prompt; each probe is guarded and any failure yields nothing, so the agent falls back to exploring.

## Sources
- notes/items/gh-stanford-iris-lab-meta-harness-tbench2-artifact.md: _gather_env_snapshot, the evolved change; the README claims 2-5 saved early turns, no ablation found
- sources/repos/THU-Agent__continual-harness-evolution.md: a one-shot middleware runs shell probes before the first model call, 5000 ms each and 30000 ms total, and injects the result; unmeasured

## History
- 2026-11-16 b60: created from the Meta-Harness Terminal-Bench 2 artifact study
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
