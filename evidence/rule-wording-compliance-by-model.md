---
name: One rule's wording moved compliance, and the best wording differed by model
kind: finding
attached_to:
  - {to: match-instruction-form-to-failure, as: evidence+}
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Compliance with one instruction-file rule by wording (prescriptive, explanatory, conditional, prohibitive): opus-5 78.0/77.2/64.2/70.7; sonnet-5 71.6/49.4/35.6/17.3; gpt-oss 6.7/20.4/0.8/0.4; Qwen3-Coder under 1.5 everywhere.

## Sources
- notes/items/arxiv-org-abs-2611-04367.md: 86 CTXbench tasks x 4 styles x 3 reps per arm; one sentence per style, so style is confounded with text; the prohibitive text is a double negative

## History
- 2026-11-16 b59: created from the AGENTS.md wording paper
