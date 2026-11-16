---
name: Make a hard spend cap the default, with warnings before it
aliases: [default hard budget cap, spend limit that stops]
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Set a hard cap that stops paid use at the limit, on by default; running uncapped is an explicit opt-in. Warning tiers come first, the stop keeps state rather than deleting it, and a human action resumes.

## Sources
- notes/items/simonwillison-net-2026-oct-3-default-hard-budget-caps.md: Willison's argument, with AWS spend limits (alerts at 50, 75, 90%; pause, keep data) and Google Cloud spend caps (block until a human lifts the cap); enforcement lags, so a provider cap is a backstop

## History
- 2026-11-16 b6: created from Willison's default hard budget caps post
