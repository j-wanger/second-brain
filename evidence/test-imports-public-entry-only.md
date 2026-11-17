---
name: Check what generated tests import
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
  - {to: checker-sees-intent-not-code, as: technique}
---
Extract the import specifiers of each generated test file and check them against allow rules: tests should import only the module's public entry point and should import shared fixtures rather than recreate them.

## Sources
- notes/items/gh-javierbrea-eslint-plugin-boundaries.md: the note's proposal, modelled on the plugin's entry-point and private-import rules; not run

## History
- 2026-11-17 b70: created from eslint-plugin-boundaries
- 2026-11-17 f-b70: also attached to checker-sees-intent-not-code (verifier b70, log 10884): the public-entry-only half checks that tests hold to the interface, which build-on-what-the-workspace-holds does not cover; statement unchanged
