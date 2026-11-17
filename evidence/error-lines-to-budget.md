---
name: Fill the repair prompt with error lines up to a token budget
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
In a repair loop, add compiler or runtime error lines to the repair prompt until a token budget is used, with a minimum floor of error tokens so the error always gets room.

## Sources
- notes/items/gh-zju-aces-ise-chatunitest.md: ChatUniTest repair prompt assembly, minErrorTokens (unmeasured)
- sources/repos/ZJU-ACES-ISE__chatunitest-core.md: PromptGenerator.java; the budget is the larger of the prompt cap minus test and context tokens, and minErrorTokens; the cap defaults to 2/3 of the model context

## History
- 2026-11-17 b73: created from the ChatUniTest repo study
- 2026-11-17 b109: Sources line from the chatunitest-core repo study
