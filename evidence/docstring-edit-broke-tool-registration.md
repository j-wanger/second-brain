---
name: A docstring edit broke tool registration though the file imported
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
Adding an Example header to a tool docstring broke the harness's schema builder, so all 90 rollouts of that candidate died as infrastructure errors; the file imported fine, so an import check did not show the toolset still built.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: skills/capabilities/tools/references/field-notes.md; one candidate on one harness

## History
- 2026-11-18 b156: created from the cap-evolve repo study
