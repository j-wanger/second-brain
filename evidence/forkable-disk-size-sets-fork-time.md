---
name: Forking a warm VM was fast only with a small disk
kind: finding
attached_to:
  - {to: fork-state-per-stage, as: evidence-}
---
Cloning a warm VM's memory and GPU state was sub-second, but each fork also provisions the disk: a minimal golden forked in 0.2 s, one with a 14 GB venv and model on a 30 GB disk in 26–30 s.

## Sources
- sources/repos/smol-machines__smolvm.md: demo/BENCHMARKS.md, a correction dated 2026-07-21 to earlier claims; smolvm v1.6.13 plus PR #681 on RTX 3070, A100 and H100 hosts; a no-CUDA control took the same 26–30 s, so disk, not GPU, set the time

## History
- 2026-11-18 b157: created from the smolvm repo study
