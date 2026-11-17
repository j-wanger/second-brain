---
name: Rebuild the agent's repo as a single fresh commit
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Before the agent starts, clean untracked files, delete hidden tests, remove every nested .git, run git init, disable hooks and commit once. Deleting refs alone leaves recoverable objects.

## Sources
- notes/items/arxiv-org-abs-2609-08149.md: _isolate_agent_repository; an earlier community fix only deleted refs
- notes/items/gh-facebookresearch-swe-sweep.md: SWE-sweep deletes every .git, makes a one-commit baseline and runs the agent phase with no network
- notes/items/openai-com-index-separating-signal-from-noise-coding-evaluations.md: the same paper's guards (single-commit repo, hidden tests removed, hooks disabled), read directly by a second note
- notes/items/arxiv-org-abs-2512-18552.md: Self-Play SWE-RL deletes .git and commits fresh so the solver cannot read the fix
- notes/items/gh-microsoft-debug-gym.md: debug-gym removes only the git remote; a TODO asks whether to drop .git, so history stays (the case to avoid)
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: the agent image is rebuilt without hidden validation patches and tests, and .git is removed and re-initialised

## History
- 2026-11-16 b18: created from SWE-Bench Pro Verified
- 2026-11-16 b21: Sources line from SWE-sweep; statement unchanged
- 2026-11-16 b25: Sources line from OpenAI's SWE-bench Pro audit note
- 2026-11-16 b26: Sources line from Self-Play SWE-RL; statement unchanged
- 2026-11-16 b28: Sources line added, from debug-gym
- 2026-11-17 b91: Sources line added, from the SWE-Gate repository
