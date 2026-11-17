---
name: Abort a run whose streamed text repeats itself
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Check streamed text every 256 characters for identical paragraphs of 24 or more characters or a recurring tail phrase; 4 repeats in a reply or 10 in thinking abort the run, in code only.

## Sources
- sources/repos/DevMortimer__pi-warden.md: src/runaway.ts; thinking has its own higher threshold

## History
- 2026-11-17 b91: created from the pi-warden repository
