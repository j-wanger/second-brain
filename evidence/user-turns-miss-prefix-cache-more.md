---
name: "Steps after a user message missed the prefix cache far more than steps after a tool result"
kind: finding
attached_to:
  - {to: warm-cache-only-when-it-pays, as: evidence+}
---
Over 357K rounds of real Claude Code and Codex sessions about 96% of prompt tokens hit the prefix cache, but steps started by a user message hit 82.8% and 84.4%, against 98.1% and 97.3% after tool results.

## Sources
- sources/repos/uw-syfi__TraceLab.md: artifacts/prefix_cache/cache_hit_ratio; token-weighted over the released trace, 43 developers; the human think-time cause is the authors' reading, not tested

## History
- 2026-11-18 b162: created from the TraceLab repo study; sizes where idle-time cache misses fall
