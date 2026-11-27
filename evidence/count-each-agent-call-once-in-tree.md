---
name: "Count calls and costs across the agent tree without dropping or doubling"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Count each agent's own model and tool calls once across the agent tree, attributing sub-agent calls to their own invocation without dropping them. Keep operation counts apart from billed attempts and provider costs, retries included.

## Sources
- sources/repos/open-telemetry__semantic-conventions-genai.md: docs/gen-ai/gen-ai-metrics.md (unmeasured)

## History
- 2026-11-18 b146: created from the OpenTelemetry GenAI semantic conventions repo study
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
