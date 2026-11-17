---
name: Check a setting by its effect, not its form
aliases: [setting with no effect, option never wired, inert switch]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: check-ranking-by-order, type: overlaps, why: "shared: a configured value can be accepted and still change nothing that matters; differs: that one is ranking weights checked by result order, this one any setting"}
  - {to: check-agent-config-in-code, type: overlaps, why: "shared: an agent's setup can be silently unwired; differs: that one catches malformed configuration by form, this one a well-formed setting with no effect"}
---
A well-formed setting can have no effect, for example an off switch wired as one term of an OR. Check a setting by the behaviour it changes, such as request counts with and without it.

## Implementations
- notes/items/gist-github-com-flamerix-ai-c3905705cc4205e5de3011fa2e74efce.md: the authors compare forks per run with no hook, the hook loaded but passive, and the hook active (5 / 5 / 0), and count requests by source

## History
- 2026-11-17 f-b78: created (verifier b78, log 11913): b78's store_gap said no idea says to verify a setting by its observed effect, which makes the outcome new; disable-option-never-disabled moved here from check-agent-config-in-code
