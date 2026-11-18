---
name: A hidden-test check cost a tiny fraction of the inference it checked
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
One hidden-test check cost about $0.001 and took 16-17 seconds, against estimated first-attempt inference of $9.03 to $22.03 mean per chain.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: cost reducer; estimates assume 98% cache reads, invoices not reconciled; verifier cost excludes provisioning, storage, network and test construction

## History
- 2026-11-17 b113: created from the BOBA-bench repository
