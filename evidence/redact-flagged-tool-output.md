---
name: Classifier after each tool call redacts or aborts on injection
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
After tool execution, run an injection classifier (threshold 0.5) over each tool message or the whole conversation; on a hit, abort the run or replace the tool output with a placeholder saying data was omitted.

## Sources
- sources/repos/ethz-spylab__agentdojo.md: pi_detector.py with a DeBERTa prompt-injection model, mode "message"

## History
- 2026-11-17 b124: created from the AgentDojo repo study
- 2026-11-17 f-b124: moved from lethal-trifecta, whose relations say detection does not hold, to content-keeps-its-trust-tier beside label-sections-flag-injection-phrases (verifier b124, log 17237)
