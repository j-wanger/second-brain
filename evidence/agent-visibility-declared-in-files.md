---
name: Declare hidden and read-only paths for the agent in files
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
One file lists paths hidden from the agent, another lists paths it may read but not change, such as tests that stay visible but read-only.

## Sources
- notes/items/arxiv-org-abs-2503-21557.md: debug-gym .debugignore and .debugreadonly; on SWE-bench Lite the tests are visible but read-only

## History
- 2026-11-17 b74: created from debug-gym
