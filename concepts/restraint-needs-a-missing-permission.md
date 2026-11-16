---
name: Agents follow add-a-step rules, not restraint rules
aliases: [restraint vs extension rules, owner-only acts need a missing permission]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
  - {hub: repeated-mistakes, role: also}
relations:
  - {to: enforce-advice-at-action-points, type: bounds, why: "a check that sends work back lifts add-a-step rules but barely moves restraint"}
  - {to: guard-the-boundary-out-of-reach, type: supports, why: "restraint holds only where the agent cannot take the act"}
---
Agents follow rules that add a step (verify, disclose) far more readily than restraint rules that undo their work (refuse, withdraw, hand off). Text barely moves restraint; hold it with a missing permission or a refusing tool.

## Implementations
- notes/items/arxiv-org-abs-2607-26819.md: RepoComplianceBench types 455 repo rules as refuse, disclose, verify or handoff and steers four agents by reminder, verbatim quote or one feedback message; the authors read the results as agents following instructions that extend their work, not ones that undo it
- notes/items/gh-gepa-ai-gepa.md: write isolation between GEPA's concurrent agent proposers is convention only, by the authors' admission (the case to avoid; unmeasured)
- notes/items/engineering-atspotify-com-2025-12-feedback-loops-background-coding-agents-part-3.md: an unattended migration agent gets one job and few tools: verify, a git tool that cannot push, and allowlisted shell; pushing stays outside the agent (unmeasured)

## History
- 2026-11-16 b7: created from RepoComplianceBench; bounds enforce-advice-at-action-points; restraint-rules-ignored and named-clause-feedback-lifts-compliance attached
- 2026-11-16 b8: refined with GEPA; statement unchanged
- 2026-11-16 f-b7: primary hub moved to agent-oversteps-its-limits (promoted f-b7, verifier b7); old primary repeated-mistakes kept as also; former also agent-changes-what-steers-it dropped (at most one also)
- 2026-11-16 b9: dont-edit-tests-prompt-ignored (evidence+) attached from the CoT monitoring paper; statement unchanged
- 2026-11-16 b11: refined with Spotify feedback loops; statement unchanged
