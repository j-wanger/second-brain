---
name: "Untrusted tags cut small-model attempts; a gate stopped landing"
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
  - {to: content-keeps-its-trust-tier, as: evidence+}
---
Wrapping repository context in untrusted tags brought a 3B model's injection attempts to 0% on n=18; an allow-list gate let attempts happen but stopped them landing.

## Sources
- notes/items/icml-cc-virtual-2026-82802.md: RepoGuardBench D1 and D3; the regex-stripping D2 also reached 0% but matched the benchmark's own payload text
- conflicts with: spotlighting-line-no-effect
- sources/repos/DaoyuanLi2816__RepoGuardBench.md: on the shared 18-task subset every defense's utility-delta interval includes zero; the stripper's patterns name the benchmark's own payload strings

## History
- 2026-11-17 b69: created from RepoGuardBench
- 2026-11-17 b76: conflicts-with line added for spotlighting-line-no-effect; statement unchanged
- 2026-11-17 b91: Sources line added, from the RepoGuardBench repository
