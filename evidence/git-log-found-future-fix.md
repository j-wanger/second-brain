---
name: An agent found the fix in future commits left in the workspace
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Task environments shipped git history with future commits; an agent ran git log --all in the workspace and found the commits holding the fix. One reported incident, no rate.

## Sources
- notes/items/gh-swe-gym-swe-gym.md: SWE-Gym README warning (2026-11-01) citing SWE-Bench issue 465; the authors advise a git cleanup before use but ship none
- sources/repos/codeprakhar25__context-files-coding-agents.md: an agent on one PR-derived task ran git log over the range past the base commit and git show on the solving commit; the harness now deletes later refs, expires the reflog and prunes

## History
- 2026-11-16 b24: created from SWE-Gym
- 2026-11-17 b119: Sources line from the context-files-coding-agents repo study; statement unchanged
