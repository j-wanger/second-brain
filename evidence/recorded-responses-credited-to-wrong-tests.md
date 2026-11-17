---
name: A response cache keyed by the wrong test misattributed most requests
kind: finding
attached_to:
  - {to: tests-own-their-data, as: evidence+}
---
When a recorded-response cache named the test from the serving process rather than the caller, two builds of one commit credited the same request to unrelated tests 92% of the time. Recordings are now keyed by the registering test.

## Sources
- sources/repos/BerriAI__litellm.md: tests/e2e/PROVIDER_CACHE.md; prompts' random salt markers are normalized; failures are not stored; an infrastructure observation

## History
- 2026-11-17 b89: created from the litellm repo note
- 2026-11-17 f-b89: verifier b89 (log 13326): 'Keying by the registering test fixed it' replaced by 'Recordings are now keyed by the registering test'; the source reports the change, not a measured fix
