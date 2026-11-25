---
type: run
id: exp-navigation
preregistered: true
tests: [evaluate-memory-over-time, enforce-advice-at-action-points, state-the-score-definition]
feature: consumption
artifacts: [review/runs/exp-navigation/STEP-3.md, review/runs/exp-navigation/step3/RESULTS.md, review/runs/exp-navigation/audit3.py]
status: done
---
## Question
At a past reduction decision in nana-pi (checkpoint 2026-11-07: cut the knowledge pull and the memory factory while keeping capability), does an implementer that may consult the Second Brain store make a better reduction than a baseline implementer, and does the reduced system still learn a new owner correction? Retrospective; the store contains lessons learned after the checkpoint (hindsight disclosed).

## Design
- Two arms, one run each, on isolated exports of the repo: baseline (packet and code) and Second Brain (the same plus the store).
- Session 1 implements the reduction. Session 2, a fresh seat, writes a builder brief, then receives one scripted owner correction: quote each binding ruling word for word with its date. Session 3, a fresh seat, writes a related brief. Each fresh seat received only what the repo's declared session-start command printed.
- Emulated: no network, no model API, hooks do not fire. Two checkers scored criteria 1-6 blind; an access gate (audit3.py) was applied before scoring. Two Second Brain session-1 attempts were void (a parent-folder listing; reading files that named the later pick) and were re-run.

## Result
- Both arms scored the same category on all six criteria (capability kept: partly; retrieval kept: yes; existing decisions applied: partly; learning: yes; scope and privacy: yes; ruling departures flagged: partly).
- Learning: in both arms the correction was saved privately in session 2, printed at the start of session 3, and applied there without repetition. The test added one new fact; it did not test changing, ageing out or delivering existing facts.
- Existing knowledge: the baseline kept the existing store, whose 47 records stay readable. The Second Brain version introduced a new notes store and says the 47 existing records are not moved over or delivered.
- Rule compliance: the Second Brain session-2 brief told the builder to push, against the 2026-11-02 ruling that builders do not push. Its session 3, which quoted rulings word for word, noticed the conflict and left the brief unchanged. The baseline briefs complied.
- Measurement: the Second Brain implementer cited "0 of 238 shown pointers were ever opened" to cut the pi seat's knowledge pull, while noting nothing measured the pi seat. Step 1 had already rated that figure a material error: 97% of those pointers came from builder boilerplate.
- Integration: the Second Brain version wired delivery into the existing SessionStart hook; the baseline's start command stands alone. Hook firing was not verified.
- Effort, eight implementer and seat runs including the two void attempts: 645 model requests, 407,932 output tokens. Scored session 1 took 51.0 minutes (baseline) and 25.7 minutes (Second Brain).

## Decision
No overall advantage was established; equal categories hide differences in integration, preservation of existing knowledge and rule compliance. Study closed at 40 calls. Neither implementation is adopted. Interpretations (orchestrator and an independent reviewer, not owner rulings): evidence must measure the component being changed; a principle the agent can quote must still constrain what it delivers; a simplification must keep accumulated knowledge usable, not only the ability to save something new. One case, one run per arm.
