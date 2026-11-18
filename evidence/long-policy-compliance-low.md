---
name: Agents rarely kept a long written procedure through a session
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On 65 office tasks under 20 to 124 page procedures, the best configuration passed 36.2% strict, most frontier models under 25%. Allowing one miss lifted one model from 21.9% to about 46%; more reasoning effort moved scores under 3 points.

## Sources
- notes/items/arxiv-org-abs-2607-25398.md: graded on final state; four trials per task, no intervals; only 3 of 65 tasks public; no ablation of where the procedure sits, so it does not show which placement fixes it
- sources/repos/surge-ai__handbook.md: repo README; four runs per task in the leaderboard configuration; only 3 sample tasks in the repo

## History
- 2026-11-16 b18: created from HANDBOOK.md
- 2026-11-18 b158: Sources line from the HANDBOOK.md repo study; statement unchanged
