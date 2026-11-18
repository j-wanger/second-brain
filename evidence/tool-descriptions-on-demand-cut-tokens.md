---
name: Tool descriptions fetched on demand cut tokens by nearly half
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Moving tool-server descriptions out of the prompt into a folder the agent reads on demand cut tokens by 46.9% in runs that called such a tool, in a vendor A/B test.

## Sources
- notes/items/cursor-com-blog-building-bugbot.md: only runs that called a tool-server tool; vendor A/B
- notes/items/cursor-com-blog-dynamic-context-discovery.md: the post itself; high variance by number of installed servers, and the all-layer production result was 7%

## History
- 2026-11-16 b34: created from the Bugbot post
- 2026-11-16 b59: Sources line from the dynamic context discovery post itself; statement unchanged
