---
name: A fine-tuned agent looped on small tool-format mismatches
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
  - {to: fine-tuned-model-sees-its-training-format, as: evidence+}
---
Served through a proxy translating another harness's tools, a coding model fine-tuned on one tool format went into loops on small format mismatches and tried to call a submit tool that did not exist.

## Sources
- notes/items/arxiv-org-abs-2601-20789.md: SERA Section 9, sera-cli proxy; authors' report, no counts

## History
- 2026-11-17 b75: created from the SERA paper
- 2026-11-17 b112: also attached as evidence+ to fine-tuned-model-sees-its-training-format, the idea the sera-cli proxy realizes
