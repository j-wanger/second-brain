---
name: A finish-time critic hook fails open on any exception
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Read in code, a shipped agent SDK's critic hook catches every exception, logs it and lets the agent finish, so a down checker silently disables the check.

## Sources
- notes/items/arxiv-org-abs-2603-03800.md: critic_mixin.py in the OpenHands software-agent-sdk, read at commit c76d305

## History
- 2026-11-16 b13: created from the rubric-supervised critic paper
