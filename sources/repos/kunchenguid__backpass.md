---
repo: kunchenguid__backpass
url: https://github.com/kunchenguid/backpass
commit: c8d60c24d4dc7e341d363bd4cddb5c8d6fedbb54
studied: 2026-11-16
files_read: [README.md, VISION.md, src/prompts/analysis.md, src/distill.js, src/analyze.js, src/sample.js, src/tokens.js, src/proposal.js, src/fold.js, src/config.js]
---
A local CLI that reads past coding-agent session transcripts from several harnesses' on-disk stores and proposes evidence-backed edits to a repo's agent memory file (AGENTS.md/CLAUDE.md) and skills under a token budget, framed as a training loop with a human gate.

## Items

### 1. idea: Improve agent memory files from what actually happened in recorded agent sessions (transcripts as loss signal), as small reviewed steps rather than rewrites from human recollection.
file: `VISION.md`
> `backpass` exists so that an agent memory surface improves from what actually happened in its agent sessions, instead of from whatever a human happened to remember.
file: `README.md`
> One run is one bounded gradient step.

### 2. technique: Transcripts are distilled deterministically before any model call: user/assistant turns kept, each tool call collapsed to one line (input 160 chars, output 200), long messages head/tail-elided, the raw transcript path appended for on-demand lookup.
file: `src/distill.js`
> const TOOL_INPUT_CHARS = 160;
> const TOOL_OUTPUT_CHARS = 200;
> const MESSAGE_CHARS = 6000;
file: `src/distill.js`
> * what the human asked, what the agent said, and a one-line shape of each tool call -
>  * and drops the rest. The trace ends with the raw transcript path so the analysis agent
>  * can open the original when (and only when) a claim needs it.

### 3. finding: Deterministic distillation of agent transcripts typically reduces them by 96-99% before analysis.
file: `README.md`
> dropped, secrets redacted. Typical reduction is **96-99%**.
limits: none stated (no corpus, sample size or measurement method given).

### 4. technique: An LLM judge's evidence claims are discarded unless they carry a quote of at least 8 characters that appears (whitespace-folded) in the trace; the check is skipped only when the judge reports opening the raw transcript, and discards are counted and reported.
file: `src/analyze.js`
> if (typeof item?.quote !== "string" || item.quote.trim().length < 8) return false;
>     if (foldedTrace === null || foldedTrace.includes(foldSpace(item.quote))) return true;
>     clean.quotesNotInTrace += 1;
file: `README.md`
> **Every claim must carry a verbatim quote, and the quote must be in the trace.** Quoteless
> items are discarded - the single most important defence against a model confabulating
> influence - and so are quotes that do not actually appear in the distilled trace they claim
> to come from, compared whitespace-folded so the trace's line wrapping never rejects a real
> quote.

### 5. technique: Instruction evidence is classed as harm, non-compliance or irrelevant; only harm from 2 distinct sessions (`minGapEvidence`) can justify removing an instruction, since non-compliance argues for reinforcement.
file: `README.md`
> caused damage), `non-compliance` (the agent ignored it), or `irrelevant` - because those
> argue for opposite fates: harm argues against an instruction, non-compliance argues for
> reinforcing it.
file: `src/proposal.js`
> if (harm < config.minGapEvidence) unsupported.push({ unit, harm });
file: `src/config.js`
> minGapEvidence: 2,

### 6. technique: Gaps (mistakes no instruction covers) become proposals only after corroboration by 2 distinct sessions, accumulated across runs in a ledger; identity of sightings is judged by the model (cite an existing gap id, plus one consolidation call) rather than word overlap.
file: `src/fold.js`
> .filter((cluster) => cluster.sessions >= minGapEvidence && clearsProjectGate(cluster))
file: `VISION.md`
> Corroboration accumulates across runs in a ledger rather than resetting each run, so a gap seen today and again next week still graduates.
> Whether two sightings are one gap is judged from their evidence rather than scored by word overlap, because models paraphrase and a paraphrase must never hide recurrence.

### 7. technique: The agent edits a staging copy with its own file tools and the tool measures the diff itself, so edit text and token deltas never come from the model's description; every measured change must be claimed by exactly one annotated edit.
file: `README.md`
> verbatim evidence behind it. Nothing textual is ever taken from the model: every hunk's
> text is copied out of your file by construction, so an edit can never "not appear" in it.
file: `src/proposal.js`
> // Every measured change must be claimed exactly once.

### 8. technique: The always-loaded surface (memory file plus every skill description line) has a budget of 5,000 tokens estimated as bytes/4; edits per run default to 5, rising to one per 40 tokens of overage, capped at 20.
file: `src/proposal.js`
> export const DEFAULT_MAX_EDITS = 5;
> export const SHRINK_MAX_EDITS = 20;
> /** A typical memory-file instruction removal or tightening trims about this many tokens. */
> export const SHRINK_EDIT_TOKENS = 40;
file: `README.md`
> **Default: 5,000 estimated tokens (~20KB)** for the always-loaded surface, configurable.
> The estimator is bytes/4 - harness-neutral, ±15%.

### 9. idea: Instructions that matter in a small share of sessions and have a detectable trigger belong in a skill (description always loaded, body on trigger); narrow ones without a trigger are deletion candidates; a knowledge gap already covered by a skill is a failed trigger to fix in its description.
file: `README.md`
> | **Broad** (≥20% of sessions, or safety-critical) | memory file                       | memory file            |
> | **Conditional / narrow**                         | **skill**                         | deletion candidate     |
file: `README.md`
> Skill descriptions are weights too. If the evidence shows an agent lacked knowledge a
> skill already contains, that is a _failed trigger_ - backpass proposes a description edit,
> not duplicate content.

### 10. technique: Transcript sampling for analysis is capped (default 100) with recency weights halving every 14 days, a 20% floor per interactive/non-interactive category, and a deterministic per-transcript draw so reruns reuse cached analyses.
file: `README.md`
> (default 100, `--max-transcripts`) a **recency-weighted sample** is analyzed instead of
> everything. Each transcript's weight halves every `sampleHalfLife` (default 14d), and the
file: `src/sample.js`
> export const SAMPLE_MIX_FLOOR = 0.2;
file: `README.md`
> are present, slots are allocated in proportion to the corpus with a 20% floor per category,
file: `README.md`
> The draw is deterministic and sticky: it is derived from each transcript's own durable
> identity, not from a fresh random seed, so rerunning does not trigger a fresh draw that
> randomly reshuffles the sample and wastes model calls.

### 11. instance: Mistakes caused by the orchestrating harness rather than the repo are tagged `orchestration` and kept out of the project memory file (unmeasured).
file: `VISION.md`
> A mistake that belongs to the task harness around a session is counted and set aside, never written into the named memory surface.

### 12. instance: Rules about model output are enforced in code, not only in the prompt, because a model can decline a prompt rule (unmeasured).
file: `VISION.md`
> Every rule here is enforced in code and never merely asked for in a prompt, because a rule the model can decline is not a rule.

### 13. technique: An empty agent turn (success with no text) is retried once in a new session rather than re-prompted, treating accumulated context as the likely cause; gate violations get at most two re-prompts naming the exact breach.
file: `README.md`
> - **the turn came back empty** - the harness returned success with no text at all. Nothing
>   was said, so there is nothing to correct: the annotation is retried once in a **new**
>   session, since the accumulated context of the old one is the likeliest cause.
file: `README.md`
> A malformed answer or gate violation triggers a re-prompt naming the exact breach (at
> most two).
