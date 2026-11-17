---
name: Most re-enabled tests came back with no change to the test
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
Of 4,971 disabling-related changes, 62.5% disabled, 20.3% re-enabled and 17.1% deleted a disabled test; 58% of re-enables changed nothing in the test.

## Sources
- notes/items/doi-org-10-1145-3468264-3468609.md: RQ1 Tables 3-4; tool precision 97% on 584 sampled commits, recall not measured; reading an unchanged re-enable as the cause clearing elsewhere, and so the evidence+ link, is an inference

## History
- 2026-11-17 b82: created from the disabled-tests study (ESEC/FSE 2021)
- 2026-11-17 f-b82: unsourced cause removed from the statement and the evidence+ link marked inferred (verifier b82, log 12498)
