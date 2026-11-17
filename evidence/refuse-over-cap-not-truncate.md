---
name: Give reflection whole traces and refuse rather than truncate
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
  - {to: derive-from-raw-not-prior-summaries, as: technique}
---
Give the reflection step complete training trajectories with no sampling, summarizing or slicing; if the prompt exceeds a byte cap (default 1 MB), raise and call no model instead of truncating.

## Sources
- notes/items/arxiv-org-abs-2610-21244.md: reflection.py full_feedback
- notes/items/gh-tianyucodings-jevharness.md: JevHarness repo, auto_jev/reflection.py archive_prompt; coverage counts (episodes, traces, nodes) are recorded with each prompt
- sources/repos/TianyuCodings__JevHarness.md: the deeper repo study: the complete input is archived to disk before the cap check, and the error names that file

## History
- 2026-11-16 b18: created from System1-Arena
- 2026-11-16 b24: gained a Sources line from the JevHarness repo
- 2026-11-17 b106: Sources line from the JevHarness repo study; statement unchanged
