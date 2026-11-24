---
name: A rule beside each turn was followed; a startup-file rule block was not
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
A rule placed beside every user turn by a hook was followed in 80 of 80 trials; a startup-file rule block with changed wording and store version in 0 of 80; the tool list alone in 2 of 99.

## Sources
- notes/items/gh-garrytan-gbrain.md: authors' own harness evals on two chat agents deciding whether to call a memory tool; no raw data in the repo, unverified
- conflicts with: rule-reinjection-null-result
- conflicts with: rule-placement-compliance
- sources/repos/garrytan__g-harness-evals.md: docs/gbrain-arm.md, two harnesses, 16 tasks x 5; block wording, hook and store commit changed together; hook against telling in the prompt (80 vs 75 and 72 of 80) not distinguished

## History
- 2026-11-16 b60: created from gbrain; when the rule is exposed, not its wording, moved compliance
- 2026-11-17 f-b126: conflicts with rule-placement-compliance (verifier b126 missed item): there a startup-file rule was followed in 30 of 30 turns
- 2026-11-19 b169: moved from keep-loaded-context-small to memory-timing-schedule (consolidation): arms are per-turn vs startup placement of one rule, a schedule, not loaded size
- 2026-11-23 b179: Sources line from g-harness-evals note item 29 (measurement lens); statement unchanged
- 2026-11-23 f-b179: verifier b179: dropped 'the same rule'; the g-harness-evals source says block wording, hook and store commit changed together, so placement is not isolated
