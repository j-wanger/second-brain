---
name: Run the strongest mutant per line first and skip the rest if it survives
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run mutants by severity; if the strongest mutant on a line, replacing it with a throw, survives, assume no test runs that line and skip the weaker mutants there.

## Sources
- notes/items/blog-trailofbits-com-2026-04-01-mutation-testing-for-the-agentic-era.md: mewt src/core/runner.rs; skipped mutants are recorded as Skipped, not as survivors

## History
- 2026-11-16 b27: created from the Trail of Bits mutation testing post
