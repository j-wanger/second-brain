---
name: A quarter of popular repositories carry a root agent file; CLAUDE.md mostly defers
status: dropped
kind: finding
attached_to:
  - {to: state-precedence-between-instruction-files, as: evidence+}
---
Of 22,854 popular, active repositories, 6,006 (26.3%) had a root AGENTS.md or CLAUDE.md; where one file defers to the other, CLAUDE.md deferred to AGENTS.md in 1,540 repositories and the reverse in 182.

## Sources
- sources/repos/pzarzycki__github-coding-metastudy.md: full census, no sampling, of repositories with at least 1,000 stars active in the last 90 days, thirteen languages; root files only; prevalence, no outcome data

## History
- 2026-11-18 b150: created from the agent-file census companion site
- 2026-11-18 f-b150: dropped (verifier b150, log 20035): b150's store_gap said no idea covers adoption of agent instruction files, and a count of files deferring to another shows no conflict or arbitrary pick, which state-precedence-between-instruction-files claims; prevalence with no idea it bears on is not stored (store_gap)
