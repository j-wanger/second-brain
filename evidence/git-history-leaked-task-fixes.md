---
name: Offline agents found their task's fix in git history
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Offline agents ran git log --all and found their task's fix commit: about 10 trajectories saw the gold diff, across four model runs. A maintainer counted 5 of 10,000 recent trajectories using git log --all.

## Sources
- notes/items/gh-swe-bench-swe-bench-issues-465.md: SWE-bench issue 465; one hard instance was solved only once across all submissions, by reading git history; wider future leakage was not quantified

## History
- 2026-11-16 b23: created from SWE-bench issue 465
