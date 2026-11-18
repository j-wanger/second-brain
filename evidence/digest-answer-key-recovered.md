---
name: Hiding a coverage answer key behind a digest let 68.5% be recovered
kind: finding
attached_to:
  - {to: records-out-of-the-agents-reach, as: evidence+}
---
A per-unit digest meant to hide a review gate's answer key, shipped beside the site count and line span, let 68.5% of a 154-unit corpus's site lines be recovered in seconds. The gate measures honest reviewers, not adversaries.

## Sources
- sources/repos/trailofbits__skills.md: plugins/c-review/AGENTS.md; one corpus; the attack was run by the authors, not by a model; every input the gate reads is writable by the agents it scores

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
