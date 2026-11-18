---
name: A simulated user that quits early caps the achievable score
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
The simulated user ended episodes it had planned to continue: about 25/600 (4.2%) rollouts were lost, capping the achievable score near 0.958, and one task scored 0.00 in 40/40 rollouts.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: docs/MEASUREMENT_FINDINGS.md; one model as user simulator; tau2 airline only

## History
- 2026-11-18 b156: created from the cap-evolve repo study
