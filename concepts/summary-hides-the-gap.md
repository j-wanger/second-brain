---
name: A plausible summary may stop the agent going back to the source
aliases: [explicit gap over paraphrase, pointers not prose]
kind: principle
parent: small-always-loaded-layer
hubs:
  - {hub: context-budget, role: primary}
  - {hub: missing-information, role: also}
relations:
  - {to: tool-output-states-its-limits, type: overlaps, why: "shared: text that hides its own incompleteness is taken as complete; differs: that one is a tool's returned text stating caps, this one a summary standing in for dropped context"}
status: dropped
demoted_to: summary-hides-the-gap
---
Applied to shortened context: in one study LLM summaries drew fewer re-reads of opened files than dropping content, which the authors read as the summary satisfying the agent (untested). Pointers and exact excerpts over prose had one small replay's support.

## Implementations
- notes/items/arxiv-org-abs-2609-26779.md: CliffCompaction's authors read fewer re-reads under LLM summaries as the summary satisfying the agent; the note applies it to briefs and handoffs: paths and exact commands to re-run, not prose summaries of file contents (inferred)

## History
- 2026-11-17 b81: created from CliffCompaction; a child of small-always-loaded-layer, which says on-request fetch works only if the agent fetches; this adds that a summary suppresses the fetch and an explicit gap triggers it
- 2026-11-17 f-b81: statement hedged (verifier b81, log 12328): the satisfying mechanism is the authors' reading of a re-read count, and fewer re-reads are equally explained by the summary holding what was needed; the pointers prescription is the note's inference
- 2026-11-17 b101: patch-cuts-point-to-the-rest (technique) attached from the OpenHands extensions repo; statement unchanged
- 2026-11-17 b101: refined with the OpenHands extensions PR reviewer; statement unchanged
- 2026-11-17 f-b101: patch-cuts-point-to-the-rest detached and the OpenHands extensions Implementations line removed (logs 14538, 14539): the line restated that technique, which belongs on tool-output-states-its-limits; one outcome per item (verifier b101, log 14539); statement unchanged
- 2026-11-17 b120: generic-compaction-forced-re-exploration (evidence+) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 b120: statement reworded: 'is inferred' became support from one small replay, as generic-compaction-forced-re-exploration measured file:line quoting raising re-explore coverage
- 2026-11-17 b132: compaction-kept-few-identifiers-index-recovered (evidence+) attached from the dsh-soul repository note; statement unchanged
- 2026-11-18 c: demoted to finding summary-hides-the-gap on small-always-loaded-layer: It is a measured result ('in one study LLM summaries drew fewer re-reads... than dropping content', mechanism 'untested') supporting small-always-loaded-layer's 'index and pointers, not content'.
