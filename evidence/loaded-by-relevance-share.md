---
name: Keep a rule always loaded only if it matters often
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Keep a rule always loaded only if it is relevant in 20% or more of sessions or is safety-critical. A narrow rule with a detectable trigger becomes an on-demand skill; one without a trigger is a deletion candidate.

## Sources
- notes/items/gh-kunchenguid-backpass.md: backpass overflow-to-skills rule; the 20% cut is a chosen value, unmeasured

## History
- 2026-11-16 b31: created from backpass
