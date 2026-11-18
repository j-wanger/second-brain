---
name: A delegated step's time tracked the tokens it wrote, not tool latency
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Over eight archived rounds, a delegated round-preparation step took 65 to 156 seconds, and wall-clock tracked output tokens at a flat rate, so prose written and turns taken set its time, not tool latency.

## Sources
- sources/repos/umputun__revmux.md: .claude-plugin/skills/revmux/SKILL.md; eight rounds; model and setup not stated

## History
- 2026-11-18 b161: created from the revmux repo note
