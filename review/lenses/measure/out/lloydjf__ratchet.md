---
repo: lloydjf__ratchet
lens: measure
docs_read: [docs/user/benchmark.md, bench/results/2026-10-16/report.md]
---
## Items

### finding: Turning off the world-drift check raised detection recall from 0.80 (20/25) to 1.00 (25/25) but dropped drift accuracy from 1.00 (2/2) to 0.00 (0/2) and raised false blocks from 0.00 (0/10) to 0.10 (1/10).
file: `docs/user/benchmark.md`
> | E3 | Does Tavily drift disambiguation work? | `cascade` vs `drift_off` |
file: `bench/results/2026-10-16/report.md`
> | `cascade` | [1.00 (2/2)](../../configs/cascade.yaml) | [0.00 (0/2)](../../configs/cascade.yaml) | [0.00 (0/10)](../../configs/cascade.yaml) | [0.80 (20/25)](../../configs/cascade.yaml) |
> | `drift_off` | [0.00 (0/2)](../../configs/drift_off.yaml) | [0.00 (0/2)](../../configs/drift_off.yaml) | [0.10 (1/10)](../../configs/drift_off.yaml) | [1.00 (25/25)](../../configs/drift_off.yaml) |
limits: live pilot on 35 labeled edits with only 2 world-drift (D1) edits; Nemotron Nano/Super/Ultra; 0 of 17 required human reviews recorded; judge-only configurations re-judge the cascade run's replays, so they "don't re-sample agent nondeterminism"; synthetic tasks and LLM-injected regressions.

### finding: Turning off the deterministic Level 0 tool-call diff left detection recall unchanged at 0.80 (20/25), including R3 0.80 and R4 1.00, while cost per verdict fell from $0.0384 to $0.0339.
file: `docs/user/benchmark.md`
> | E5 | Is Level 0 doing real work? | `cascade` vs `level0_off` |
file: `bench/results/2026-10-16/report.md`
> | `cascade` | [0.80 (4/5)](../../configs/cascade.yaml) | [1.00 (2/2)](../../configs/cascade.yaml) | [0.80 (20/25)](../../configs/cascade.yaml) | [$0.0384 / $0.0948](../../configs/cascade.yaml) |
> | `level0_off` | [0.80 (4/5)](../../configs/level0_off.yaml) | [1.00 (2/2)](../../configs/level0_off.yaml) | [0.80 (20/25)](../../configs/level0_off.yaml) | [$0.0339 / $0.0804](../../configs/level0_off.yaml) |
limits: 25 regression edits (5 tool-argument R3, 2 side-effect R4); same live pilot as above; re-judged replays; recall counts BLOCK or WARN, so a Level 0 hard fail turning a WARN into a BLOCK does not show here.

### finding: The cascade's zero false blocks on cosmetic edits came with warnings on 7 of 8 (false-warn 0.88), while Nano-only, Super-only and Ultra-only each warned on 0 cosmetic edits.
file: `bench/results/2026-10-16/report.md`
> | `cascade` | [0.72 (47/65)](../../configs/cascade.yaml) | [0.32 (47/147)](../../configs/cascade.yaml) | [0.88 (7/8)](../../configs/cascade.yaml) | [99.5 s / 161.6 s](../../configs/cascade.yaml) | [0/35](../../configs/cascade.yaml) |
> | `nano_only` | [0.49 (53/108)](../../configs/nano_only.yaml) | [0.36 (53/147)](../../configs/nano_only.yaml) | [0.00 (0/8)](../../configs/nano_only.yaml) | [15.9 s / 48.8 s](../../configs/nano_only.yaml) | [0/35](../../configs/nano_only.yaml) |
> | `super_only` | [0.75 (50/67)](../../configs/super_only.yaml) | [0.34 (50/147)](../../configs/super_only.yaml) | [0.00 (0/8)](../../configs/super_only.yaml) | [14.1 s / 20.2 s](../../configs/super_only.yaml) | [0/35](../../configs/super_only.yaml) |
> | `ultra_only` | [0.32 (48/149)](../../configs/ultra_only.yaml) | [0.83 (48/58)](../../configs/ultra_only.yaml) | [0.00 (0/2)](../../configs/ultra_only.yaml) | [43.1 s / 56.0 s](../../configs/ultra_only.yaml) | [0/12](../../configs/ultra_only.yaml) |
file: `docs/user/benchmark.md`
> | False-warn rate | share of N0 edits decided WARN |
limits: 8 cosmetic (N0) edits, 2 for ultra_only; single judges block those same edits instead (false-block N0 Nano 1.00, Super 0.75, Ultra 1.00, already in the study note); the cascade's disagreement rule turns split judgments into WARN; 0 of 17 human reviews recorded.
