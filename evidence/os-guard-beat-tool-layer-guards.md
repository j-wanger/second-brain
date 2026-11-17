---
name: An OS-level guard held where tool-layer guards missed script routes
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
On 38 rules and 190 traces, OS-level enforcement reached 75.8% compliance against 48.4% for an LLM filter, 45.3% for tool regex and 48.9% for FIDES; tool-layer baselines dropped to near-zero on hidden traces.

## Sources
- notes/items/gh-eunomia-bpf-actplane.md: ActPlane paper RQ2; synthetic traces from one agent family, five per rule, judged by an LLM, on the authors' own benchmark

## History
- 2026-11-16 b45: created from the ActPlane study
