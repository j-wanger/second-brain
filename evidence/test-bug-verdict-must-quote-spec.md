---
name: A test-bug verdict must quote the requirement or spec
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
When a judge decides whether a failure is the test's fault or the service's, a test-bug verdict must quote the requirement or the spec; what the service returned is never evidence, and a missing quote counts as a service bug.

## Sources
- notes/items/gh-sohailtsm-requirements-as-the-oracle.md: evidence judge; a small judge offered the service-bug verdict took it every round (judge-took-escape-answer-every-time)
- sources/repos/SohailTSM__Requirements-as-the-Oracle.md: refine.py; the code counts any quote or pipe character in the judge's reply as a quote, without checking it against the spec

## History
- 2026-11-16 f-b57: created (verifier b57, missed item): the evidence judge's rule is stated plainly, and only its failure was stored
- 2026-11-17 b105: Sources line from the Requirements-as-the-Oracle repo study
