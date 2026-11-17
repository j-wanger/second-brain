---
name: Block an identical external lookup after two repeats
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
After an identical external lookup has run twice, block the next with an error telling the agent to answer from the results it has or try a meaningfully different source; repeated attempts on one outside-workspace target get a hard stop.

## Sources
- sources/repos/HKUDS__nanobot.md: utils/runtime.py; the stop message names the bypass tricks that will not work; unmeasured

## History
- 2026-11-17 b94: created from the nanobot repo note
