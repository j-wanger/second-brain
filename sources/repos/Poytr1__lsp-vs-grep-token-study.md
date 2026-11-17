---
repo: Poytr1__lsp-vs-grep-token-study
url: https://github.com/Poytr1/lsp-vs-grep-token-study
commit: 2da85f26f9fb6c8ea0eea99154d9194523413161
studied: 2026-11-16
files_read: [README.md, paper/lsp-token-efficiency-paper.md, harness/harness.py, harness/edit_harness.py]
---
A pilot measurement study, with its own minimal tool-use harness, of whether giving a Claude coding agent language-server (semantic) retrieval instead of or beside grep saves tokens, across localization, find-all-references and multi-file rename tasks.

## Items

### 1. idea: Report a retrieval tool's token cost only beside its success rate: tokens-to-success averages tokens over verified rollouts, so savings count only at equal accuracy.
file: `paper/lsp-token-efficiency-paper.md`
> T2S is the mean token cost of a *successful* solve; it is undefined when success is zero, which is
> itself a reportable outcome. The headline comparison is always a pair: **(success rate, T2S)**. We
> never report a token number without its success rate beside it.

### 2. finding: On symbol-named localization, LSP-only cost +6% tokens (Opus 4.8) and +118% (Sonnet 4.6) at equal success but saved 26% for Haiku 4.5; with free choice models used semantic tools 0%/4%/6%, and forcing semantic-first cut success 100%→89%.
file: `paper/lsp-token-efficiency-paper.md`
> | Opus 4.8 | 920 | 971 | **+6%** | 0% |
> | Sonnet 4.6 | 606 | 1319 | **+118%** | 4% |
> | Haiku 4.5 | 11,911 | 8,799 | **−26%** | 6% |
file: `paper/lsp-token-efficiency-paper.md`
> a tax). **Prediction 3 confirmed and then some** — the habit gap is so strong that forcing backfires.
file: `paper/lsp-token-efficiency-paper.md`
> agent used the LSP **zero times** — C collapses onto A. Forcing semantic-first (D) *reduced* success
> (100%→89%) and the agent still resisted (4 semantic vs 51 grep calls). **Prediction 2 confirmed;
limits: preliminary pilot; six SWE-bench-Lite `requests` issues, 4 arms × 3 rollouts, 72 episodes per model; repos likely seen in pretraining; one harness and one tool-description style; tokens from API usage, caching can change billed cost; authors say effect sizes (e.g. +118%) will move, directions are the robust claims.

### 3. finding: On find-all-callers, LSP-only raised precision to 1.00 vs grep's 0.76 (F1 0.778 vs 0.706) for +19% tokens, but recall stayed ~0.66 in every arm; with free choice, semantic-tool use rose to 45%/50%/57% from 0–6% on localization.
file: `paper/lsp-token-efficiency-paper.md`
> | A grep-only | 0.706 | 0.76 | 0.67 | 1136 |
> | B lsp-only | **0.778** | **1.00** | 0.66 | 1347 (+19%) |
file: `paper/lsp-token-efficiency-paper.md`
> - **Recall is identical (~0.66) across all four arms.** Neither tool helps the agent find *more* true
>   sites; the missing third is an **agent-thoroughness** problem (it does not exhaustively chase every
file: `paper/lsp-token-efficiency-paper.md`
> | Opus 4.8 | 0% | 45% |
> | Sonnet 4.6 | 4% | 50% |
> | Haiku 4.5 | 6% | 57% |
limits: five cross-file `requests` functions × 4 arms × 3 rollouts (60 episodes per model); pyright used as ground-truth oracle after pylsp/jedi proved too incomplete; preliminary pilot.

### 4. finding: Lexical noise, not language, set the LSP's value: on clean TypeScript `remeda` ΔF1 was +0.000 at +16% tokens; on noisy `hono` (grep precision 0.51) ΔF1 was +0.246 and tokens −12%, the only strong-model saving.
file: `paper/lsp-token-efficiency-paper.md`
> | `remeda` | TypeScript | clean | 1.00 | 1.00 | 0.774 | 0.774 | **+0.000** | +16% |
> | `requests` | Python | noisy | 0.76 | 1.00 | 0.706 | 0.778 | **+0.072** | +19% |
> | `hono` | TypeScript | noisy | 0.51 | 1.00 | 0.451 | **0.697** | **+0.246** | **−12%** |
limits: Opus 4.8, 6 targets × 4 arms × 3 rollouts per TS repo; authors note repos differ in codebase as well as noise; preliminary.

### 5. finding: In six multi-file renames grep had pass@1 1.00; location-only LSP 0.67 (missed call sites); returning lines inline raised it to 0.83 and cut file-reads per episode 15.2→3.2, but a comment that semantic references exclude kept it below grep.
file: `paper/lsp-token-efficiency-paper.md`
> | A grep-only | **1.00** | 1.000 | **2451** | 6.6 | 4.3 |
> | B lsp (location-only) | 0.67 | 0.930 | 4131 | 13.2 | 15.2 |
> | F lsp (text inline) | **0.83** | 0.958 | 3336 | 7.6 | **3.2** |
file: `paper/lsp-token-efficiency-paper.md`
>   is not a semantic reference. A rename, however, is a *textual* operation that must touch comments,
>   docstrings, and strings mentioning the name. Semantic references are a strict subset of textual
limits: Opus, six constructed rename tasks × 2 rollouts on a locally built `requests` harness (not SWE-bench-scored); complete warmed pyright backend.

### 6. finding: A cold LSP find-references at a symbol's definition returned only 1 result until referencing files were opened (1→14 after opening all files; a 40 s wait did not help); warmup cut one task from 26 turns/9.4k tokens to 7 turns/5.4k, costing ~15 s per episode.
file: `paper/lsp-token-efficiency-paper.md`
> at 1 after 40 s); opening all source files does (1 → 14 immediately). We added a warmup that opens every
> `src/` file before the episode. This both restored completeness *and* cut cost sharply (on
> `to_native_string`, arm B went from 26 turns / 9.4k tokens to 7 turns / 5.4k). **This is itself a
file: `paper/lsp-token-efficiency-paper.md`
> This warmup is not free: opening every source file and letting the server settle costs **~15 s per
> episode even on `requests` (19 source files)**, and it grows with repository size. The requirement is
limits: single symbol example for the turn/token change; pyright on `requests`, same pathology also observed on TypeScript `remeda`; preliminary.

### 7. technique: Before an episode the harness opens every source file in the language server and waits so lazy cross-file reference resolution is complete; the references tool returns each hit with ±2 source lines inline, grep -C style, to avoid follow-up reads.
file: `harness/edit_harness.py`
>         lsp.initialize()
>         time.sleep(LSP_WARMUP)
>         warmup_references(lsp)   # CRITICAL: pyright resolves refs lazily per-file; open the
>                                  # whole project so find_references sees cross-file usages.
file: `harness/edit_harness.py`
> def tool_find_references_with_context(lsp, rel, line, char, ctx=2):
>     """Location-based references, enriched with inline source text (grep-like)."""

### 8. idea: Route between grep and semantic retrieval by task class, model capability and lexical noise estimated from a probe grep, rather than always adding an LSP or whitelisting by language.
file: `paper/lsp-token-efficiency-paper.md`
> for the router (§6.5.4) is concrete: **the routing key is lexical-noise level (estimable cheaply from a
> trial `grep`'s hit density and cross-file spread), not a language whitelist.** "Use the LSP for
> TypeScript" is the wrong rule; "use the LSP when a probe `grep` looks noisy" is the right one.
