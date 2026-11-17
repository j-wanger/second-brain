---
name: Fine-tuning on soft-verified repo data matched the teacher on public repos
kind: finding
attached_to:
  - {to: unverified-trajectories-still-teach, as: evidence+}
---
Fine-tuned on 8,000 soft-verified trajectories from one repository, about $1,300, a 32B model reached or beat its teacher on Django and Sympy.

## Sources
- notes/items/arxiv-org-abs-2601-20789.md: SERA Section 4.3, configs use threshold 0.5; the repositories are public and likely in pretraining, so private code is unproven

## History
- 2026-11-17 b75: created from the SERA paper
