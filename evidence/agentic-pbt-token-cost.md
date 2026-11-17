---
name: "A property-testing agent used millions of tokens per module"
status: dropped
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
An agent writing and triaging property tests used about 2.37 million tokens per module over about 110 turns, against $5.87 per module.

## Sources
- notes/items/gh-mmaaz-git-agentic-pbt.md: paper results via repo note

## History
- 2026-11-16 b55: created, from the agentic-pbt repo note
- 2026-11-16 f-b55: dropped (verifier b55, log 8452): a bare cost with no accuracy or baseline beside it is not evidence on cost-beside-accuracy; the token figure folded into agentic-pbt-reports-half-valid's repo Sources line
