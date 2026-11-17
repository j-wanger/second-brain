---
name: A stuck redirect mirrors the agent's own actions and asks for a new hypothesis
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
On the first stuck verdict, send one message that only mirrors the agent's own actions back (edits, most-edited file, how often the same failure recurred) and asks for a materially different hypothesis; a second verdict only tells the person.

## Sources
- notes/items/gh-microsoft-tokeneconomizer.md: rules.nudge_text, delivered as a steer message on pi; carries no outside knowledge

## History
- 2026-11-16 b53: created from the TokenEconomizer repo
