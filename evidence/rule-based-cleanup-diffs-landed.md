---
name: Most rule-generated flag-cleanup changes landed unchanged
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A rule-based feature-flag cleanup tool's generated changes landed unchanged 65% of the time; its agentic successor has removed over 16,000 flags and 1,000,000 lines, with no acceptance rate given.

## Sources
- notes/items/uber-com-us-en-blog-ai-code-cleanup.md: the Piranha report (2017-2019) and Uber's AutoClean post; no cost or model given

## History
- 2026-11-16 b40: created from Uber's AutoClean post
