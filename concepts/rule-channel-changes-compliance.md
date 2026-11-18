---
name: The channel a rule arrives through changes whether it is followed
aliases: [rule delivery channel]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: content-keeps-its-trust-tier, type: overlaps, why: "shared: how the agent treats text depends on the channel it came through; differs: that one keeps untrusted content from being promoted, this one says a rule from an organizational channel is obeyed more than the same rule from the user"}
status: dropped
demoted_to: rule-channel-changes-compliance
---
The channel a rule reaches the agent through can change whether it is followed. In one study, the same rule held better as an organization document or policy tool than when the user stated it.

## Implementations
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench delivered each rule four ways (user states it, user has the agent write it to a file, retrieved document, policy tool)

## History
- 2026-11-16 f-b59: created (verifier b59, log 9127): b59 attached policy-channel-rules-held to enforce-advice-at-action-points as the nearest idea while its store_gap said no idea covers the rule's delivery channel; PROCESS makes that outcome new
- 2026-11-17 f-fix-b63: ARCBench line describes only the setup (verifier fix-b63, log 10332): the 0% result is held by the attached finding policy-channel-rules-held; statement unchanged
- 2026-11-18 c: demoted to finding rule-channel-changes-compliance on content-keeps-its-trust-tier: Fails (1): 'In one study, the same rule held better as an organization document or policy tool than when the user stated it' is a measured result; it supports giving a source's channel a 'trust tier' that governs its weight.
