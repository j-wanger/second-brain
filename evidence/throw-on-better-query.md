---
name: Make every query throw when a better user-facing one exists
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Turn a test-style rule into a check at the moment it applies: with an option on, every query computes the preferred user-facing query in a fixed priority order and throws if it is better than the one the test used.

## Sources
- notes/items/gh-testing-library-dom-testing-library.md: suggestions.js getSuggestedQuery and throwSuggestions in config.ts

## History
- 2026-11-16 b57: created from DOM Testing Library
