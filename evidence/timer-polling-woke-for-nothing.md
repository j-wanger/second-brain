---
name: Timer-driven agent polling mostly woke for nothing
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A conductor polling three workers every 45 min spent about 48 turns over two days to act on about five events, and ungated pull-request loops delivered a full turn on 99% of their ticks, most on unmoved pull requests.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: rfc-wake-judge.md and rfc-gated-pr-poll-loops.md; one gateway's histories

## History
- 2026-11-18 b135: created from the KiroCrew repo study
