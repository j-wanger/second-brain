---
name: A denial says what was done and what to do, within a size cap
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
A denial tells the model what it did and what to do instead, forbids weakening checks, and offers a waiver only if the user asked; it caps at 2500 characters and 8 findings, dropping later hints first, then later findings.

## Sources
- sources/repos/tranhuuhuy297__narc.md: internal/hook/message.go (unmeasured)

## History
- 2026-11-18 b160: created from the narc repo study
