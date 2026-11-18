---
name: Code checks each cited value before a model jury sees the claim
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before a model jury judges a claim, code checks that the cited source file exists and contains the exact cited number; it fails closed, favouring false negatives, and leaves the jury only support that is real but possibly wrong.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: tools/evidence_check.py, skills/shared-references/evidence-precheck.md; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; a code pre-check that catches invented citations before the model jury
