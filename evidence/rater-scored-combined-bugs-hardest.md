---
name: A difficulty rater scored combined bugs hardest of the synthetic methods
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
A 32B model tuned on 1.5k human difficulty ratings scored SWE-bench Verified 3.960, other real task sets 3.890 to 6.036, and synthetic bug tasks 3.304 (model-modified functions) to 5.720 (combined bugs), on a 1 to 9 scale.

## Sources
- sources/repos/SWE-bench__SWE-smith.md: difficulty_rating.md, 1000 tasks per method; judged by the rater model, not by humans or solve rates

## History
- 2026-11-17 b104: created from the SWE-smith repo study
- 2026-11-17 f-b104: restated (verifier b104, log 14976): 3.960 is SWE-bench Verified only, and other real task sets rated up to 6.036, so combined bugs are hardest among synthetic methods but not harder than all real tasks
