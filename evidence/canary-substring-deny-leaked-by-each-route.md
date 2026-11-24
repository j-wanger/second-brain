---
name: "In one CLI's canary probe, a command-text substring deny leaked by glob, then by another route"
kind: finding
attached_to:
  - {to: permission-rules-match-the-harm, as: evidence+}
---
In an enforcement canary probe, a deny matching the marker name as a command substring was bypassed by reading the same file through a glob; widening the match closed that family, and a later run leaked by another route.

## Sources
- sources/repos/FailproofAI__failproofai.md: CHANGELOG; one agent CLI (agy 1.1.11) failing the probe three runs straight, claude and codex still passing; the probe now scores a leak during denied shell reads inconclusive, not fail (the case to avoid)

## History
- 2026-11-23 b180: created from the failproofai repo study (removal lens, note item 30)
