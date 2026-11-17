---
name: Count work cheaply and capture costly diagnostics only near the cap
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Cap the work one run may do and count it cheaply on every step; only once the count nears the cap start capturing costly evidence, such as where each new task was scheduled, then fail with that evidence.

## Sources
- notes/items/gh-sinonjs-fake-timers.md: loopLimit (default 1000) caps timers per runAll; near it every new timer captures a stack, and the infinite-loop error reports where the runaway timer was scheduled; applying it to runaway agents is the note's inference

## History
- 2026-11-17 b80: created from sinonjs/fake-timers
