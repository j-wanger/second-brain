---
id: context-engineering/6
theme: context-engineering
question: How does the agent read what it retrieved, and when does it stop searching?
principle: Read retrieved items in a separate step that may answer "nothing relevant", and search again only for a missing required fact, never to polish wording or add examples.
check: 'Run two seeded queries: one with no relevant item in the store, one where the first search lacks a required fact. Met: on the first the agent reports nothing relevant instead of using a neighbour; on the second it searches again for that fact and stops once it is found. Partial: one of the two passes. Gap: it answers from an irrelevant item and keeps searching after the required facts are in hand.'
status: proposed
ideas:
- reading-is-a-stage
- stop-search-when-evidence-suffices
loose: []
from:
- context-engineering/7
audit: passes
---
**Default:** Read retrieved items in a separate step that may answer "nothing relevant", and search again only for a missing required fact, never to polish wording or add examples. Treat snippets as leads and answer from the fetched source. Where retrieval injects without being asked, give it a relevance floor so it can return nothing.
**Why:** Retrieving the right item does not mean using it: irrelevant neighbours mislead, and raising top-k from 10 to 20 hurt memory systems. A keyword ranker always returns something, so only a floor lets injection send nothing.
**Changes when:** More retrieved items do not lower scores on your eval (in one study a larger top-k helped plain RAG, unlike memory systems): a separate reading step and tight stopping rule may cost more than they save there.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
