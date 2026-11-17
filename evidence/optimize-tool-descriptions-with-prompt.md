---
name: Optimize tool descriptions together with the instructions
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
In reflective prompt optimization, make the candidate the global instructions plus every tool description, and oblige the reflector to revise the implicated tool's description after a tool-selection error.

## Sources
- notes/items/arxiv-org-abs-2604-19821.md: JTPRO Sec. 4 and Algorithm 1; the claimed ablation of joint against either part alone was not found

## History
- 2026-11-17 b70: created from JTPRO
