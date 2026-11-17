---
repo: ag2ai__whowhen_pro
url: https://github.com/ag2ai/whowhen_pro
commit: 14369dcb079c7cdf86ed2924145d5a28ff5c73b2
studied: 2026-11-16
files_read: [README.md, whowhen_eval/prompts.py, whowhen_eval/score.py, whowhen_eval/leaderboard.py, whowhen_eval/parse.py, whowhen_eval/llm.py, whowhen_eval/run.py, whowhen_eval/store.py, whowhen_eval/render/base.py, whowhen_eval/render/gui.py]
---
Evaluation harness for Who&When Pro, a failure-attribution benchmark where an LLM judge reads a failed agent trajectory (text, image or video) and names the responsible agent, the decisive step and the error mode. Only the harness is released; the data-generation pipeline and the paper's result numbers are not in the repo.

## Items

### 1. instance: Failure labels are made by construction instead of annotation: replay a successful trajectory to a chosen step, inject one realistic error, let the agent continue; 12,326 failed trajectories, 26 benchmarks, 18 error modes. (unmeasured)
file: `README.md`
> We use a warm-start injection pipeline that replays a successful agent trajectory up to a chosen step, introduces one realistic error, and lets the agent continue. This gives you exact failure labels by construction, with no manual annotation needed.
>
> The result: **12,326 failed trajectories** across **26 source benchmarks**, **9 task families**, **18 error modes**, and 3 modalities (text, image, and video). Frontier LLMs still struggle with reliable failure attribution, especially on multimodal traces and root-cause classification.
file: `README.md`
> - [ ] Data generation pipeline release

### 2. technique: The judge prompt's error-mode list is built at runtime from the dataset's own taxonomy.yaml, so every code the prompt offers is a code the labels can carry; the parser accepts only those codes.
file: `whowhen_eval/prompts.py`
> The taxonomy block is built from ``taxonomy.yaml`` **at the root of the
> dataset checkout**, read at runtime via :func:`load_taxonomy`. The dataset
> and the prompt therefore share one namespace by construction: every code
> the prompt enumerates is a code the data can carry, and vice versa. There
> is no second, "internal" numbering and no allowlist filtering.

### 3. technique: Lenient, never-raising parser for judge output: tolerates prose, bold labels and fences, takes the first valid taxonomy code (falling back to a scan of the whole reply), and records parse warnings instead of failing.
file: `whowhen_eval/parse.py`
> Real-world outputs are messier than the spec — models sometimes:
file: `whowhen_eval/parse.py`
>     Always succeeds — never raises — so a bad model response degrades the
>     record but doesn't kill the eval.
file: `whowhen_eval/parse.py`
>     Strategy: pull the first taxonomy-shaped code (``[A-Z]+\\.\\d+``) from
>     the ``Error Mode:`` value. If absent (or unrecognised), fall back to
>     scanning the whole response for the first such code — sometimes the
>     model puts it in the Reason line ("This is an R.4 because...").

### 4. technique: Each axis (agent, step, mode) is scored independently against the canonical label plus any listed acceptable alternates, with per-framework mapping from native trajectory indices to the rendered step coordinate.
file: `whowhen_eval/score.py`
> Each axis is judged independently. An axis is True if the predicted value
> matches any acceptable value on that axis — drawn from the canonical GT
> fields plus any ``ground_truth.accepted_predictions`` alternates. We do
> not require the predicted (agent, step, mode) tuple to be coherent: e.g.
file: `whowhen_eval/score.py`
> Per-framework dispatch lives in ``_REGISTRY``. A framework needs its own
> scorer whenever its ``ground_truth`` coordinate is written in the *native*
> trajectory's index space while the renderer emits a different one. Those
> mappings are the load-bearing part of this file:

### 5. technique: Leaderboard averages accuracy per agent framework so one large benchmark cannot dominate, excludes single-agent frameworks from the agent-attribution axis, and scores error mode by macro-F1.
file: `whowhen_eval/leaderboard.py`
> Each axis is computed *per-MAS first, then averaged across MASes* (i.e.
> each MAS gets equal weight regardless of size). The What axis is the
> exception: mode classification is a global problem (the taxonomy is
> shared across MASes), so we compute macro-F1 across all observed classes
> within the cell, not per-MAS.
file: `whowhen_eval/leaderboard.py`
> # MASes whose agent attribution is degenerate — architecturally one acting
> # agent, so ``ground_truth.agent`` carries no information. They are
> # excluded from the Who denominator but still count toward When/What/All.

### 6. technique: Errored traces are written to the results file, then skipped on resume and dropped from the leaderboard, so failed calls silently shrink the denominator rather than counting as wrong (code reading; not stated in docs).
file: `whowhen_eval/run.py`
>     exception so a single bad trace can't kill the run — the failure is
>     captured in ``record["error"]`` and the row is still written so
>     downstream analysis can flag it.
file: `whowhen_eval/store.py`
>                 tid = rec.get("trace_id")
>                 if isinstance(tid, str):
>                     ids.add(tid)
file: `whowhen_eval/leaderboard.py`
>             if r.get("error"):
>                 continue

### 7. technique: GUI traces bound image context: attach only the first screenshot, every 10th, and the last, each capped at 1024 px width and re-encoded as JPEG quality 80.
file: `whowhen_eval/render/gui.py`
> _MAX_WIDTH = 1024
> _JPEG_QUALITY = 80
>
> # Attach the initial screenshot, every Nth, and the final one.
> _SCREENSHOT_INTERVAL = 10

### 8. technique: Provider-neutral judge calls: unsupported params are dropped rather than failing mid-sweep, empty replies are recorded as results, and missing token usage is kept as None, distinct from zero.
file: `whowhen_eval/llm.py`
> ``drop_params`` is enabled globally so a parameter one provider doesn't
> support (``temperature`` on reasoning models, ``reasoning_effort`` on
> non-reasoning ones) is silently dropped rather than turned into a hard
> failure mid-sweep.
file: `whowhen_eval/llm.py`
>     visible answer. An empty prediction is a recordable result; a crash is
>     not.
file: `whowhen_eval/llm.py`
>     Every field degrades to ``None`` when the provider omits usage
>     reporting, so downstream cost analysis can tell "zero tokens" apart
>     from "not reported".
