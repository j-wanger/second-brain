---
name: Accept a flaky-test fix only after a sized streak of passing reruns
kind: technique
attached_to:
  - {to: zero-count-bounds-the-rate, as: technique}
---
Accept a fix for a flaky test only after a streak of passing reruns, with n chosen so (1-p)^n is under 5% at the old failure rate p: 29 clean runs at 10%, 59 at 5%, 149 at 2%.

## Sources
- notes/items/konghq-com-blog-engineering-how-we-used-agentic-ai-to-fix-kong-gateways-flakiest.md: Kong's loop: a fixer makes one fix and exits, a separate cheap verifier judges each CI rerun, a configured streak (length not given) then a PR for human review; the sizing is the note's arithmetic
- notes/items/engineering-atspotify-com-2019-11-test-flakiness-methods-for-identifying-and-dea.md: Flakybot runs a PR's tests repeatedly to confirm a fix before merge; the note's arithmetic gives 59 runs at 5% and 14 at 20%, so a 1-in-100 flake is too costly to verify
- notes/items/arxiv-org-abs-2511-14002.md: only test code may change, and a fix passes when it builds and all 1000 reruns pass; 48% of such fixes were still refused by developers

## History
- 2026-11-16 b15: created from Kong's flaky-test post
- 2026-11-16 b35: Sources line added from Spotify's flaky-test post
- 2026-11-17 b73: Sources line from the FlakyGuard paper
