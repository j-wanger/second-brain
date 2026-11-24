# Decision layer: v1 to v2 (2026-11-24)

v1 (63 decisions: 49 extracted verbatim from the theme readings, 14 added) was replaced by v2 (72 decisions) on 2026-11-24 under the owner shape in FRAMEWORK §8d: one principle per decision, with rules under it that serve it, and a one-line pass/fail feature check. The v1 files are in git history (the commit before this one).

**How v2 was made** (`review/decisions-v2/`): per-theme drafts from each v1 decision, its ideas and the audit (`review/decisions-audit/`) in `result.json`; revision and independent checker rounds (`revised.json`, `round3.json`, `round4.json`, `fix5.json`, `close6.json`), each asking whether every rule serves the principle and whether the check is concrete; the review-surface theme drafted from the agentic-UI and UX research (`review-surface.json`); final set `v2-final.json` (72 decisions, 58 pass the refuting check, 14 carry open checker notes, 8 conflicts). Ids `<theme>/new-N` in that file were numbered after the last decision of their theme: agent-memory/new-1 -> agent-memory/8, context-engineering/new-1 -> context-engineering/9, evaluation/new-1 -> evaluation/9, harness-engineering/new-1 -> harness-engineering/11, verification/new-1 -> verification/11.

**Placement:** 303 ideas are placed by `v2-final.json`. The 37 live ideas it left out were read by hand: 34 sit in a decision's `loose:` list, 3 in `decisions/loose.md`.

**Table:** for each v1 decision, the v2 decisions that now hold its ideas (how many of its ideas each holds, loose placements included). Each v2 file's `from` field names the decisions it came from in the drafting rounds (`review/decisions-v2/`), whose numbering does not follow v1 throughout, so the v1 mapping here is by idea overlap. v2 reuses some v1 ids for different questions (for example agent-boundaries/5); an Atlas sign-off stored under a v1 id no longer matches the text and shows as rewritten.

| v1 | v2 (ideas held) |
|---|---|
| agent-boundaries/1 | agent-boundaries/1 (2), agent-boundaries/2 (2) |
| agent-boundaries/2 | agent-boundaries/5 (3), agent-boundaries/4 (2) |
| agent-boundaries/3 | agent-boundaries/3 (3) |
| agent-boundaries/4 | agent-boundaries/4 (3), agent-boundaries/5 (2), agent-boundaries/7 (1), agent-boundaries/1 (1) |
| agent-boundaries/5 | agent-boundaries/6 (2) |
| agent-boundaries/6 | agent-boundaries/7 (3), agent-boundaries/8 (2) |
| agent-boundaries/7 | agent-boundaries/8 (2), decisions/loose.md (2), agent-boundaries/3 (1) |
| agent-memory/1 | agent-memory/1 (3) |
| agent-memory/2 | agent-memory/3 (6), agent-memory/8 (1), agent-memory/5 (1) |
| agent-memory/3 | agent-memory/4 (1), agent-memory/6 (1), agent-memory/2 (1) |
| agent-memory/4 | agent-memory/4 (5), agent-memory/5 (1) |
| agent-memory/5 | agent-memory/6 (4) |
| agent-memory/6 | agent-memory/5 (3), agent-memory/8 (1) |
| agent-memory/7 | agent-memory/7 (3) |
| context-engineering/1 | context-engineering/1 (4), context-engineering/7 (1) |
| context-engineering/2 | context-engineering/3 (8), context-engineering/2 (2), context-engineering/9 (1) |
| context-engineering/3 | context-engineering/4 (4), verification/2 (1), agent-memory/1 (1) |
| context-engineering/4 | context-engineering/5 (4), context-engineering/7 (3), context-engineering/6 (2), improving-the-harness/4 (1), context-engineering/4 (1) |
| context-engineering/5 | context-engineering/7 (4) |
| context-engineering/6 | verification/7 (1) |
| context-engineering/7 | context-engineering/8 (4) |
| context-engineering/8 | context-engineering/1 (2) |
| evaluation/1 | evaluation/1 (3) |
| evaluation/2 | evaluation/3 (15), evaluation/4 (1), evaluation/9 (1) |
| evaluation/3 | evaluation/5 (4), evaluation/6 (1) |
| evaluation/4 | evaluation/4 (13), evaluation/2 (1) |
| evaluation/5 | evaluation/5 (5), evaluation/2 (1) |
| evaluation/6 | evaluation/6 (8), evaluation/7 (1) |
| evaluation/7 | evaluation/7 (6) |
| evaluation/8 | evaluation/1 (2), evaluation/2 (1), evaluation/9 (1) |
| evaluation/9 | evaluation/2 (3) |
| evaluation/10 | evaluation/8 (2) |
| harness-engineering/1 | harness-engineering/1 (2), harness-engineering/2 (1), harness-engineering/5 (1) |
| harness-engineering/2 | harness-engineering/3 (4), harness-engineering/4 (3), verification/8 (1) |
| harness-engineering/3 | harness-engineering/5 (7) |
| harness-engineering/4 | harness-engineering/6 (10) |
| harness-engineering/5 | harness-engineering/11 (3), harness-engineering/8 (3), harness-engineering/7 (3) |
| harness-engineering/6 | harness-engineering/10 (8), harness-engineering/9 (2), harness-engineering/8 (1) |
| harness-engineering/7 | harness-engineering/4 (5), harness-engineering/9 (1) |
| harness-engineering/8 | harness-engineering/8 (6) |
| harness-engineering/9 | harness-engineering/9 (2) |
| harness-engineering/10 | harness-engineering/6 (3) |
| harness-engineering/11 | harness-engineering/10 (1), harness-engineering/4 (1), harness-engineering/6 (1) |
| harness-engineering/12 | harness-engineering/2 (3) |
| improving-the-harness/1 | improving-the-harness/1 (4) |
| improving-the-harness/2 | improving-the-harness/2 (2), improving-the-harness/4 (1) |
| improving-the-harness/3 | improving-the-harness/5 (4), improving-the-harness/6 (1) |
| improving-the-harness/4 | improving-the-harness/3 (9), improving-the-harness/4 (1) |
| improving-the-harness/5 | improving-the-harness/5 (5) |
| improving-the-harness/6 | improving-the-harness/7 (2) |
| improving-the-harness/7 | improving-the-harness/8 (1) |
| improving-the-harness/8 | improving-the-harness/6 (3), improving-the-harness/2 (2) |
| map/1 | map/1 (1) |
| map/2 | map/2 (1) |
| verification/1 | verification/1 (4) |
| verification/2 | verification/2 (5) |
| verification/3 | verification/3 (4), verification/2 (3), verification/4 (1) |
| verification/4 | verification/4 (5), verification/9 (2), verification/5 (1), verification/1 (1) |
| verification/5 | verification/7 (7), verification/6 (2), verification/5 (2) |
| verification/6 | verification/8 (4), review-surface/2 (2), agent-boundaries/4 (1) |
| verification/7 | verification/10 (7), verification/9 (4), verification/11 (3) |
| verification/8 | decisions/loose.md (1), review-surface/2 (1) |
| verification/9 | verification/2 (2) |

v2 decisions with no v1 idea: map/3, review-surface/1, review-surface/3, review-surface/4, review-surface/5.
