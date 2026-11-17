---
name: An action-preserving compressor trained on one agent worked for another
kind: finding
attached_to:
  - {to: shortened-context-keeps-next-action, as: evidence+}
---
A tool-output compressor trained on one agent's trajectories, evaluated with a different agent model, reached 74.5% pass@1 at 0.863M tokens per instance, against 75.0% at 0.868M for a compressor trained on that agent's own trajectories.

## Sources
- sources/repos/TsinghuaISE__CoACT.md: CoACT README, one example pair on SWE-bench Verified; runs and seeds not given

## History
- 2026-11-17 b107: created from the CoACT repo study
