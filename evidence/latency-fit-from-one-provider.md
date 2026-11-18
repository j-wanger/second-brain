---
name: A token-based latency model fitted on one provider
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A linear model fitted on 515,041 calls to one model (9:1 split) predicted call time as 1.457 s plus 4.266e-5 s per input token and 4.999e-3 s per output token, R² 0.79 on validation.

## Sources
- sources/repos/centre-for-software-excellence__SWE-Effi.md: SWE-Effi blog; fitted on GPT-4o-mini only, then applied to every model and provider to normalise inference time; regression code not released; cost-instrument-errors reports it far under measured GPU time

## History
- 2026-11-17 b118: created from the SWE-Effi repo
- 2026-11-17 f-b118: moved from cost-beside-accuracy to check-the-scoring-instrument, beside cost-instrument-errors (verifier b118: a one-provider latency fit is a measurement instrument, not support for reporting cost)
