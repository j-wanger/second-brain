---
name: Turn off pagers and progress bars in the agent's shell
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Set environment variables that disable pagers and progress bars, so observations do not flood with noise.

## Sources
- notes/items/gh-swe-agent-swe-agent.md: config/default.yaml sets PAGER=cat and turns TQDM off

## History
- 2026-11-16 b60: created from the SWE-agent repo study
