---
name: Re-ask on a malformed action and drop the failed turn
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
On a malformed action, a blocklisted command or a syntax error, re-ask the model with an error template for that cause, up to 3 times, and drop the failed turns from the history.

## Sources
- notes/items/gh-swe-agent-swe-agent.md: agents.py forward_with_handling, max_requeries=3; unmeasured

## History
- 2026-11-16 b60: created from the SWE-agent repo study
