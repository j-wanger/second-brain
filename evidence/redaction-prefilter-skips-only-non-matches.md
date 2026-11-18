---
name: A redaction prefilter may skip only values that cannot match
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Redact environment values, argument values, headers, URL query values and paths before uploading agent configs; a cheap prefilter may send any value on to the full secret scan, but may exempt from it only values that could never match.

## Sources
- sources/repos/snyk__agent-scan.md: src/agent_scan/redact.py; the prefilter skips only short lowercase alphabetic tokens (unmeasured)

## History
- 2026-11-18 b157: created from the Snyk agent-scan repo study
