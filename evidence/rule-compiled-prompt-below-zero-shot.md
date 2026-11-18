---
name: A profile-compiled prompt started far below zero-shot and search did not close the gap
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
On one real model and task, the profile-compiled starting prompt scored 0.1521 and 0.1214 against 0.6655 zero-shot; after 8-rollout search its holdout reached 0.5705 and 0.1334, against 0.6692 zero-shot.

## Sources
- sources/repos/lanshi17__APC.md: experiments/apcbench/real_financial.json; holdout n=15, validation n=6, one seed per row, zero-shot on a different seed

## History
- 2026-11-18 b138: created from the APC repo study
