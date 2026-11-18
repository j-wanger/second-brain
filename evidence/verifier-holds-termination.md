---
name: Give the verifier the authority to end the run
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
The builder cannot declare the work done; a separate reviewer must agree before the run ends, with an iteration cap.

## Sources
- notes/items/arxiv-org-abs-2503-13657.md: MAST interventions, cyclic topology where only the reviewer-approved lead may end the run
- sources/repos/anthropics__single-agent-loop-kit.md: reference_loop/loop.py feeds the optional verifier's complaint back once; an answer rejected twice is withheld and the run ends as verify_failed
- sources/repos/anthropics__skills.md: managed-agents-outcomes.md: a grader in an independent context scores each iteration per criterion and feeds gaps back until the rubric is met, up to max_iterations (default 3, max 20)

## History
- 2026-11-16 b50: created from MAST
- 2026-11-17 b114: Sources line from the single-agent-loop-kit repo
- 2026-11-17 f-b114: Sources line from the anthropics/skills repo study, moved from stop-grader-fails-unconfirmed-criteria (verifier b114, log 16104)
- 2026-11-18 b137: Sources line from the deepagents repo study
- 2026-11-18 f-b137: langchain-ai__deepagents line removed (verifier b137, log 18742): the same rubric middleware is already cited on the sibling technique stop-grader-fails-unconfirmed-criteria under independent-verifier
