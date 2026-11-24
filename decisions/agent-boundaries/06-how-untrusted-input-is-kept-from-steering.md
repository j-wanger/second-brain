---
id: agent-boundaries/6
theme: agent-boundaries
question: How untrusted input is kept from steering
status: proposed
ideas:
- content-keeps-its-trust-tier
- lethal-trifecta
- pin-installed-agent-tooling
- untrusted-input-cannot-choose-actions
- vet-skill-by-full-content
---
**Default:** an agent that reads private data, reads attacker-influenced content and can send data out can be made to leak; remove one leg [[lethal-trifecta]]. Where possible, defend by construction: after untrusted input, it cannot trigger a consequential action [[untrusted-input-cannot-choose-actions]]. Content keeps its source's trust tier; tool, file and web output never speaks as the user [[content-keeps-its-trust-tier]]. Treat registry tooling as input: pin it, scripts off [[pin-installed-agent-tooling]], and vet a skill by its full content [[vet-skill-by-full-content]].
**Why:** adaptive attacks broke prompting and trained defenses [[adaptive-attacks-break-defenses]]; a forged user line in tool output became a user instruction on flattening harnesses [[compaction-launders-forged-user-lines]].
**Changes when:** construction costs too much utility for a broad agent [[camel-utility-cost]]; that favours narrower agents, not detection.

## History
- 2026-11-23: extracted verbatim from themes/agent-boundaries.md section 6; ideas placed by the principles dry run (review/principles/)
