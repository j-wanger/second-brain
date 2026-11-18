---
name: A client re-serializing the last reply made the proxy rewrite the whole cache
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
When the client re-serialized the model's last reply, a compressing proxy saw diverged history and re-wrote the whole conversation to cache, 66.8K tokens on every long run; replaying the previously forwarded prefix fixed it.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: benchmarks/tool_search_vs_native and prefix_tracker.py; observed on the long hr_hot arm, n=3

## History
- 2026-11-17 b130: created from the headroom repo study
