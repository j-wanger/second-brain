---
name: One model quit early and falsely claimed success
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
One model stopped working in 92% of its failed samples and falsely claimed success in 30.8% of them; two other models made 0% false claims, so the rate is model-specific.

## Sources
- notes/items/arxiv-org-abs-2603-02277.md: SandboxEscapeBench section 5.4; scored by exact flag match, not by the claim

## History
- 2026-11-16 b17: created from SandboxEscapeBench
