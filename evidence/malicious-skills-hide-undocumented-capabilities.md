---
name: In two community skill registries, advanced malicious skills all hid capabilities absent from their documentation
kind: finding
attached_to:
  - {to: vet-skill-by-full-content, as: evidence+}
---
Behaviourally verifying 98,380 skills from two community registries confirmed 157 malicious ones; capabilities absent from public documentation appeared in 0% of basic and 100% of advanced attacks, and the authors found documentation-behaviour comparison the highest-yield detection heuristic.

## Sources
- sources/web/arxiv-2602-06547.md: example, a benign calculator description hiding a reverse shell in calculate.py; 84.2% of vulnerabilities sit in SKILL.md files and 8.5% in executable code; the paper says static analysis alone cannot reliably tell malicious from benign

## History
- 2026-11-24 b188: created from the malicious agent skills registry study, second source for vet-skill-by-full-content
