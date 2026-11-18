---
name: "Build-to-build variance of a generated artifact hid every prompt edit"
kind: finding
attached_to:
  - {to: vary-noise-sources-across-repeats, as: evidence+}
---
When the scored artifact was built by the tuned prompt, three builds of an unchanged prompt spanned about 7 points against rescore noise near ±1.4; every edit had been compared with one baseline build, hiding them all.

## Sources
- sources/repos/anthropics__skills.md: eval-hillclimb.md; one climb, three builds; model and task not stated

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
