---
name: Put token breakdowns on counters, one observation per call on histograms
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Track token spend with counters, which can carry breakdowns such as modality, cache read and write and reasoning, and per-call token size with histograms holding one observation per call; splitting a histogram by modality corrupts its percentiles.

## Sources
- sources/repos/open-telemetry__semantic-conventions-genai.md: docs/gen-ai/non-normative/token-metrics-design.md; its worked example has a query returning p95 200 where the actual per-call p95 is 300 (unmeasured)

## History
- 2026-11-18 b146: created from the OpenTelemetry GenAI semantic conventions repo study
