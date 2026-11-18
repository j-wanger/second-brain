---
name: Split verification into small groups so no verifier holds every finding
kind: technique
attached_to:
  - {to: more-findings-dilute-each, as: technique}
---
Never give the whole findings list to one verifier. Run verifiers in parallel, one per directory group, merging directories with under 2 findings, since a verifier holding the full list anchors on the first few and rubber-stamps the rest.

## Sources
- sources/repos/umputun__revmux.md: .claude/rules/pipeline.md and app/pipeline/verify.go; the anchoring claim is the author's, unmeasured

## History
- 2026-11-18 b161: created from the revmux repo note
