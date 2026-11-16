---
name: "Prefix-cache hits fell after idle gaps over five minutes"
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In real coding-agent traffic the prefix-cache hit rate was 95.7%, but misses rose once the gap between steps passed 5 minutes, and nearly every step missed after 1 hour, paying full price for the whole loaded prefix.

## Sources
- notes/items/arxiv-org-abs-2606-30560.md: two agents' provider caches; interactive use

## History
- 2026-11-16 b42: created from TraceLab
