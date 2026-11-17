---
name: Replay the past runs an edit can reach, plus fixed canaries
kind: technique
attached_to:
  - {to: rescore-earlier-tasks-after-evolving, as: technique}
---
After a skill edit, replay the past runs that invoked the skill, those whose task text is close to its description before and after the edit, and a few fixed canary runs that use no skill.

## Sources
- notes/items/gh-lloydjf-ratchet.md: Ratchet's selection.py, capped at 40 replays; the description neighbours catch a widened or narrowed trigger; unmeasured

## History
- 2026-11-17 b68: created from Ratchet; no technique covered choosing which earlier tasks to re-score after a self-edit
