---
name: A monitor reading long trajectories kept writing the trajectory instead of judging
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
On long agent-trajectory prefixes, a model monitor sometimes continued writing the agent's steps instead of giving a verdict; 59 outputs of one prompt variant stayed unparseable this way and were counted as no alarm.

## Sources
- sources/repos/xz-Sean__cli_trajectory_analysis.md: docs/oracle_VARIANTS.md, Sonnet 4.6 at temperature 0; the authors suggest an assistant prefill would remove it, untested

## History
- 2026-11-18 b164: created from the Failure as a Process replication package
