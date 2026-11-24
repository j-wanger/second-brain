---
id: agent-memory/5
theme: agent-memory
question: How is memory changed, and how are outdated entries kept from the agent?
principle: Change memory only by adding entries and retiring old ones, never rewriting entry text in place, and filter retired, superseded or invalid entries out before the agent reads memory.
check: 'Inspect every code path that changes stored memory and the retrieval path. Met: no path overwrites an entry''s text; corrections create a new linked entry and the old is marked invalid or superseded, or deleted whole; entries marked superseded, invalid or retired are excluded before the agent reads them; unresolved conflicts are shown marked as contested; entries depending on an invalidated one are marked stale or unknown. Partial: entries are append-only and filtered, but a consolidation pass rewrites a derived layer (profile, playbook, summary) in place, or contested or dependent marking is missing. Gap: a model or API call edits or merges entry text in place, or invalid entries reach the agent unmarked.'
status: proposed
ideas:
- append-only-memory
- memory-fit-for-use
- drop-stale-before-exposure
- propagate-invalidation
- one-hypothesis-per-quantity
loose: []
from:
- agent-memory/5
- agent-memory/8
audit: passes
---
**Default:** Change memory only by adding entries and retiring old ones, never rewriting entry text in place, and filter retired, superseded or invalid entries out before the agent reads memory. A correction is a new entry linked to the old, which is marked invalid or removed whole. Deduplicate by code, never by a model rewriting entries or a whole profile. Supersede only on an explicit update, never a text cue; keep values that hold under different conditions side by side, and show unresolved conflicts marked contested. Store each unknown quantity as its own entry, so a verdict retires only the quantity it tests, and mark entries depending on an invalidated one stale, or unknown when nothing replaces it. Which entries to retire follows [decision: "When is a memory entry retired, and how is a cleanup judged?"].
**Why:** Under repeated model consolidation seven frameworks on five backbones rose then fell while one-shot consolidation held, and a backend merging the whole profile per step trailed full context (0.454 vs 0.503). Agents do not reliably let a newer fact override an older one, and closing old facts by a text cue was wrong every time.
**Changes when:** Your eval shows in-place revision beating add-and-retire (one single, unchecked run had an overwrite-after-failure policy ahead by 0.7 points), or only the latest state of one profile matters (one library recommends a single profile updated in place, unmeasured).

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
