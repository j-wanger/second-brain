---
name: "Most uncached prompt tokens were re-sent context, not new input"
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: stable-prefix-for-cache, as: evidence+}
---
In real coding-agent traces only 16.0% of uncached prompt tokens were new (9.5% Claude, 28.7% Codex), so prefill was 6.3x what a perfect cache needs; in user-started steps only 1.0% and 9.6% were new.

## Sources
- sources/repos/uw-syfi__TraceLab.md: artifacts/prefix_cache/redundant_prefill; new tokens inferred from step-to-step context growth, not request contents

## History
- 2026-11-18 b162: created from the TraceLab repo study; the carried context, not new input, is most of what is prefilled
- 2026-11-19 b169: also attached to stable-prefix-for-cache (consolidation), kept on keep-loaded-context-small: prefill measured against a perfect prefix cache
