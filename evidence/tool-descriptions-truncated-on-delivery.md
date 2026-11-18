---
name: Tool descriptions were silently cut before reaching the model
kind: finding
attached_to:
  - {to: injection-cap-depends-on-channel, as: evidence+}
---
On one benchmark's tool surface, 42% of docstring text never reached the model (94% for one tool), and a Returns section was stripped entirely, with no error.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: docs/MEASUREMENT_FINDINGS.md; tau2-bench airline tool surface only

## History
- 2026-11-18 b156: created from the cap-evolve repo study
