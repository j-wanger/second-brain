---
name: At least a third of main-branch reds turned green on a plain rerun
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
In one project's last 200 main CI runs, 49 first attempts failed; 23 were rerun at the same commit and 18 went green, so at least 18 of 49 reds (37%) were flakes or runner trouble.

## Sources
- notes/items/hackthology-com-flake-aware-culprit-finding-html.md: the note author's gh count; a lower bound, since only 23 of 49 reds were rerun

## History
- 2026-11-16 b39: created from the flake-aware culprit finding paper
