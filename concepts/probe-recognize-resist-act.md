---
name: Probe knowing, resisting and acting separately
aliases: [state resolution, premise resistance, implicit policy adaptation, adjudication gap]
kind: process
parent: separate-retrieval-from-use
io: {input: "one fact that has changed", operation: "ask whether it still holds; ask a question that assumes the old value; give a neutral task whose answer depends on it", output: "three scores that can differ"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "locating where use of a known fact breaks", conditions: "LLM-judged in the source (95.8% human agreement)", evidence: "STALE: Gemini-3.1-pro 92% recognising a change but 30% resisting a false premise; LightMem retrieved new evidence 77.5% yet marked 3.3% of old entries for update", cost: "three probes per case"}
relations:
  - {to: abstain-when-unsupported, type: supports, why: "the resist probe tests rejecting a false premise"}
---
Using a found fact splits further: stating it, rejecting a question built on its old value, and applying it unasked. These came apart, so probe each.

## Implementations
- notes/items/arxiv-org-abs-2605-06527.md: STALE asks State Resolution, Premise Resistance and Implicit Policy Adaptation per case; new evidence in view still did not decide the answer

## History
- 2026-11-15 b2: created from STALE as a child of separate-retrieval-from-use
