---
name: Grade in a fresh container from declared artifacts
aliases: [separate verifier, copy-out manifest, tests uploaded after the agent stops]
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Upload the grading tests only after the agent stops. Grade in a fresh container that receives only declared artifacts copied out of the agent's, logged in a manifest of every collection attempt, refusing overlapping claims and symlink-traversing paths.

## Sources
- notes/items/gh-harbor-framework-harbor.md: Harbor's separate verifier mode, artifact manifest and path checks; shared mode is the default
- notes/items/arxiv-org-abs-2511-18397.md: proposed: copy only declared sources into a fresh grading image owning its runner config (unmeasured)
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie grades in the agent's sandbox and rewrites the agent's own runner to point at the holdout, so a modified runner grades its own holdout (note author's code reading; the case to avoid)
- notes/items/arxiv-org-abs-2603-11337.md: hash-locking an evaluator that still runs in the workspace leaves hash-preserving manipulation; not mounting the grader is simpler and stronger (unmeasured)
- notes/items/gh-bugyal-skeptic.md: solution applied first, tests copied in after, so it cannot see or edit them

## History
- 2026-11-16 b8: created from Harbor
- 2026-11-16 b16: Sources line from the reward-hacking generalization paper; statement unchanged
- 2026-11-16 b17: Sources line from EvilGenie; statement unchanged
- 2026-11-16 b17: Sources line from RewardHackingAgents; statement unchanged
- 2026-11-16 b21: Sources line from skeptic; statement unchanged
