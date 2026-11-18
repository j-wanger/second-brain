---
name: A model registry recorded wrong context windows
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A model-price registry (version 0.1.3) recorded one model's 200,000-token window as 1,000,000 and another's 1,000,000 as 200,000; a compaction trigger set as a fraction of the recorded window then never fires for the first.

## Sources
- sources/repos/pydantic__pydantic-ai.md: docs/harness/compaction.md; two model ids; the harness reads the registry and cannot validate it

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
