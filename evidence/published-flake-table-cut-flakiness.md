---
name: Publishing per-test flaky rates alone lowered flakiness
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Publishing a table of each test's pass and flaky rates, and doing nothing else, cut flakiness from 6% to 4% in two months. No denominator or control was given.

## Sources
- notes/items/engineering-atspotify-com-2019-11-test-flakiness-methods-for-identifying-and-dea.md: Spotify 2019, post and slide 35; one anecdote

## History
- 2026-11-16 b35: created from Spotify's flaky-test post
