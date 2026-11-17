---
name: Append the observed state to every not-found error
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Append a printout of the observed state to every not-found or found-multiple error, so a failing test shows what was actually there; the printout can be very large and needs a cap.

## Sources
- notes/items/gh-testing-library-dom-testing-library.md: config.ts getElementError with pretty-dom.js; the cap is the note's caution

## History
- 2026-11-16 b57: created from DOM Testing Library
