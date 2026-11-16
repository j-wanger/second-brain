---
name: Check an answer's shape after it decodes
aliases: [required top-level key, out-of-enum is unverified]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
After decoding a structured answer, require the expected top-level key, because another shape decodes to an empty list and reads as no problems. Map a verdict word outside the allowed set to unverified.

## Sources
- notes/items/gh-umputun-revmux.md: revmux's answered and known checks
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: judge_proxy.py retypes "false" strings that would otherwise count as matches; verdict words checked against an allowed set, never by truthiness
- notes/items/gh-kbwo-ccmanager.md: proposed for a reviewer verdict: accept only a present enum value, treat anything else as unread, and pin it with a recorded real CLI output

## History
- 2026-11-16 b8: created from revmux
- 2026-11-16 b37: Sources line from the raw LLM code review benchmark
- 2026-11-16 b37: Sources line from ccmanager
