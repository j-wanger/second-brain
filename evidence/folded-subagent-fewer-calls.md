---
name: Folding one subagent into the main loop kept passes and cut latency and calls
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Folding a returns subagent into the main loop went from 22/24 to 23/24 passes, latency 27.3 s to 19.4 s and model calls 152 to 116; a neighbouring task newly failed one rep.

## Sources
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: one person, one model, two reps; the authors removed their findings, so the note tallied results.jsonl; an as-tool change went 32/34 to 31/34

## History
- 2026-11-16 b43: created from the fold-subagents post and its kit
