---
name: Stamp the installed hook and check it is live
aliases: [hook version stamp, hooksPath shadow check]
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Write a version stamp line into the installed hook, and have a doctor command check that the stamp is current and that no hooks-path setting shadows the hook, so a missing or outdated guard shows.

## Sources
- notes/items/docs-gitguardian-com-ggshield-docs-reference-secret-scan-pre-push.md: ggshield's install and machine doctor commands

## History
- 2026-11-16 b8: created from the ggshield pre-push reference
