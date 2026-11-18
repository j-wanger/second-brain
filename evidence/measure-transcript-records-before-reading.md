---
name: Measure transcript records before an agent reads them
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When an agent reads agent transcripts, it measures first, since one record can exceed a megabyte; it never prints whole records, takes line numbers first, then small fields from given lines, and narrows output over 500 characters per record.

## Sources
- sources/repos/obra__superpowers.md: skills/diagnosing-superpowers/references/context-safety.md (unmeasured)

## History
- 2026-11-18 b145: created from the superpowers repo study
