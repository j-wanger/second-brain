---
name: At budget end, ask once for an honest final answer with no tools
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When the tool-call budget runs out, make one more request with no tools, asking for a final answer that claims completion only if the evidence shows it and states what was done, what remains and the next step.

## Sources
- sources/repos/HKUDS__nanobot.md: utils/runtime.py; unmeasured

## History
- 2026-11-17 b94: created from the nanobot repo note
