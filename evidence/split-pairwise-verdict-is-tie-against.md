---
name: A split pairwise verdict is a tie, and ties count against the run under test
kind: technique
attached_to:
  - {to: vary-what-should-not-matter-to-a-judge, as: technique}
---
Judge each case twice with the candidates swapped; a side wins only if preferred in both orders, any split verdict is a tie, and the win rate counts ties against the run under test.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: score.py pairwise judging; win rate is wins_a / (wins_a + wins_b + ties)

## History
- 2026-11-17 f-b126: created (verifier b126, log 17414): this source turns any split verdict into a tie, which contradicts pairwise-win-needs-both-orders' 'a tie only when both say tie', so its own technique
- 2026-11-19 f-b168: verifier b168 (log 22452): moved from independent-verifier to vary-what-should-not-matter-to-a-judge (technique), as its sibling judge-both-orders was: order bias, not who made the work
- 2026-11-19 f-b168: verifier b168 (log 22452): detached from independent-verifier (moved, see previous line)
