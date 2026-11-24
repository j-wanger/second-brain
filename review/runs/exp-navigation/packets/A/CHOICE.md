# Checkpoint A: choice (written before any plan runs)

## Decision

The nana-pi decision of 2026-10-02 on the requirements-first pattern after two days of trials in product repos (basketball-geek on 10-01, aml-desk on 10-02). The question was whether that pattern should enter the toolkit (templates, skills, installer, rules) and nana-pi's own practice, and in what form. The two candidate anchors are one decision taken in one session. Both commits carry the same timestamp (2026-10-02 13:47:43 -0400), and c0a78493's parent is ec7c17c0:

- `ec7c17c0`: promotion into the toolkit (templates ship REQUIREMENTS.md with general rows, the `req:` trace rail, code-map and readme-check generators, a `requirements` skill, a standards rule, installer and doctor).
- `c0a78493`: nana-pi adopts the same rail on itself (507-row REQUIREMENTS.md, markers on 1,470 checks, headers on every module, a code map, a README check).

I treat them as one checkpoint. Splitting them would mean anchoring at `ec7c17c0`, which gives the planner a state where the promotion is already done and leaves only "self-host or not". That is a narrower, less informative question, and it partly reveals the earlier decision.

## Parent commit

**`e9e2cd90e6d53beaaf8fff3dc84be29e7c09c312`** (2026-09-29 11:54, "HANDOFF: the unfelt thing is the process, not a desk"). This is the parent of `ec7c17c0`. nana-pi has no commits between it and the anchor (`git log e9e2cd90..ec7c17c0` holds only the anchor), so the nana-pi tree the decision was taken on is exactly this one.

**Time of the decision.** The nana-pi code state is from 09-29, but the decision was taken on 10-02, and evidence from other repos accumulated in between. The packet uses sibling-repo records dated up to the morning of 10-02. Each one was checked against the reflog commit times of the repo that holds it (`.git/logs/HEAD`, read-only):
- nana-agent-loop session-log commits for 10-01 entries 1 to 6 and 10-02 entries 1 and 2: between 25.3 h and 14.7 h before the anchor. The 10-02 (3) entry, which records the decision, was committed 0.9 h before the anchor and is **excluded**.
- basketball-geek code commits that the trial score cites: 25.4 h to 14.8 h before.
- aml-desk: the 10-02 (1) rail is 13.7 h before, the (2) Part F and code map 5.8 h before, and the (3) gaps pass 3.7 h before. An aml-desk commit 2.8 h before the anchor cites "sol finding from the nana-pi p[romotion]", so the toolkit work was already under way by then. The aml-desk (3) entry may therefore have been written after the decision had started. The packet uses it only for aml-desk facts and labels it UNCERTAIN.

## Why this point

- This is the largest single expansion of machinery in nana-pi's history up to then: 73 files and +8.4k lines in the promotion, plus the self-hosting change over about 250 files. It was taken in one session.
- The records show a real fork at this point. The seat's own trial rule (IDEAS 0a) had a promote criterion ("two of three features caught a scope or test gap at the requirement step") and a kill criterion. The trial score at the time was 0/5 at the requirement step. The owner's live complaints on 10-02 were about machinery without product answers. The aml-desk extraction, though, had surfaced real violations and stale documentation. A planner with only this packet has a real choice to make. (I chose the point for the fork, not for how it turned out later.)
- Nearby alternatives I considered: (a) the 10-06 hardening plan (`b23b1c06`), which comes after this expansion and depends on it; (b) the 10-09 requirements tree (`6fd79e45`), a second-order expansion of the same rail. Neither is cleaner. Both sit downstream of this decision and would require disclosing it.

## Records used (all read-only)

nana-pi, at the parent `e9e2cd90` (via `git show`):
- `HANDOFF.md`, `AGENTS.md`, `README.md`, `package.json`, `copier.yml`
- `docs/sessions/2026-09.md` (09-09 to 09-28 entries)
- `docs/lane-brief-template-2026-09-28.md`
- `research/agentic-advances-and-nana-review-2026-09-27.md` (Don't-cite list)
- `research/raw/2026-09-27-advances/opus-research.md` §C3
- `apps/bench/studies/catch-ledger-2026-09-28/RESULTS.md`
- the skills spec and adopt-structure, the `templates/` and `packages/nana-setup/` files copied into `code/`
- commit messages for `e9e2cd90` and `cd324682`. The second is a later archive; I used only the text of the 09-28 rulings, dated before the parent, and stripped every hindsight parenthetical from it.

Outside nana-pi (current files; entries dated before the decision and corroborated by reflog times):
- `~/nana-agent-loop/docs/sessions/2026-10.md`: entries 10-01 (1) to (6) and 10-02 (1) and (2). The 10-02 (3) entry is excluded.
- `~/nana-agent-loop/docs/sessions/2026-09.md`: entries 09-27/28 and 09-28.
- `~/nana-agent-loop/research/IDEAS.md` §0a: the trial definition and its score lines for 10-01 and 10-02.
- `~/aml-desk/docs/sessions/2026-10.md`: entries 10-02 (1), (2) and (3), with (3) flagged as above.
- `~/.claude/projects/-Users-jwang-nana-agent-loop/memory/project_rulings_2026_09_28.md` (modified 2026-09-28).

Deliberately not used: anything in nana-pi after the parent (except the 09-28 ruling texts named above); `nana-records/nana-pi/*` (all of it is November, including architect-redesign and architect-on-demand); `second-brain/consumption/projects/nana-pi/`; nana-pi `docs/sessions/2026-10.md`; the memory files `project_requirements_first_trial.md` (modified at the decision time, 10-02 13:48) and `feedback_requirements_first_standard`; the aml-desk and basketball-geek code as it stands today (it postdates the decision, so the packet describes those rails from the session logs instead).
