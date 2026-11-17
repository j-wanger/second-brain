---
name: Pin each scanner ignore to a hash of the files it covers
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Tie each scanner ignore entry to a chained sha256 over every matching file's path and content, so editing one byte or adding a file that matches the glob breaks the match and brings the scan back.

## Sources
- notes/items/gh-thoughtworks-talisman.md: collectiveSHA256Hash in utility/sha_256_hasher.go; read in code, unmeasured

## History
- 2026-11-16 b47: created from the Talisman study
