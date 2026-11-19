---
name: "Prefix-cache hits fell after idle gaps over five minutes"
kind: finding
attached_to:
  - {to: warm-cache-only-when-it-pays, as: evidence+}
---
In real coding-agent traffic the prefix-cache hit rate was 95.7%, but misses rose once the gap between steps passed 5 minutes, and nearly every step missed after 1 hour, paying full price for the whole loaded prefix.

## Sources
- notes/items/arxiv-org-abs-2606-30560.md: two agents' provider caches; interactive use
- sources/repos/Ark0N__Codeman.md: src/prompt-cache-keepwarm.ts: on real sessions with a one-hour cache, nearly every gap over an hour went cold and the first turn back re-wrote the whole context at 2x; no session count given

## History
- 2026-11-16 b42: created from TraceLab
- 2026-11-17 b88: Sources line from the Codeman repo; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to warm-cache-only-when-it-pays (consolidation): measures cache misses after idle gaps, the cost warming avoids
