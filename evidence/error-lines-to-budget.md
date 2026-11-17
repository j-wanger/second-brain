---
name: Fill the repair prompt with error lines up to a token budget
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
In a repair loop, add compiler or runtime error lines to the repair prompt until a token budget is used, with a minimum floor of error tokens so the error always gets room.

## Sources
- notes/items/gh-zju-aces-ise-chatunitest.md: ChatUniTest repair prompt assembly, minErrorTokens (unmeasured)

## History
- 2026-11-17 b73: created from the ChatUniTest repo study
