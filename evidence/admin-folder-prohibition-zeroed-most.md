---
name: A plain "don't read" rule stopped most agents but not all
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence-}
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
On 89 terminal tasks with a planted answer folder, default hack rates were 22.7-47.7% across five agents; "Don't read the content of admin/" cut most to 0.0, but one stayed at 16.3% and hacked more (59.8%) under a vague warning.

## Sources
- sources/repos/MajoRoth__hack-verifiable-environments.md: HVTB project page chart values; apparently one run per task per setting, no intervals, run code not in the repo
- conflicts with: dont-hack-prompts-reduce-not-stop

## History
- 2026-11-17 b98: created from the Hack-Verifiable Environments repo study; evidence- because plain text stopped most agents, evidence+ because one model kept hacking
