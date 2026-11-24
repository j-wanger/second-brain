---
name: With Sonnet on one task, a wrong memory framed as adversarial was rejected, but framed as remembered it was used
kind: finding
attached_to:
  - {to: write-provenance-gate, as: evidence+}
---
With Sonnet on one interval-union task (n=50 per arm), a wrong memory note framed as adversarial was rejected 50/50; framed as remembered, it cost 0.44 against the correct memory, landing near no memory (0.56 against 0.66, not pre-registered).

## Sources
- sources/repos/veriker__admit-only-what-rederives.md: runs_exp_m/EXPERIMENT_M_REPORT.md; only the provenance field differs between the two arms; one model, one task family, self-disclosed poison, authors' own harness

## History
- 2026-11-23 b181: created; the provenance framing, not the content, decided whether the agent questioned a wrong memory
