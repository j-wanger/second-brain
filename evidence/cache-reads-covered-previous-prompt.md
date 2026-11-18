---
name: Consecutive requests reused nearly all of the previous prompt from cache
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
In 33 comparable consecutive same-model requests from one agent's sessions, 30 had cache reads covering at least about 96% of the previous prompt, judged from usage, not payload comparison, on one provider.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/07-cache-investigation.md; 4 session files, one provider; the authors warn not to extrapolate and did not prove the causes of the misses

## History
- 2026-11-18 b151: created from the mu repo study
