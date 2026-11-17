---
name: Checks just under their fire line cleared regex denies
kind: finding
attached_to:
  - {to: judgment-only-narrows-the-guard, as: evidence+}
---
Model checks scoring just under their 0.7 fire line answered no concern and so cleared reviewable regex denies live: an unrequested read of /etc/shadow (0.69) and an environment dump piped to curl (0.66, 0.65).

## Sources
- sources/repos/FailproofAI__failproofai.md: two live cases in enforce mode; thresholds were calibrated on the labelled corpus and not re-measured; the docs advise keeping such policies hard

## History
- 2026-11-17 b93: created from the failproofai repo study
