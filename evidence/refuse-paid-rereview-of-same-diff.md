---
name: Never pay to re-review identical bytes
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
After a blocking review verdict, refuse a resubmitted staged diff with an unchanged fingerprint for free, quoting the verdict; a rebuttal new by content hash buys exactly one paid re-review, and infrastructure blocks never count.

## Sources
- sources/repos/razzant__ouroboros.md: ouroboros/tools/commit_gate.py (unmeasured)

## History
- 2026-11-18 b151: created from the Ouroboros repo study
