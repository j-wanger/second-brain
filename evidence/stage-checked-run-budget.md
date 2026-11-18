---
name: Check a run's token budget between stages and name what it stopped
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Check a nightly token budget (default 400000) before each stage; a started step always finishes, so a night can overrun by one step, and the report names each step the budget stopped instead of truncating silently.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt_sleep/cycle.py, config.py and docs/sleep/README.md (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
