---
name: Compressing a small tool result cost two extra turns
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Compressing a few-hundred-token tool result dropped its description; the model retrieved and re-fetched it, two extra turns and about +15% on the long task. Results under 4000 characters now pass verbatim.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: benchmarks/tool_search_vs_native; same benchmark, n=3; the extra turns are stated in words

## History
- 2026-11-17 b130: created from the headroom repo study
