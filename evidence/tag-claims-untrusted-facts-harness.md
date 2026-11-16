---
name: "In the judge prompt, mark the maker's summary untrusted and harness output as fact"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
In the judge's prompt, tag the agent's own summary as untrusted and the verify output and diff as harness facts, so the judge checks each claim against the facts itself.

## Sources
- notes/items/gh-jkeskikangas-pi-verified-goal.md: one pi extension's audit prompt; read, not run

## History
- 2026-11-16 b14: created from pi-verified-goal
