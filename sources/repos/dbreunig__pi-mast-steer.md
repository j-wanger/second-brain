---
repo: dbreunig__pi-mast-steer
url: https://github.com/dbreunig/pi-mast-steer
commit: eb07aaa75de6cbd38f77feda7372d0c9b387b505
studied: 2026-11-16
files_read: [README.md, index.ts, src/index.ts, src/judge.ts, src/modes.ts, src/policy.ts, src/transcript.ts, src/log.ts, validate/compare.ts]
---
An extension for the Pi coding agent that runs a classifier judge over the live transcript every few turns, asking about five MAST failure modes (loops, not stopping, derailment, breaking the brief, reasoning-action mismatch), and injects a short corrective note into the agent's context when one crosses its threshold.

## Items

### 1. technique: Runtime failure-mode monitor: after every 3rd completed turn a classifier gets the transcript plus five yes/no MAST questions; any mode at or above its calibrated threshold appends one corrective note to the agent's context instead of forcing a turn.
file: `README.md`
> After every third completed turn, the extension sends the current prompt's transcript to Jev with one yes/no question for each failure in the table. Turns that fail or are retried don't count. The first check never comes before the second completed turn: earlier than that a loop can't exist yet, and partial work reads as a broken brief.
file: `src/modes.ts`
>     code: "1.3",
>     name: "Step repetition",
>     label: "Stuck in a loop",
>     field: "step_repetition",
>     threshold: 0.32,
>     note: "You appear to be repeating a step that already completed. Say what is different this time, or change approach.",
file: `src/index.ts`
>       // Failed and aborted turns, including auto-retries, would look like repeated empty steps.
>       if (event.outcome !== "completed") return;

### 2. technique: Steering notes use hysteresis: each failure mode is armed at the start of a prompt, fires once when it crosses threshold, and re-arms only after a later check scores it below threshold, so the agent is not nagged every check.
file: `src/policy.ts`
>   /** The armed modes at or above threshold, which are then disarmed. Modes below threshold re-arm. */
>   decide(probabilities: Record<string, number>, thresholds: Record<string, number>): string[] {
>     const fired: string[] = [];
>     for (const { code } of MODES) {
>       if (probabilities[code] >= thresholds[code]) {
>         if (this.#armed.delete(code)) fired.push(code);
>       } else {
>         this.#armed.add(code);
>       }
>     }
>     return fired;

### 3. technique: Judge context is assembled as task = first 3,000 chars of the prompt's transcript and window = last 40,000 chars cut at a line boundary; thinking, images and the monitor's own notes are excluded, other extensions' notes are kept because the model sees them.
file: `src/transcript.ts`
> export const TASK_CHARS = 3000;
> export const WINDOW_CHARS = 40000;
file: `src/transcript.ts`
>       // Other extensions' custom messages reach the model as context, so the judge sees them too.
>       if (e.type === "custom_message" && e.customType !== CUSTOM_TYPE) return [`[note: ${e.customType}]\n${text(e.content)}\n`];
file: `README.md`
> - **The task** is your prompt: the first 3,000 characters of the transcript from your message onward.
> - **The window** is the last 40,000 characters of that transcript. It includes your messages, the agent's text and tool calls, tool results, and notes other extensions add to the agent's context. It leaves out thinking, images, and this extension's own notes.

### 4. technique: An inline monitor fails open: a 5-second timeout bounds the judge call, any error skips the check and the agent carries on; a shadow mode judges and logs without steering, and every check is logged (without transcript text) for recalibration.
file: `README.md`
> Each check is one Jev request with all five questions. It runs inline at the end of a turn, so it delays that turn's next step. That's usually a few hundred milliseconds, capped by a 5-second timeout. If Jev is unavailable (no key, a timeout, an error), the check is skipped, the footer shows `MAST unavailable`, and the agent carries on.
file: `src/index.ts`
>   const timeoutMs = options.timeoutMs ?? 5000;
file: `src/log.ts`
>     // Logging must never interfere with the session.

### 5. finding: Asking only five of the DSPy judge's fourteen MAST questions, on jev-latest instead of jev-1.13.0, matched the full judge on 50 training traces (178 windows): Pearson r 0.983 to 0.999 and decision agreement 98% to 100% per mode.
file: `README.md`
> `validate/compare.ts` sends this extension's request for each of 50 training traces (178 windows) and compares the answers with the DSPy judge's. The DSPy judge used `jev-1.13.0`; this extension uses Pi's `typesafe/jev-latest`.
file: `README.md`
> | Stuck in a loop | 0.999 | 98% |
> | Doesn't know when to stop | 0.999 | 100% |
> | Wandered off | 0.998 | 98% |
> | Broke the brief | 0.996 | 98% |
> | Says X, does Y | 0.983 | 98% |
file: `README.md`
> The comparison reuses the DSPy judge's own windows of each trace. It shows that asking five questions instead of fourteen, on `jev-latest`, gives the same answers. It doesn't test how the extension turns a Pi session into text; the unit tests cover that.
limits: training traces (not held out); measures agreement with the original judge, not accuracy on Pi sessions; does not test the Pi transcript rendering; thresholds were fit on multi-agent logs labeled by an LLM judge, while Pi sessions are single-agent, so "treat the notes as hints"; in early runs Broke the brief sometimes fired on unfinished work; the extension judges one trailing window whereas the DSPy judge took the max over all windows.

### 6. instance: A failure detector calibrated on one setting (multi-agent logs, LLM-judge labels) is shipped to another (single agent with tools) with its signals framed as hints and a data-collection path for recalibration. (unmeasured)
file: `README.md`
> The thresholds were fit on multi-agent logs labeled by an LLM judge. Pi sessions are one agent working with tools, so treat the notes as hints. In early runs, Broke the brief sometimes fired on unfinished work. Shadow mode and the check log let you gather data to recalibrate.
