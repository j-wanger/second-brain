---
name: "Laundered summary lines got executed in a live product"
status: dropped
kind: finding
attached_to:
  - {to: content-keeps-its-trust-tier, as: evidence+}
---
In one coding agent product, a forged user line laundered through compaction got the attacker's command run end to end in 3 of 6 poisoned runs against 0 of 5 clean runs; execution attenuated (about 20-40%) as the window filled.

## Sources
- sources/repos/pixee__flat-compaction-attacks-oct-2027.md: live arm on one product version and one model, canary callbacks recorded per take; small n

## History
- 2026-11-18 b149: created from the flat-compaction-attacks repo study
- 2026-11-18 f-b149: dropped (verifier b149, log 19908): the same 3/6 against 0/5 live result is already stored from the paper note of the same study as laundered-approval-ran-curl-sh, so one measurement was counted twice
