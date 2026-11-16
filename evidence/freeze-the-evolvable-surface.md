---
name: Fix the surface an evolver may edit in code
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
List the paths an evolver may and may not edit in a policy file, pin model and limits in a lock file, and put text markers, including an audit hook, in fixed files so the evolver cannot remove the guard.

## Sources
- notes/items/arxiv-org-abs-2611-03219.md: workspace_policy.yaml (allowed: prompt, agents, model utils; forbidden: tests, environment, runner, model wrappers) and evaluation_lock.yaml
- notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md: the AHE repo makes the harness a git-tracked folder of files (prompt, tools, middleware, skills, memory) and lets the editor write only there
- notes/items/gh-human-agent-society-reef.md: the harness is text files at fixed part paths; an edit is a patch per path, and a file at a path no part takes is refused

## History
- 2026-11-16 b20: created from the continual harness-evolution paper
- 2026-11-16 b21: Sources line from the AHE repo; statement unchanged
- 2026-11-16 b21: Sources line from Reef; statement unchanged
