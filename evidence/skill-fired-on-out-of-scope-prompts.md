---
name: A skill fired on a fifth of out-of-scope prompts despite exclusions
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence-}
  - {to: keep-loaded-context-small, as: mixed}
---
On 25 prompts run 3 times each, a skill fired on 88% of in-scope and 21% of out-of-scope prompts after its description named exclusions, against 81% and 20% before; a named exclusion still fired 3 of 3.

## Sources
- sources/repos/jameskomo__config-drift-checker.md: docs/user-guide.md; one skill; the authors say the 95% ranges overlap, so the change is within the noise

## History
- 2026-11-17 b133: created from the config-drift-checker repo study
- 2026-11-18 f-b133: also evidence- on small-always-loaded-layer: on-request loading misfired (12% in-scope misses, 21% false fires), as the store files skill-invocation-46-to-99-percent and skills-uninvoked-despite-prompt (verifier b133, log 18343)
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): a description revision did not move trigger rates beyond noise
- 2026-11-19 f-b169: verifier b169 (log 22815): restored to keep-loaded-context-small (mixed, as owner-ruled), kept on tool-interface-is-context (evidence-): on-request misfires are the absorbed fetch condition
