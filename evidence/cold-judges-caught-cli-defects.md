---
name: Model judges with no stake did not trust a zero exit code
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Judging four build scenarios cold, a model given plain bash, an inline skill or a verifier tool caught 3/3 defects with 0 false greens; only the tool arm failed the healthy control as a default exclusion hid the build folder.

## Sources
- sources/repos/reticlehq__reticle.md: bench/cli-false-green/AGENT-IN-THE-LOOP.md; the judge had no stake in the build; motivated self-verification was not tested; model not stated

## History
- 2026-11-18 b152: created from the Reticle repo study
