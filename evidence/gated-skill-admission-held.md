---
name: "Gated skill admission held where ungated collapsed"
kind: finding
attached_to:
  - {to: independent-verifier, as: mixed}
---
Per the authors' experiments, where skills could not be cheaply self-vetted, gated admission held 0.90 while ungated collapsed to 0.00; where skills were cheaply self-vettable the gate was redundant, not harmful.

## Sources
- sources/repos/veriker__relyable.md: relyable/skills/README.md, Exp 2 and Exp 3; the experiments are not in this repo, so setup, model and task are not given

## History
- 2026-11-18 b162: created from the relyable repo study; the outside gate mattered only where the agent could not check cheaply itself
- 2026-11-18 f-b162: evidence- added on independent-verifier (verifier b162, logs 21504, 21505): the statement's own Exp 2 limit (where self-vetting was cheap the outside gate added nothing) limits the idea; evidence+ kept
- 2026-11-18 x: attached both for and against independent-verifier; now one mixed attachment (owner ruling: mixed type)
