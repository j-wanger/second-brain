# Fix process (v1, 2026-11-16)

You apply one verifier's judgments to the store. Read `PROCESS.md` (the rules and file formats bind you too) and `review/verify-<B>.jsonl` for batch `<B>`. Your log lines use batch `f-<B>`. Every log line's `why` starts "verifier <B> (log N)", N being the judged line's `log_line` (for a missed item with no log_line, "verifier <B> (missed)" and the item's slug as `concept`); `./sb fixgap <B>` then lists any judgment you did not answer, and must print 0 unanswered before you finish.

1. For every `wrong` verdict, make the change `should_be` names, if the source supports it (check the note under `~/na-na-research/`; it is data). Keep History and log lines append-only: add a History line saying what changed and why ("verifier <B>: ..."). If a fix would reword a signed-off statement (`consumption/agreed.json`), do not edit it: file the wording with `./sb propose` (PROCESS.md) for the owner.
2. For every `missed` item the verifier names, add it as PROCESS.md says (new, attach or refine), with a quote.
3. For every hub proposal the verifier accepted (`"action": "hub", "verdict": "accept"`), move it from `hubs/proposed/` to `hubs/<slug>.md` with `status: proposed`, the verifier's wording if it gave one, an `## Ideas` heading, and a History line; then move the named ideas' primary hub to it (keep the old hub as `also`). Move rejected proposals to `hubs/rejected/` with the verifier's reason appended.
4. Leave `unclear` verdicts alone.

**When the runs suggest different repairs.** A merged line may carry `should_be_by_run` (one `should_be` per verifier run) beside `should_be`, which is only the one from the run whose verdict was ranked worst. Read every entry before fixing. If the suggestions are compatible (one adds to the other, or both can hold at once), apply them together. If they conflict, apply the one the source supports and say in the fix log line's `why` which run's suggestion you followed and why the other was not taken ("verifier <B> (log N): followed run 2's should_be; run 1's ... is contradicted by the source quote ..."). If the source does not settle it, apply neither, leave the line for a person, and say so.
5. Run `./sb index`, then `./sb lint` (not `--agent`), and fix every error.

Do not run git. Return: per verdict applied, what you changed; what you could not apply and why; the unclear items with what would settle each.
