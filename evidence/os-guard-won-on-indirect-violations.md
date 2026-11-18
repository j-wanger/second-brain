---
name: An OS-level guard won on indirect violations, not on direct ones
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
On 76 indirect-violation traces (via scripts or hidden routes), an OS-level guard resolved 55 (72.4%) against 7 (9.2%) for a tool-layer guard; on 38 direct violations it resolved 31 against 34.

## Sources
- sources/repos/eunomia-bpf__ActPlane.md: rq2-reviewer-audit-plan.md, ActPlane versus FIDES; 190-trace corpus judged by an LLM; paired tests exploratory, added after seeing the aggregate; FIDES the only independent baseline

## History
- 2026-11-17 b124: created from the ActPlane repo study
