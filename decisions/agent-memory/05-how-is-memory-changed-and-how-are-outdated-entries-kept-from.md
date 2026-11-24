---
id: agent-memory/5
theme: agent-memory
question: How is memory changed, and how are outdated entries kept from the agent?
principle: Change memory only by adding entries and retiring old ones, never rewriting entry text in place, and filter retired, superseded or invalid entries out before the agent reads memory.
check: 'Inspect every code path that changes stored memory and the retrieval path. Met: no path overwrites an entry''s text; corrections create a new linked entry and the old is marked invalid or superseded, or deleted whole; entries marked superseded, invalid or retired are excluded before the agent reads them; unresolved conflicts are shown marked as contested; entries depending on an invalidated one are marked stale or unknown. Partial: entries are append-only and filtered, but a derived layer (profile, playbook, summary) is revised step by step by a model from its own previous version rather than rebuilt whole from the entries, or is used in place of the entries, or contested or dependent marking is missing, or invalid entries reach the agent marked but not filtered out. Gap: any path (model, API or code) overwrites or merges entry text in place, or invalid entries reach the agent unfiltered and unmarked.'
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
**Default:** Change memory only by adding entries and retiring old ones, never rewriting entry text in place, and filter retired, superseded or invalid entries out before the agent reads memory. A correction is a new entry linked to the old, which is marked invalid or removed whole. Deduplicate by code, never by a model rewriting entries. Entries and their revision history are the authority; derived layers (summaries, indexes, a current-state profile) may be rebuilt whole from the current entries, but not revised step by step by a model from their own last version, and never in place of the entries they are built from. Supersede only on an explicit update, never a text cue; keep values that hold under different conditions side by side, and show unresolved conflicts marked contested. Store each unknown quantity as its own entry, so a verdict retires only the quantity it tests, and mark entries depending on an invalidated one stale, or unknown when nothing replaces it. Which entries to retire follows [decision: "When is a memory entry retired, and how is a cleanup judged?"].
**Why:** Under repeated model consolidation seven frameworks on five backbones rose then fell while one-shot consolidation held, and a backend merging the whole profile per step trailed full context (0.454 vs 0.503). Agents do not reliably let a newer fact override an older one, and closing old facts by a text cue was wrong every time.
**Changes when:** Your eval shows in-place revision beating add-and-retire (one single, unchecked run had an overwrite-after-failure policy ahead by 0.7 points), or only the latest state of one profile matters (one library recommends a single profile updated in place, unmeasured).

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-24: corrected after independent review: derived summaries, indexes and current-state views may be rebuilt from the entries; only step-by-step model revision of a derived layer, or one replacing the entries, is scored down; authoritative entries and revision history stay append-only
- 2026-11-24: second correction after review check: Default, check and History now say the same thing about derived layers: rebuilding whole from the entries is Met; step-by-step model revision from the layer's own last version, or using the layer in place of the entries, is Partial; missing contested or dependent marking is a separate Partial case, and in-place model edits of entry text are Gap
- 2026-11-24: check closed per review checker: marked-but-unfiltered is Partial; any in-place overwrite is Gap
