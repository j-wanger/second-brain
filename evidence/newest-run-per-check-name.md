---
name: Judge CI on the newest run of each check only
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
When judging a change's CI, keep only the newest entry per check name, by run id and then start time, so a superseded cancelled run does not count.

## Sources
- notes/items/gh-prime-radiant-inc-shepherd-pr.md: latest_entries in pr-settle.py
- notes/items/kiro-dev-blog-software-factory-1000-prs.md: collapse superseded runs by run id keyed on workflow, check name and event; drop a row only if cancelled with a newer run; unknown mergeability means wait
- notes/items/gh-failproofai-failproofai.md: the CI gate keeps runs for HEAD's SHA and the newest per workflow name; it counts cancelled as not failing and fails open on error (avoid)

## History
- 2026-11-16 b38: created from shepherd-pr
- 2026-11-16 b39: Sources line added from the KiroCrew post
- 2026-11-16 b45: Sources line from the failproofai study
