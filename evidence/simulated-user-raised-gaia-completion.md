---
name: On GAIA validation, a simulated user holding side-information raised one agent's completion, though it asked for help in only 10% of tasks
status: dropped
dropped_why: "verifier b185 (log 23479): help was asked in about 16 of 162 tasks against about 35 tasks gained, so most of the gain came from other simulated-user input (plan co-editing, side-information), not a targeted question; held with a store_gap for a review-surface idea"
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
On the GAIA validation subset (162 tasks), Magentic-UI with a simulated user holding task side-information rose from a 30.3% to a 51.9% task-completion rate, while it asked the simulated user for help in only 10% of tasks.

## Sources
- sources/web/arxiv-2507-22358.md: simulated users, not people; the side-information often holds the answer and leaked in 6% of tasks; the gain is credited to everything the simulated user did, not to questions alone; the authors call it a lower bound on the value of human feedback

## History
- 2026-11-24 b185: created from the Magentic-UI paper
- 2026-11-24 f-b185: verifier b185 (log 23479): dropped; the gain cannot be credited to ask-before-acting-when-ambiguous, held as a review-surface finding
