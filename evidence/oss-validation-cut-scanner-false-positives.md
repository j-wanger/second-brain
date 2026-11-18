---
name: "Validating scanner rules on real human code cut false positives"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Checked against real open-source libraries, a code scanner's rules over-flagged human code: fixes cut one library from 426 findings to 92, all removed ones false positives, a flask finding class from 19 to 0, and about 4,100 across 25 projects.

## Sources
- sources/repos/scanaislop__aislop.md: aislop CHANGELOG.md; changelog claims by the maintainers, the 426-to-92 library unnamed, how removed findings were judged false is not described

## History
- 2026-11-18 b154: created from the aislop repo study; clean human code is the panel of valid candidates the checker must accept
