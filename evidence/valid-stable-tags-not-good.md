---
name: Valid and stable model tags were not therefore good tags
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Local 0.6B, 1.1B and 3B-class models each gave 900/900 grammar-valid one-word tags over 300 fragments, with exact stability 299/300, 279/300 and 285/300, yet the 1.1B model mostly emitted the same tag, localization, so valid and stable tags were not meaningful.

## Sources
- sources/repos/eunomia-bpf__agentsight.md: evaluation-claims-setup R180; 3 repeats over 300 fragments from one machine; no human adequacy labels collected

## History
- 2026-11-17 b124: created from the AgentSight repo study
- 2026-11-17 f-b124: statement corrected (verifier b124, log 17267): every tag is one word by grammar; the 1.1B model mostly emitted the same tag, localization
- 2026-11-19 b169: moved from check-the-scoring-instrument to measure-checker-on-a-panel (consolidation): validity and stability checks passed tags that were not meaningful, an under-checking check like stable-rule-check-still-wrong
