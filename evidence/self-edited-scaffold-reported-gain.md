---
name: A coding agent editing its own scaffold reportedly tripled its score
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
An agent editing its own scaffold code, with no weight updates, reportedly rose from 17% to 53% on a random subset of SWE-bench Verified; subset size and variance were not checked.

## Sources
- notes/items/gh-maximerobeyns-self-improving-coding-agent.md: SICA paper abstract as cited by the note; the repo's default subsets hold 18 problems and its README lists reducing run variance as open work

## History
- 2026-11-16 b22: created from SICA
