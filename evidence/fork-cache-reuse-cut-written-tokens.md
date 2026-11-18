---
name: Forks reusing the parent's cache wrote far fewer tokens
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
Once forks sent the parent's system prompt, tools and messages unchanged, a fork's first request on Claude with a 60k-token parent went from 9.6k cached and 52k written tokens to 60.8k cached and 1.7k written.

## Sources
- sources/repos/nicobailon__pi-subagents.md: CHANGELOG.md; one reported measurement; fresh children unchanged; some forks still miss the cache

## History
- 2026-11-18 b144: created from the pi-subagents repo
