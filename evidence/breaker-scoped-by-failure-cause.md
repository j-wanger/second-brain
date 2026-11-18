---
name: Scope a circuit breaker by the cause of failure
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
For an external classifier called from many points, count transport failures in one scope shared by all points and unmappable answers in a scope per point; 3 consecutive failures open a scope for 600000 ms, then one trial call.

## Sources
- sources/repos/nirecom__agents.md: hooks/lib/jev/breaker.js, docs/architecture/jev.md; while open, the judgment falls back to the model judge (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
