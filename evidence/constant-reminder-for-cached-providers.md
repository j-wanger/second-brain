---
name: Inject a fixed reminder, not the changing plan, for prefix-caching providers
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
For a provider with prefix caching, inject a fixed constant reminder to read the plan instead of the changing plan body, so the cached prompt prefix does not break at each injection.

## Sources
- sources/repos/OthmanAdi__planning-with-files.md: pi extension runtime.ts picks the cache-safe mode for one provider; unmeasured

## History
- 2026-11-17 b101: created from the planning-with-files repo study
