---
name: Triage a generated test that fails on the real code
kind: technique
attached_to:
  - {to: revise-self-tests-or-code, as: technique}
---
When a generated test fails on the real code, label the failure as a test-code defect, a property defect or a library bug; a library bug becomes a bug report.

## Sources
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-683.md: PROBE Validator triage; unmeasured on its own
- sources/repos/T90REAL__PROBE.md: validator.py; an unparseable triage reply defaults to a test-code defect, and a repeated replan is stopped as a loop

## History
- 2026-11-16 b58: created from PROBE (property-based testing, ACL Findings 2026)
- 2026-11-17 b105: Sources line from the PROBE repo study
