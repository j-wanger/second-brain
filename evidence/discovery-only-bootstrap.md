---
name: A when-to-use description alone bootstrapped a skill set without a hook
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On a harness with no session-start hook, a skill described "Use when starting any conversation" was loaded through skill discovery alone, and the right process skills fired before code in 12 runs.

## Sources
- sources/repos/obra__superpowers.md: RELEASE-NOTES.md; 12 runs on one harness version, three prompts

## History
- 2026-11-18 b145: created from the superpowers repo study
