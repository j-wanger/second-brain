---
name: Cap each observation, then drop the oldest middle turns on overflow
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cap each tool observation at a fixed size, keeping head and tail. If the episode still overflows the window, keep the system prompt, task and newest turns, drop the oldest middle turns, and insert one visible truncation marker.

## Sources
- sources/repos/TransformerOptimus__superscout.md: code/scout/episode.py MAX_OBS_CHARS = 8000 and dialect.py overflow policy, the same in training and live episodes; unmeasured

## History
- 2026-11-17 b107: created from the SuperScout repo study
