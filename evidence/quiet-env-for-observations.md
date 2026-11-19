---
name: Turn off pagers and progress bars in the agent's shell
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Set environment variables that disable pagers and progress bars, so observations do not flood with noise.

## Sources
- notes/items/gh-swe-agent-swe-agent.md: config/default.yaml sets PAGER=cat and turns TQDM off
- sources/repos/OpenAutoCoder__live-swe-agent.md: PAGER and MANPAGER set to cat, PIP_PROGRESS_BAR off, TQDM_DISABLE 1, with a 60 s command timeout

## History
- 2026-11-16 b60: created from the SWE-agent repo study
- 2026-11-17 b100: Sources line from the Live-SWE-agent repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): shell tool environment set so its output suits the agent
