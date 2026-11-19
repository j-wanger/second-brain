---
name: A text-only judge of review comment type agreed only moderately with humans
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: measure-labeller-agreement, as: evidence+}
---
On 100 bot review comments, two human annotators agreed at kappa 0.80 and 0.86, while a model judge reading only the comment text, not the code, agreed with their settled labels at kappa 0.42.

## Sources
- notes/items/arxiv-org-abs-2510-05450.md: Sec. III-C, Fig. 2; GPT-4.1 classifier

## History
- 2026-11-17 b82: created from the Atlassian review comment type study (arXiv 2510.05450)
- 2026-11-19 f-b168: verifier b168 (log 22448): attached to measure-labeller-agreement as evidence+: the two humans' agreement (kappa 0.80, 0.86) is reported beside the judge's (0.42), the comparison the idea asks for
