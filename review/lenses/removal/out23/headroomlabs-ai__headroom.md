---
repo: headroomlabs-ai__headroom
lens: removal
---
## Items

### instance: Dropped scheduling background deletion of memories found similar by cosine similarity after `memory_save`, because related memories can describe distinct facts; similarity now yields only a consolidation hint, and supersession needs an explicit `memory_update` (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - **memory:** preserve semantically similar memories after `memory_save`. Cosine similarity now produces a consolidation hint only; it no longer schedules a background deletion, because related memories can describe distinct facts. Supersession remains available through the explicit `memory_update` path with a caller-supplied memory ID.
