---
name: Bridged rules carried across agent CLIs, hook guards did not
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
One six-case instruction suite scored 1.00 on the agent CLI it was written for, 0.77 and 0.63 on two others. Bridged rule files carried over, but the hooks did not run, so a destructive command went unblocked.

## Sources
- sources/repos/jameskomo__config-drift-checker.md: docs/agents/index.md; one suite, one day, 3 runs per case, 54 runs; skill-trigger case skipped on the other CLIs; not a ranking of the agents

## History
- 2026-11-17 b133: created from the config-drift-checker repo study
