---
name: Explicit verifier checks still raised catches on fresh plants, with one false alarm per run
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: mixed}
  - {to: independent-verifier, as: evidence+}
---
On a fresh batch of 20 subtle plants, verifier runs with explicit scope and attachment checks caught 17 and 19 (mean 0.90) against 13 and 14 for plain runs (0.675), with 1 rechecked false alarm per lens run against 0.

## Sources
- sources/runs/exp-verifier-lenses-fresh.md: own run, preregistered; one batch, 20 plants from one planting model, two runs per arm, one model family; lens runs split work across sub-agents, uncontrolled; the scope lens over-flags setup conditions; the plain brief's retrieval check is weak (1 of 6), so part of the gain is a check the plain brief lacks

## History
- 2026-11-19 b171: created from own run exp-verifier-lenses-fresh
