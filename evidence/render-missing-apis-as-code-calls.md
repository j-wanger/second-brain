---
name: Render tools the target agent lacks as calls in its code tool
kind: technique
attached_to:
  - {to: mix-agent-training-data, as: technique}
---
When converting trajectories for a target agent, render a dataset-specific API the agent lacks as a Python call inside its generic code-execution tool, after checking the arguments against the API signature; a call that fails the check is not rendered.

## Sources
- sources/repos/neulab__agent-data-protocol.md: agents/openhands_v0/std_to_sft.py, default execute_ipython_cell

## History
- 2026-11-18 b144: created from the Agent Data Protocol repo
