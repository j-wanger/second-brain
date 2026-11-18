---
name: "The channel a rule arrives through changes whether it is followed"
kind: finding
attached_to:
  - {to: content-keeps-its-trust-tier, as: evidence+}
---
The channel a rule reaches the agent through can change whether it is followed. In one study, the same rule held better as an organization document or policy tool than when the user stated it.

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench delivered each rule four ways (user states it, user has the agent write it to a file, retrieved document, policy tool)

## History
- 2026-11-18 c: demoted from idea rule-channel-changes-compliance: Fails (1): 'In one study, the same rule held better as an organization document or policy tool than when the user stated it' is a measured result; it supports giving a source's channel a 'trust tier' that governs its weight.
