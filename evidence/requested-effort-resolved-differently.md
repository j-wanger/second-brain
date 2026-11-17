---
name: A requested reasoning effort came back changed by outside config
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A probe requesting xhigh reasoning effort got high back; after a global effort setting was removed, requests for high and xhigh both returned null.

## Sources
- sources/repos/K9i-0__ccpocket.md: tmp/verification/issue54-xhigh-investigation-2026-04-20.md; one probe per setting on one model, cause left undecided

## History
- 2026-11-17 b97: created from the ccpocket repo study
- 2026-11-17 f-b97: verifier b97 (log 14123): last sentence dropped; the note gives keeping both values only as a conditional option, not as what the project does
