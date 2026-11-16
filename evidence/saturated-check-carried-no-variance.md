---
name: A heavily weighted check at its ceiling carried almost no variance
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
A deterministic check sat at its ceiling in 99% of runs: weighted 0.55 in a composite, it carried 1.5% of the composite's variance, so passing reduced to the model judge's threshold.

## Sources
- notes/items/neurips-cc-virtual-2026-172912.md: the authors' audit of their own composite score; abstract only, full text unreachable

## History
- 2026-11-16 b12: created from the persistent constraint compliance audit
