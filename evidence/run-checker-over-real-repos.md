---
name: Regression-test a static checker by running it over real repositories
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Run a static checker's full rule set against a list of real repositories as a regression test, to catch crashes and false reports before a release.

## Sources
- notes/items/gh-vitest-dev-eslint-plugin-vitest.md: eslint-remote-tester.config.ts runs the all config (unmeasured)

## History
- 2026-11-17 b73: created from the eslint-plugin-vitest repo study
