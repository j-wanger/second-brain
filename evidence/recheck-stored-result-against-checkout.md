---
name: Before reporting a stored tool result, check it still matches the code
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Before reporting a finding from a stored tool run, confirm its recorded location and text still match the current checkout; otherwise mark it stale and recommend a rerun, and count stale results in the report.

## Sources
- sources/repos/trailofbits__necessist.md: core/skills/necessist-audit/SKILL.md step 5 (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits necessist repo study
