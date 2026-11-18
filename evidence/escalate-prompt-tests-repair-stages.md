---
name: Escalate generation in checked stages, stop at the first pass
status: dropped
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Run generation in stages, each checked by tests before the next: the prompt alone, then the prompt plus tests, then up to 4 repair rounds fed with the failing test output; stop at the first stage that passes.

## Sources
- sources/repos/osf__tgen-e3jy6.md: TGen archive main.py basic_gen_verify, ARBITRARY_LIMIT = 4; the stage-selection cost of checking against grading tests is in oracle-gated-retry-stages

## History
- 2026-11-18 b148: created from the TGen OSF archive
- 2026-11-18 f-b148: dropped (verifier b148, log 19797): the store already holds TGen's staging as grader-selected retries (oracle-gated-retry-stages, hidden-test-failures-reached-repair); filing the same pipeline as a positive technique of self-correction-needs-external-signal contradicted its child refine-to-green-overfits
