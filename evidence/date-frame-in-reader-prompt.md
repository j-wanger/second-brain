---
name: Give the reader the current date and each page's date
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
Put a current-date line just before the question and a date attribute on every retrieved page, and tell the model to resolve relative time words in a page against that page's date, and in the question against the current date.

## Sources
- sources/repos/garrytan__gbrain.md: src/core/think/prompt.ts

## History
- 2026-11-17 b126: created from the gbrain repo study
