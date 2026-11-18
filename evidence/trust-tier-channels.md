---
name: "Map each content source to a message channel, never promoted"
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Map trust tiers to message channels: operator text to system, user text to user, tool, file and web output to tool results or an escaped data frame. Content is never promoted to a higher tier.

## Sources
- notes/items/gh-pydantic-pydantic-ai.md: agent docs of one framework; unmeasured beyond one framing probe
- notes/items/arxiv-org-abs-2610-29869.md: Compaction Laundering's root fix: escape role labels inside untrusted content before flattening, keep messages typed, or give summaries their own role (proposed, not directly tested)
- notes/items/arxiv-org-abs-2611-01043.md: untrusted text is a string type set by the channel it arrived through, never by its content
- sources/repos/agentclientprotocol__agent-client-protocol.md: client-supplied instructions go to the system or developer slot, since as user-role messages they compete with user content

## History
- 2026-11-16 b14: created from Pydantic AI
- 2026-11-16 f-b14: moved from write-provenance-gate to the new idea content-keeps-its-trust-tier (verifier b14: the b14 store_gap said write-provenance-gate covers memory writes, not what enters the prompt, so the outcome is new)
- 2026-11-16 b19: Sources line added from Compaction Laundering
- 2026-11-16 b43: Sources line from Dependable Agents Need Hard and Fuzzy Rules; statement unchanged
- 2026-11-17 b111: Sources line from the Agent Client Protocol repo study; statement unchanged
- 2026-11-18 b152: Sources line from the Governance-Agents repo study
- 2026-11-18 f-b152: verifier b152 (log 20344): the same repository's same claim is already cited on this item: notes/items/arxiv-org-abs-2611-01043.md already cites the channel-set string type; ricodoco__Governance-Agents line removed; statement unchanged
