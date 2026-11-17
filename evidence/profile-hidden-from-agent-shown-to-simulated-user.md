---
name: Give the user profile only to the simulated user
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
To test whether an agent infers or asks for preferences, give each user a hidden profile that only the simulated user sees; the agent sees only the behaviour history and must infer or call an ask-user tool.

## Sources
- notes/items/arxiv-org-abs-2604-08455.md: KnowU-Bench section 3.2; the simulated user is gpt-4o
- sources/repos/ZJU-REAL__KnowU-Bench.md: user_log_context.py; logs reach the agent as timestamped lines, all of them or a top-10 TF-IDF or embedding pick, with a 25%-noise variant

## History
- 2026-11-16 b66: created from KnowU-Bench
- 2026-11-17 b109: Sources line from the KnowU-Bench repo study
