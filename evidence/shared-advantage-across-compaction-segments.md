---
name: Give every segment split by compaction one shared advantage
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
For RL with compaction, split each trajectory wherever compaction rewrites the prefix and give all segments one shared advantage, so the compaction call, the summary and the follow-up all get the outcome signal.

## Sources
- notes/items/arxiv-org-abs-2610-02163.md: Section 2.3; GRPO with a binary pass/fail reward

## History
- 2026-11-16 b65: created from the AutoCompact paper
