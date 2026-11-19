---
name: A rule beside each turn was followed; the same rule in a startup file was not
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
A rule placed beside every user turn by a hook was followed in 80 of 80 trials; the same rule only in a startup instruction file in 0 of 80; the tool list alone in 2 of 99.

## Sources
- notes/items/gh-garrytan-gbrain.md: authors' own harness evals on two chat agents deciding whether to call a memory tool; no raw data in the repo, unverified
- conflicts with: rule-reinjection-null-result
- conflicts with: rule-placement-compliance

## History
- 2026-11-16 b60: created from gbrain; when the rule is exposed, not its wording, moved compliance
- 2026-11-17 f-b126: conflicts with rule-placement-compliance (verifier b126 missed item): there a startup-file rule was followed in 30 of 30 turns
- 2026-11-19 b169: moved from keep-loaded-context-small to memory-timing-schedule (consolidation): arms are per-turn vs startup placement of one rule, a schedule, not loaded size
