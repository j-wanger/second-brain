---
name: Action-preserving compression cut tokens without losing pass rate
kind: finding
attached_to:
  - {to: shortened-context-keeps-next-action, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence+}
---
A compressor trained to preserve the agent's next action cut total tokens 33% on average across three models and raised pass@1 2.0 pp on 200 SWE-bench Verified tasks.

## Sources
- notes/items/arxiv-org-abs-2607-02911.md: Tables I-V; one bash-only scaffold, no variance reported; 2 pp is likely within noise (inferred)
- sources/repos/TsinghuaISE__CoACT.md: repo README, 33.0% average across three models; for one model 3.795M to 2.428M tokens per instance and pass@1 57.0% to 60.5%; runs and seeds not given

## History
- 2026-11-17 b81: created from CoACT (action-preserving observation compression)
- 2026-11-17 b107: Sources line from the CoACT repo (paper already stored)
