---
name: Change content only where it enters the agent's state
aliases: [honest ledger, never rewrite what the model saw]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: derived-memory-drifts, role: primary}
  - {hub: context-budget, role: also}
relations:
  - {to: stable-prefix-for-cache, type: overlaps, why: "shared: earlier messages are not edited in place; differs: that one keeps the prefix stable for the cache, this one keeps the agent's record of what happened true"}
  - {to: content-keeps-its-trust-tier, type: overlaps, why: "shared: incoming text is handled by where it came from; differs: this one says to clean incoming text once at entry and never edit the model's own words"}
  - {to: reduce-bulky-input-before-the-model-reads-it, type: overlaps, why: "shared: shrinking content where it enters context"}
---
Clean or shrink content where it enters the agent's state, never afterwards: do not trim, dedupe or re-render history the model saw, or edit what it wrote, to save cost. A record that must degrade is logged, not silently changed.

## Implementations
- sources/repos/eous__turnstone-memory.md: the honest-ledger rule: replay what happened, fabricate an acknowledgment if needed but never an outcome, and transform only new uploads, keeping stored images intact (unmeasured)
- sources/repos/eous__turnstone-memory.md: at trust boundaries only incoming text (tool results, attachments, other participants) is cleaned; assistant turns, reasoning and tool-call arguments stay as written, and the compaction summarizer's output is saved as written (unmeasured)
- sources/repos/headroomlabs-ai__headroom.md: compress only the newest blocks, the live zone; system prompt, tools and older turns are never touched, since dropping or summarizing old messages busts the prompt cache on every event (unmeasured)
- sources/repos/headroomlabs-ai__headroom.md: an analysis ranks admission control at the tool-call boundary (block, redirect, sandbox, externalize) as cheaper than compressing at the API boundary, since it never touches the wire request (unmeasured)
- sources/repos/kirodotdev__KiroCrew.md: an oversized image stored by a successful turn made every later turn fail once enough accumulated, since history replays each turn; caps must hold at capture, and an already-stored block can only be rewritten (incident, unmeasured)
- sources/repos/langfuse__langfuse.md: a lossy display projection applied server-side made continuations vanish from the live transcript; the fix folds once, at render time, and never projects, prunes or reorders messages on the way to a live agent (unmeasured)
- sources/repos/qybaihe__mu.md: admission at entry beats forgetting (unmeasured)
- sources/repos/langchain-ai__open-swe.md: before each call the thread's history is rewritten into a form the destination provider accepts, since routing or fallback can send blocks one provider wrote to another that rejects them (the case to avoid, unmeasured)
- sources/repos/Arize-ai__phoenix.md: a model-response hook rewrites a provider-native tool call the harness never configured, which has no result, into an ordinary function tool call to keep history valid (the case to avoid, unmeasured)

## History
- 2026-11-17 b123: created from the turnstone-memory repo study; no idea covered keeping the model's view of its own history unaltered for its own sake
- 2026-11-17 b123: Implementations line from the turnstone-memory repo study
- 2026-11-17 b130: refined with the headroom repo study; statement unchanged
- 2026-11-17 b130: second line from the headroom repo study (admission before context); statement unchanged
- 2026-11-17 f-b123: resolved as partial, overlaps relations mirrored on stable-prefix-for-cache and content-keeps-its-trust-tier (verifier b123, log 17175); append-only-memory checked, it governs stored memory entries, not the conversation the model saw; statement unchanged
- 2026-11-18 b135: refined with the KiroCrew repo study; statement unchanged
- 2026-11-18 b138: Implementations line from the langfuse repo study; statement unchanged
- 2026-11-18 b146: refined with the OpenAI Agents SDK repo study; statement unchanged
- 2026-11-18 f-b146: sources/repos/openai__openai-agents-python.md line removed (verifier b146, log 19664): the SDK's hooks exist to filter and reorder history the model saw, so 'payload edits never persist' is not an instance; marking it the case to avoid would put the body over its cap; statement unchanged
- 2026-11-18 b151: Implementations line from the mu repo study; statement unchanged
- 2026-11-19 f-b169: verifier b169 (log 22530): overlaps relation added to reduce-bulky-input-before-the-model-reads-it; statement unchanged
- 2026-11-19 f-owner: case-to-avoid lines from the open-swe and Phoenix repo studies (owner ruling 2026-11-19: such lines do not count toward the word cap; f-b169 holds, verifier b169 logs 22571 and 22575); statement unchanged
