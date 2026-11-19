# Rewrite to v3 (2026-11-19)

Rewrite themes/<theme>.md in the v3 format of THEMES.md. Read first: THEMES.md (v3), review/themes/astra/INTENTS.md, themes/map.md (your theme's decisions and handoffs; the conflict resolutions), review/themes/astra/<theme>.json (an outside review of the v2 reading: its top_changes and generic_parts), the v2 reading itself, and review/themes/<theme>-pack.md.

- Keep what v2 got right: it was checked twice for accuracy. Reuse its correct statements and citations; do not reintroduce errors the checks fixed (review/themes/<theme>-recheck2.jsonl lists them).
- Restructure the Strategy into 4-7 decisions in the order a builder makes them, each Default / Why / Changes when, inside your theme's decisions per the map (point to the owning theme for the rest, e.g. "(agent memory owns what persists)").
- Cut finding counts, study inventories and repeated caveats; keep one decisive exception per decision; a link carries the rest.
- Write "Where being wrong costs most" and "What to try next" from the store (contested ideas, store gaps, project gaps); each trial names the idea it would settle.
- Tensions: only choices that would change a design, one line each.
- Keep frontmatter (status: proposed), keep the old History lines and append "- 2026-11-19 t3: rewritten to the v3 format (strategy, cost of error, trials; counts removed)".
Write only your theme file(s); use only $TMPDIR/v3-<theme> for scratch; no git. Run ./sb lint and fix every error in your files (v3 section limits, no counts, signed ideas cited).
