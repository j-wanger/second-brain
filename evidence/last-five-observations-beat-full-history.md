---
name: Keeping five recent observations beat full history
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Collapsing all but the last five tool observations resolved 18.0% of tasks against 15.0% with full history.

## Sources
- notes/items/arxiv-org-abs-2405-15793.md: Section 5; 9 tasks of 300, no repeats or significance test
- notes/items/gh-swe-agent-swe-agent.md: the repo study reads the same Table 3 rows; the code's docstring notes elision breaks prompt caching and long-context models often do not need it

## History
- 2026-11-16 b49: created from SWE-agent
- 2026-11-16 b60: Sources line from the SWE-agent repo study; statement unchanged
