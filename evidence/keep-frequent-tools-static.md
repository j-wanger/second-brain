---
name: Keep only frequent and flow-critical tools static
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep in static context only the high-frequency tools (read, search, edit, shell) and those a product flow needs; offload the rest to on-demand discovery.

## Sources
- notes/items/cursor-com-blog-dynamic-context-discovery.md: Cursor's sequel post; ask_question also stayed static after hallucinated calls
- sources/repos/reticlehq__reticle.md: repo study: the default surface advertises the hot verify loop plus a discover and a run-by-name tool; a tool able to conclude was kept, since without one a healthy-app loop ran to the turn cap
- sources/repos/reticlehq__reticle.md: a capabilities tool kept unadvertised behind an extra hop went uncalled, since a tool the agent must already know about never gets called; now in the default set as a stated bet (unmeasured)

## History
- 2026-11-16 b59: created from Cursor's dynamic context discovery post
- 2026-11-18 b152: Sources line from the Reticle repo study
- 2026-11-23 f-b178: Sources line from the Reticle repo study, moved from keep-loaded-context-small (verifier b178, log 23072): the capabilities tool joined the default advertised set because an unadvertised tool went uncalled
