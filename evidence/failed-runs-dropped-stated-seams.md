---
name: Failed runs passed most checks and dropped stated requirements at seams
kind: finding
attached_to:
  - {to: score-each-demand, as: evidence+}
---
Each failed unharnessed run still passed at least 144 of 178 acceptance checks (94.8% on average); the misses were requirements stated in the brief at seams, such as a timeout path, 415 where 400 was required, and an environment-variable name.

## Sources
- notes/items/martinfowler-com-articles-are-harnesses-worth-the-cost-html.md: "Where unharnessed runs slipped up"; one task, 10 runs per arm; the author calls these attention lapses

## History
- 2026-11-16 b54: created from Are Harnesses Worth the Cost?
