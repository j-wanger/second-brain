---
name: Real repos' precedent won until an instruction-file rule overrode it
kind: finding
attached_to:
  - {to: state-precedence-between-instruction-files, as: evidence+}
  - {to: build-on-what-the-workspace-holds, as: evidence-}
---
On four pinned open-source repos, error handling followed local precedent in all 945 classifiable runs and response envelope in 85%; a priority rule in the native instruction file raised joint success from 0/120 to 117/120.

## Sources
- notes/items/arxiv-org-abs-2610-38244.md: the rule was harness-loaded and named the exact choice

## History
- 2026-11-16 b52: created from the precedent-or-intent paper
- 2026-11-16 f-b52: attachment to build-on-what-the-workspace-holds changed to evidence- (verifier b52, log 7859): agents followed local precedent unprompted in all 945 classifiable runs
