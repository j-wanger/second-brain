---
name: A small outcome classifier beat the exit code at labelling tool-call results
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
On 192 synthetic examples from 48 CLI families absent from training, a small n-gram classifier labelled success, failure, blocked or unknown at 93.2% accuracy, against 47.9% for an exit-code baseline. Synthetic, English-biased templates, not production traces.

## Sources
- sources/repos/Balanov__verdict.md: README.md benchmark; macro-F1 93.2% vs 31.9%; confidences uncalibrated; success recall weakest

## History
- 2026-11-17 b89: created from the verdict repo note; the status word alone misclassified about half the outcomes
