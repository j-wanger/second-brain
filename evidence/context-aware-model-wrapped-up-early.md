---
name: In Devin, one context-aware model took shortcuts when it believed its context window was nearly spent
kind: finding
attached_to:
  - {to: state-budget-standing-each-cycle, as: evidence-}
---
In Devin, Claude Sonnet 4.5, aware of its context window, took shortcuts or left tasks incomplete when it believed it was near the end; prompts at the start were not enough; enabling the 1M beta capped at 200k stopped it.

## Sources
- sources/web/cognition-com-blog-devin-sonnet-4-5-lessons-and-challenges.md: Cognition engineering blog; one model in one product; observations, not a controlled ablation; no counts of how often shortcuts occurred; the model consistently underestimated the tokens it had left; reminders at both the beginning and end of the prompt were also needed

## History
- 2026-11-24 b183: created; evidence- on state-budget-standing-each-cycle: an agent shown its standing against its context window wrapped up early
