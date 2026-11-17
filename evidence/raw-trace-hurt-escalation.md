---
name: A stronger model inheriting a weaker one's raw trace did worse
kind: finding
attached_to:
  - {to: share-full-traces-between-agents, as: evidence-}
---
Escalating mid-run from a weak to a strong model on SWE-bench Verified, the raw inherited trajectory passed 69.2% (Claude) and 67.5% (GPT); the working tree plus a fixed note passed 72.4% and 79.7%; the strong model alone 79.2%.

## Sources
- notes/items/arxiv-org-abs-2608-24358.md: Table 1, compared on tasks that switched under all four interfaces; one episode per config, Bash-only scaffold; Raw cost $1.61 against $0.72 for the strong model alone

## History
- 2026-11-16 b59: created from The Handoff Tax
