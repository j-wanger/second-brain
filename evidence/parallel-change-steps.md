---
name: Change by running old and new side by side
kind: technique
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: technique}
---
Add the new form unused, write to both old and new, switch reads to the new one, then remove the old, so the code compiles and tests pass at every step. It costs temporary complexity.

## Sources
- notes/items/newsletter-kentbeck-com-p-genie-wants-to-leap.md: Beck's parallels, for example a type parameter added unused then a parallel field
- notes/items/abseil-io-resources-swe-book-html-ch22-html.md: the Go refactoring article followed from the chapter: add the new name beside the old, move users over many commits, then delete the old

## History
- 2026-11-16 b12: created from Kent Beck's "Genie wants to leap"
- 2026-11-16 b32: Sources line added, from the Google SWE book ch. 22
