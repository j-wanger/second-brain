---
name: An LLM secret judge's flags were mostly not genuine secrets
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
A two-model judge for security smells in agent pull requests scored precision 0.908 and recall 0.775 on 376 hand-labelled files, yet only 74 of 272 coded secret flags (27.2%) were genuine secrets.

## Sources
- notes/items/arxiv-org-abs-2607-12428.md: Sec. 2.1-2.2; zero-shot quantized local judges, results unioned; two human coders

## History
- 2026-11-16 b65: created from the agent pull-request security-debt paper
