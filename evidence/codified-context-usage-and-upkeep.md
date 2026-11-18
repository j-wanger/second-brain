---
name: "Codified context over 283 sessions: heavy use, weekly upkeep, stale specs the main failure"
kind: finding
attached_to:
  - {to: hand-notes-hold-what-rarely-changes, as: evidence+}
---
Over 283 sessions on one codebase, 2,801 prompts made 1,197 agent invocations (57% to project specialists) and 1,478 retrieval calls; upkeep took 1-2 hours a week, and stale specs were the main failure.

## Sources
- notes/items/arxiv-org-abs-2602-20478.md: section 4.3; one developer, one project, no controls, four hand-picked case studies
- sources/repos/arisvas4__codified-context-infrastructure.md: companion repo's methodology confirms the counts (16,522 turns, 13.8 per invocation); agent counts cover only the last 31 days, only 757 of 1,197 invocations could be typed, prompt categories by unvalidated keyword match

## History
- 2026-11-16 b58: created from Codified Context (arXiv 2602.20478)
- 2026-11-17 b115: Sources line from the companion repo; statement unchanged
