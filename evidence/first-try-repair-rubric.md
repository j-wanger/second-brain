---
name: Score each criterion 3, 2 or 1 by repair needed
kind: technique
attached_to:
  - {to: count-feedback-rounds, as: technique}
---
Score each criterion 3 if it works first try, 2 if one corrective prompt describing only the symptom fixes it, and 1 if still broken after that; count criteria scoring 2 as corrective prompts per run.

## Sources
- notes/items/arxiv-org-abs-2607-02436.md: reasoning-effort study; one author graded unblinded and transcripts were not kept

## History
- 2026-11-16 b51: created from the reasoning-effort study
