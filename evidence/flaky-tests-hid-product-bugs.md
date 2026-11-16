---
name: Two flaky tests traced to real product bugs
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Of 12 flaky tests an agent loop fixed, two traced to real product bugs (an unstable sort of duplicate directives, a session data race), fixed without touching test files.

## Sources
- notes/items/konghq-com-blog-engineering-how-we-used-agentic-ai-to-fix-kong-gateways-flakiest.md: one team's self-report; tests untouched stated only for these two; the fixes are not public

## History
- 2026-11-16 b15: created from Kong's flaky-test post
