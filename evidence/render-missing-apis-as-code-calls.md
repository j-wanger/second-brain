---
name: Render tools the target agent lacks as calls in its code tool
kind: technique
attached_to:
  - {to: mix-agent-training-data, as: technique}
---
When converting trajectories, one converter rendered a dataset-specific API the target agent lacks as a Python call in its code tool after an argument check; that teaches calls the runtime cannot run unless the API exists there.

## Sources
- sources/repos/neulab__agent-data-protocol.md: agents/openhands_v0/std_to_sft.py, default execute_ipython_cell

## History
- 2026-11-18 b144: created from the Agent Data Protocol repo
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
