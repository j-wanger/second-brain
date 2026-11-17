---
name: "In the judge prompt, mark the maker's summary untrusted and harness output as fact"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
In the judge's prompt, tag the agent's own summary as untrusted and the verify output and diff as harness facts, so the judge checks each claim against the facts itself.

## Sources
- notes/items/gh-jkeskikangas-pi-verified-goal.md: one pi extension's audit prompt; read, not run
- notes/items/arxiv-org-abs-2610-21144.md: the note's proposal for a human or model reviewer's brief: mark each line computed (CI run, launcher checks, diff size) or claimed (builder report, summary) (inferred, untested)
- notes/items/arxiv-org-abs-2610-29143.md: give the reviewer code-computed lines (CI conclusion, changed source and test files, comment-only files), since a model judge followed the description (inferred application)

## History
- 2026-11-16 b14: created from pi-verified-goal
- 2026-11-16 b65: Sources line from the AI-authored pull request trust survey
- 2026-11-16 b65: Sources line from the VeeReview paper
