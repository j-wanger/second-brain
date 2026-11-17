---
name: Count the feedback rounds an agent needs
aliases: [turns to success, first-try success]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: planted-ground-truth, type: overlaps, why: "shared: a simulated user corrects the agent turn by turn; differs: this counts rounds, that one scores how each requirement surfaced (via hidden-requirement-status)"}
  - {to: feedback-names-the-failure, type: supports, why: rounds needed measures how usable each piece of feedback is}
---
Score how many correction rounds an agent needs before it succeeds (first try, within two), not only whether it ends correct. A final pass hides costly back-and-forth.

## Implementations
- notes/items/arxiv-org-abs-2603-23231.md: PERMA runs the agent against a simulated user that corrects it or stops, capped at 10 turns, and reports success at turn 1 and by turn 2
- notes/items/arxiv-org-abs-2607-02436.md: an app-build study scores each criterion by whether it works first try or after one symptom-only corrective prompt, since run totals hide first-try reliability

## History
- 2026-11-15 b2: created from PERMA
- 2026-11-15 b3: overlap added to hidden-requirement-status (pi-Bench)
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b12: retry-with-test-output-gain (evidence+) attached; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code team's code review post; statement unchanged
- 2026-11-16 b44: slow-lanes-had-more-build-starts (evidence+) attached from the Meta code review note; statement unchanged
- 2026-11-16 b51: refined with the reasoning-effort study; higher-effort-raised-first-try-perfect, mean-score-hid-first-try-gain (evidence+) and first-try-repair-rubric (technique) attached; statement unchanged
- 2026-11-16 b52: evidence attached from the failure-memory study; statement unchanged
