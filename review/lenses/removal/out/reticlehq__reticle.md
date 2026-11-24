---
repo: reticlehq__reticle
lens: removal
---
## Items

### finding: Dropped defaulting every missing argument in a browser upload tool; it uploaded an invented placeholder file and returned ok, so every signal told the agent the document was processed. It now refuses unread or silently dropped keys (the case to avoid)
file: `CHANGELOG.md`
> Every field of the uploaded file was defaulted, so a call whose arguments used a key `upload` does not read built a small placeholder text file, uploaded that, and returned ok. The server answered 200, the interface refreshed, and every signal available to the agent said the document had been processed. It now refuses when nothing it reads was supplied, and when a key was supplied that it would silently drop — the second is the more dangerous of the two, because the right filename arriving attached to invented bytes is harder to notice than no file at all.
limits: none stated

### instance: Dropped keeping a capabilities tool unadvertised behind an extra hop, because a tool an agent must already know about never gets called; now advertised at about 325 tokens, as a bet that orientation replaces exploratory snapshots (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> Reaching it previously meant an extra `reticle_run` hop plus already knowing it existed, which is the fifth time this surface has met the rule it writes down: a tool an agent must already know about is a tool that never gets called. The cost is honest and is not the bargain [#262](https://github.com/reticlehq/reticle/issues/262) argued for: measured, its description plus schema is nearer 325 tokens than the sub-average figure that issue quoted, and it is a straight `+1` to a deliberately lean default rather than a swap, because the tools proposed for demotion were never in the default set. It is a deliberate bet that orientation replaces exploratory snapshots, which are among the most expensive calls an agent makes, and the entry to revert if that does not show up.
