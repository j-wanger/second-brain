---
name: Drop review findings that only one of several shuffled passes found
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Run several review passes in parallel, each with a randomized diff order, drop bugs found by only one pass by majority vote, then filter by category, validate false positives with a model and dedupe against earlier runs.

## Sources
- notes/items/cursor-com-blog-building-bugbot.md: eight passes at launch; the vendor later moved past this pipeline to an agentic reviewer
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: agents hunt bugs in parallel, a separate group votes on each finding and posts it only if enough agree; style-only findings dropped, survivors deduplicated (A/B tested, no false-positive rate)

## History
- 2026-11-16 b34: created from the Bugbot post
- 2026-11-16 b43: Sources line from the Claude Code team's code review post; statement unchanged
