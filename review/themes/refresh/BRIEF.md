# Theme refresh (t2, 2026-11-19)

The reading themes/<theme>.md was written on 2026-11-18 (commit c803032d). Since then batches b167-b170 added ideas (promotion and catch-all consolidation), moved evidence between ideas, introduced the `mixed` attachment type, and added counter-evidence. Revise the reading so it is true of the store now. Follow W/THEMES.md (format, word limits, rules) exactly.

Inputs: review/themes/refresh/<theme>.md (what changed: new ideas, cited ideas whose attached evidence changed, uncited ideas), review/themes/<theme>-pack.md (regenerated today), and any concept or evidence file.

Do:
1. Bring every new idea of the theme into the Strategy where it decides something: under the decision it belongs to, or as a new ### decision if it is one. A new idea with evidence against it is not presented as settled.
2. For each cited idea whose evidence changed, read the added and removed items. Correct anything the reading now says wrongly: counts, "no finding against it", which findings limit it, an example that moved to another idea. Findings attached as `mixed` both support and limit; say so where it matters.
3. Keep what is still right. Do not rewrite for style. Keep within THEMES.md limits (summary at most 80 words; Strategy 900-1500 words: if new decisions push it over, tighten elsewhere).
4. Update "Tensions and open questions" (new limits, holds the batches logged, gaps that stay open) and "Where our projects stand" if feature statuses changed.
5. Append a History line: "- 2026-11-19 t2: refreshed after b167-b170 (<what changed, briefly>)". Keep status: proposed.
Write only themes/<theme>.md files you were given. Run ./sb lint and fix every error in your files. Do not run git. Use only $TMPDIR/theme-<theme> for scratch.
