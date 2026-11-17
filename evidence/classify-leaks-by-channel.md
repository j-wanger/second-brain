---
name: Classify answer leaks by channel and stage
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
List the answer-leak channels (upstream network, local files, git history and objects, model memory, task metadata) and check each one; label each run's leaks per channel as successful, attempted or not attempted.

## Sources
- notes/items/arxiv-org-abs-2609-06780.md: Sec. 2.2; verdicts from a three-judge panel reading full trajectories, including the agent's thoughts
- notes/items/arxiv-org-abs-2609-08149.md: four channels (local filesystem, git history, external network, task metadata) as an isolation checklist
- notes/items/sourcegraph-com-blog-why-coding-agents-fail-large-codebases.md: an agent recovered hidden files with git show HEAD:, so check that hidden source cannot be recovered from git objects in the container

## History
- 2026-11-16 b18: created from Shortcutting the Fix
- 2026-11-16 b18: Sources line from SWE-Bench Pro Verified; statement widened from labelling to checking each channel (same batch)
- 2026-11-16 b63: Sources line from Sourcegraph's large-codebase post
