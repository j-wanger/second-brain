---
name: A self-checking supervisor looped for hours with no outside check of done
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: limits-outside-the-agent, as: evidence+}
---
A supervising agent woken by an hourly self-check returned the same status reply for up to 18 consecutive checks with no progress, and wrote ESCALATE without escalating, because nothing outside it checked whether the goal was done.

## Sources
- sources/repos/asheshgoplani__agent-deck.md: goal.md; found by the repo's own transcript analysis of one supervisor (runs of 5, 5, 15 and 18 checks); its done signal meant only that the terminal pane was alive; no comparison

## History
- 2026-11-17 b115: created from the agent-deck repo study
