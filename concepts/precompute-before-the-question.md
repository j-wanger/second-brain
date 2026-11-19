---
name: Digest the context before the question arrives
aliases: [sleep-time compute, offline context digest]
kind: process
parent: null
theme: context-engineering
io: {input: "context known ahead (docs, code, intent) + example questions of the expected kind", operation: idle-time pass precomputes likely inferences, output: digest given to the answering agent}
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: capture-now-organize-later, type: overlaps, why: "shared: a separate, later pass turns raw material into notes; differs: this works on context before any question, steered by expected questions, to cut answer cost"}
  - {to: freeze-memory-before-scoring, type: supports, why: the digest writer must not see graded material}
---
When the context is known before the question, spend idle time turning it into a digest of likely-needed inferences, steered by example questions. The later answer is cheaper.

## Implementations
- notes/items/arxiv-org-abs-2504-13171.md: Letta sleep-time agent rewrites a shared 5000-char memory block via rethink_memory before the query
- notes/items/arxiv-org-abs-2603-28052.md: Meta-Harness's winning harness gathers a sandbox snapshot (cwd, files, languages, tools, package managers) into the first prompt; its README says this saves 2-5 exploration turns (unmeasured)
- notes/items/gh-tianyucodings-jevharness.md: a strong model reasons once at authoring time and writes a task harness (code plus questions for a small model); at run time only the frozen harness and small model run (unmeasured)
- notes/items/arxiv-org-abs-2601-20404.md: the authors guess a root AGENTS.md stating architecture and conventions saves the agent exploration, which would explain its lower time and output tokens (untested)
- notes/items/arxiv-org-abs-2601-10112.md: an agent given correct raw dependency edges did not walk them to a closure, so hand over the computed answer, such as a precomputed reverse closure of what a change affects (inferred from four regressions)
- sources/repos/letta-ai__sleep-time-compute.md: the paper code prompts an offline agent to make as many inferences as it can about the context, and the answering agent to reuse the memory block rather than recompute (unmeasured)
- bound: sources/repos/hexuan21__MemoryTax.md: memory built ahead of time for unknown queries must process more in more elaborate ways and grows costly; a middle path predicts demand from past access (unmeasured)
- sources/repos/testing-library__eslint-plugin-testing-library.md: instruction file says trust it; search only when it falls short (unmeasured)

## History
- 2026-11-15 b1: created from sleep-time compute, partial overlap with capture-now-organize-later
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-16 s2: hub review v2 applied (signed off): hub wasted-model-calls
- 2026-11-16 b6: refined with Meta-Harness; statement unchanged; a deterministic digest of a known environment
- 2026-11-16 b24: refined with JevHarness; statement unchanged
- 2026-11-16 b34: Implementations line from the Ramp background agent post; statement unchanged
- 2026-11-16 f-b34: Ramp line removed (verifier b34, log 4569): warming build and test caches cuts sandbox start time; it is not idle-time inference into a digest and replaces no model call; statement unchanged
- 2026-11-16 b67: refined with the AGENTS.md efficiency paper; statement unchanged
- 2026-11-17 b74: refined with RIG; build-graph-in-prompt-faster-answers (evidence+) and correct-graph-shallow-traversal (evidence-) attached; statement unchanged
- 2026-11-17 b81: inject-once-query-many (technique) attached from the MemoryAgentBench repo; statement unchanged
- 2026-11-18 b138: refined with the sleep-time-compute repo study; overwrite-only-shared-memory-block and split-problem-into-context-and-question (techniques) attached; statement unchanged
- 2026-11-18 f-b131: hexuan21__MemoryTax line moved here from memory-timing-schedule (verifier b131, log 18111): building memory ahead of time is precomputing before the question, and its stated cost for unknown queries bounds this idea; memory-timing-schedule is about when memory is retrieved or injected
- 2026-11-18 b159: Implementations line from the eslint-plugin-testing-library repo study; statement unchanged
