---
name: An interactive setup agent doubled a fixed pipeline's success
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Writing install and test commands for repositories, an interactive agent that runs commands and keeps those that succeed reached 25.8% pass@1, against 12.1% for a fixed pipeline; ten attempts roughly doubled success.

## Sources
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2 Table 2

## History
- 2026-11-16 b17: created from SWE-rebench V2
