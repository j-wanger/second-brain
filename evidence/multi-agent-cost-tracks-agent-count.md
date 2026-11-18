---
name: Multi-agent review cost followed agent count, not prompt length
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Across a rewrite, per-agent cost stayed flat, 76,124 to 78,242 tokens (1.03x), while agent count went 14 to 34 (2.43x), and total followed agent count. Simplifying prompts was cost-neutral per agent, and recall went up.

## Sources
- sources/repos/trailofbits__skills.md: plugins/c-review/AGENTS.md; one rewrite comparison on the internal harness; recall gain not quantified; model not stated

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
