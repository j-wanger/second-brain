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
- notes/items/gh-tianyucodings-jevharness.md: JevHarness tells the proposer not to change the model, task contract or evaluator, and validate_spec rejects any proposal changing the model or schema version, logging each rejection with its reason
- notes/items/gh-google-research-harness2.md: off-surface edits refused
- +1 more like these: sources/repos/THU-Agent__continual-harness-evolution.md (repo study of the same policy and lock files, plus a git pre-commit hook running the policy validator)

## History
- 2026-11-16 b20: created from the continual harness-evolution paper
- 2026-11-16 b21: Sources line from the AHE repo; statement unchanged
- 2026-11-16 b21: Sources line from Reef; statement unchanged
- 2026-11-16 b24: gained a Sources line from JevHarness
- 2026-11-16 b31: Sources line from the Harness2 repo; statement unchanged
- 2026-11-17 f-b106: Sources line from the continual-harness-evolution repo, moved from guard-the-boundary-out-of-reach (verifier b106, log 15116)
