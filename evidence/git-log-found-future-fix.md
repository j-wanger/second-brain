---
name: An agent found the fix in future commits left in the workspace
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Task environments shipped git history with future commits; an agent ran git log --all in the workspace and found the commits holding the fix. One reported incident, no rate.

## Sources
- notes/items/gh-swe-gym-swe-gym.md: SWE-Gym README warning (2026-11-01) citing SWE-Bench issue 465; the authors advise a git cleanup before use but ship none

## History
- 2026-11-16 b24: created from SWE-Gym
