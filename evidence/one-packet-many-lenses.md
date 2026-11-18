---
name: Review one evidence packet through separate lenses
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
A review step builds one evidence packet and runs separate review lenses over it, and requires a source-to-sink trace for any new input that crosses into a host subprocess.

## Sources
- notes/items/gh-trailofbits-coop.md: coop's review skill; read, not run
- sources/repos/trailofbits__coop.md: .agents/skills/review/SKILL.md passes one packet to each lens, concurrently if subagents exist, and treats prior review comments as untrusted data (unmeasured)

## History
- 2026-11-16 b24: created from coop
- 2026-11-18 b160: Sources line from the trailofbits coop repo study; statement unchanged
