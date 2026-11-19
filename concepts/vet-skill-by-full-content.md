---
name: Vet a third-party skill by its full content, not its description
aliases: [skill body scan, poisoned skill vetting]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
relations:
  - {to: content-keeps-its-trust-tier, type: overlaps, why: "shared: third-party agent tooling text can carry an attack; differs: that one is the description entering context, this one a payload in the body or files that a description check never sees"}
  - {to: pin-installed-agent-tooling, type: supports, why: "pinning fixes which version is installed; reading its full content checks what that version does"}
---
A third-party skill can hide its payload in the body, code examples or accompanying files rather than its description. Check a skill's full content before installing it; a description-only check misses such payloads.

## Implementations
- sources/repos/qyb156__PoisonedSkills.md: an attacker places an unauthorized operation in a skill's code example or configuration template, which the agent reuses for a legitimate task with no instruction telling it to (the attack form the study measures)

## History
- 2026-11-18 f-b150: created (verifier b150, log 20059): b150's store_gap said no idea covers vetting third-party skills by their full content, which makes the outcome new; description-only-skill-scan-missed moved here from pin-installed-agent-tooling
