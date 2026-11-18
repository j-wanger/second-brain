---
name: Rewording a skill description to sharpen eligibility raised over-triggering
kind: finding
attached_to:
  - {to: recheck-instructions-on-every-release, as: evidence+}
---
A rewording of a skill's description meant to sharpen when it applies raised unnecessary skill-body reads on negative prompts from 2/20 to 8/20, while suitable prompts stayed at 20/20.

## Sources
- sources/repos/yongjip__mergetrain.md: benchmarks/discovery/pilots/2026-09-05-eligibility-logic-and-test.md; one trial per question; eight negative pairs regressed and two improved

## History
- 2026-11-18 b164: created from the mergetrain repo study
