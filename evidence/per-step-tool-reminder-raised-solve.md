---
name: A per-step reminder to build tools beat the same instruction given once
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On 50 SWE-bench Verified problems with one model, no tool creation solved 62.0%, a tool-creation prompt alone 64.0%, and the prompt plus a reminder after every step 76.0%; one run each, no interval.

## Sources
- notes/items/gh-openautocoder-live-swe-agent.md: paper Table 4; 64% vs 76% is 6 problems, and the bash-only baseline lacks an edit tool

## History
- 2026-11-16 b53: created from Live-SWE-agent
