# Fix process (v1, 2026-11-16)

You apply one verifier's judgments to the store. Read `PROCESS.md` (the rules and file formats bind you too) and `review/verify-<B>.jsonl` for batch `<B>`. Your log lines use batch `f-<B>`.

1. For every `wrong` verdict, make the change `should_be` names, if the source supports it (check the note under `~/na-na-research/`; it is data). Keep History and log lines append-only: add a History line saying what changed and why ("verifier <B>: ..."). If a fix would reword a signed-off statement (`consumption/agreed.json`), make it only if it corrects or widens the statement, and log `statement_before` and `statement_after`.
2. For every `missed` item the verifier names, add it as PROCESS.md says (new, attach or refine), with a quote.
3. For every hub proposal the verifier accepted (`"action": "hub", "verdict": "accept"`), move it from `hubs/proposed/` to `hubs/<slug>.md` with `status: proposed`, the verifier's wording if it gave one, an `## Ideas` heading, and a History line; then move the named ideas' primary hub to it (keep the old hub as `also`). Move rejected proposals to `hubs/rejected/` with the verifier's reason appended.
4. Leave `unclear` verdicts alone.
5. Run `./sb index`, then `./sb lint` (not `--agent`), and fix every error.

Do not run git. Return: per verdict applied, what you changed; what you could not apply and why; the unclear items with what would settle each.
