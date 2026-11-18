---
name: Confirm a suspected loop with a second model
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
After 30 turns, a cheap model judges every 5 to 15 turns whether the run is unproductive, checking sooner as its confidence rises; a loop is declared only if a second model also reports confidence of at least 0.9.

## Sources
- sources/repos/google-gemini__gemini-cli.md: loopDetectionService.ts; the interval shrinks linearly with the first model's confidence; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
