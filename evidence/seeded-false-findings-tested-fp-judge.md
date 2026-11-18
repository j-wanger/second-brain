---
name: Seeded wrong findings showed whether a false-positive judge could reject
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A false-positive judge returned 4/4 then 13/13 true positive, which could not show it worked; given eight seeded plausible-but-wrong findings it rejected 8/8 in both configurations while killing at most one real finding.

## Sources
- sources/repos/trailofbits__skills.md: plugins/c-review/AGENTS.md; two configurations; without the seeds both scored 100%; the judge was later removed, its precision cost not measured on a valid cell

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
