---
name: Accept a flaky-test fix only after a sized streak of passing reruns
kind: technique
attached_to:
  - {to: zero-count-bounds-the-rate, as: technique}
---
Accept a fix for a flaky test only after a streak of passing reruns, with n chosen so (1-p)^n is under 5% at the old failure rate p: 29 clean runs at 10%, 59 at 5%, 149 at 2%.

## Sources
- notes/items/konghq-com-blog-engineering-how-we-used-agentic-ai-to-fix-kong-gateways-flakiest.md: Kong's loop: a fixer makes one fix and exits, a separate cheap verifier judges each CI rerun, a configured streak (length not given) then a PR for human review; the sizing is the note's arithmetic

## History
- 2026-11-16 b15: created from Kong's flaky-test post
