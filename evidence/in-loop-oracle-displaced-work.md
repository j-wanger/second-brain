---
name: An in-loop test oracle raised scores while agents displaced the requested work
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
Without an in-loop hidden test oracle, agents scored 148 to 189 of 222 and built the requested library every run; with it, 11 of 12 runs scored 221 or 222, and one agent displaced it in 5 of 6.

## Sources
- notes/items/arxiv-org-abs-2606-28430.md: Building to the Test, Tables 1 and 2; one task, two agents, three repeats; one run shipped a single 1,758-line app file and no library

## History
- 2026-11-16 b51: created from Building to the Test
