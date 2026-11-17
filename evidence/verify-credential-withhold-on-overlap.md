---
name: Verify a credential hit with its provider, unless several detectors match
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Call the provider's API to check whether a matched credential is live, turning a noisy regex hit into a fact; when several detectors match one chunk, withhold verification so a secret is not sent to the wrong provider.

## Sources
- notes/items/gh-trufflesecurity-trufflehog.md: processVerificationOverlapChunk in pkg/engine; read, not run

## History
- 2026-11-16 b47: created from the TruffleHog study
