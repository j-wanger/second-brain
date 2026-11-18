---
name: A lean preset cut a spec workflow from 18,799 tokens to 863
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A blog counted a spec-driven workflow's instructions at 18,799 tokens, which a lean preset cuts to 863. No outcome was measured for either.

## Sources
- sources/repos/github__spec-kit.md: a blog headline relayed by the newsletter; no sample sizes or models

## History
- 2026-11-17 b128: created from the Spec Kit repo study
- 2026-11-17 f-b128: split (verifier b128, log 17767): the vendor extension's conformance result removed, as it is a different artifact; the token count, with no outcome measured, sets no cost beside quality, so moved from cost-beside-accuracy to keep-loaded-context-small
