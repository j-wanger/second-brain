---
repo: SongT-50__ccr
url: https://github.com/SongT-50/ccr
commit: b7eb80a636912d9270f52029b614ba875fd6d209
studied: 2026-11-16
files_read: [README.md, promo/hackernews.md, src/ccr/reviewer.py, src/ccr/hcca.py, src/ccr/prompts.py, src/ccr/models.py]
---
A small CLI/library that reviews an artifact (code, document, paper) with N fresh, context-free LLM calls plus a director call that merges their findings; an optional 4-layer "HCCA" mode adds cross-verifiers and a meta-reviewer.

## Items

### 1. idea: An LLM reviewing output inside the same context that produced it anchors on its intent; review in a fresh session that sees only the artifact, not the conversation.
file: `README.md`
> As long as the reviewer shares context with the producer, blind spots are inevitable.
file: `src/ccr/reviewer.py`
> 2. EXTRACT: only the artifact is taken (no conversation history)

### 2. finding: Cross-context review beat same-context review, F1 28.6% vs 24.6% (p=0.008); critical-error detection 40% vs 29%; a second same-context review did not help (p=0.11), over 360 reviews, 30 artifacts, 150 ground-truth errors.
file: `README.md`
> **Key research findings** (360 reviews, 30 artifacts, 150 ground-truth errors):
> - CCR outperforms same-context review: **F1 28.6% vs 24.6%** (p=0.008)
> - Critical errors show the largest gap: **40% vs 29%** detection rate
> - Repeating reviews in the same context doesn't help (SR2 ≈ SR, p=0.11)
file: `promo/hackernews.md`
> I ran some experiments (360 reviews) and the results were modest but statistically significant:
limits: reported from the author's arXiv paper, not reproducible from this repo (no experiment code or data); model(s) used for the experiment not stated; author calls the gains "modest". Absolute F1 is low in both arms (under 30%).

### 3. finding: Multi-round review in the same thread increased false positives by 62%; one independent round is claimed optimal.
file: `README.md`
> - **D-CCR**: [More Rounds, More Noise: Why Multi-Turn Review Fails](https://arxiv.org/abs/2603.16244) — Proves that repeating reviews *hurts* (FP +62%). One independent round is optimal.
limits: none stated (setup, n and model are only in the linked paper, not in the repo).

### 4. technique: N reviewers run as separate parallel API calls with identical user prompt but rotating system prompts (security, logic, design for code); a director call merges, dedups, discards false positives, does its own gap check and tags "Agreed by"; consensus = agreed_by of 2+.
file: `src/ccr/reviewer.py`
> def do_review(reviewer_id: int) -> str:
>             # Pick perspective based on reviewer index (cycle if more than 3)
>             idx = (reviewer_id - 1) % len(perspective_prompts)
>             system = perspective_prompts[idx]
>             # Each call creates a brand new session — CCR core principle
>             response = self.backend.chat(system, user_prompt)
file: `src/ccr/prompts.py`
> 6. GAP CHECK: After merging, review the artifact yourself to see if ALL reviewers \
>    missed something obvious. In particular, check for:
file: `src/ccr/models.py`
>         return [f for f in self.findings if len(f.agreed_by) >= 2]
Note: the README presents consensus as reviewers independently flagging the same issue, but the code takes agreement from the director LLM's own "Agreed by" attribution, not a programmatic match; and the tool mixes perspective diversity with isolation, so its behaviour is not the pure isolation setup the cited result measures.

### 5. technique: HCCA "intentional information restriction": worker i's findings are checked by a different verifier that sees only the artifact plus that one worker's output; the director sees verification reports, not raw reviews; a meta-reviewer gates the result, falling back to director findings if its output fails to parse.
file: `src/ccr/hcca.py`
>         The verifier sees ONLY the artifact and that worker's findings —
>         not any other worker's output.
file: `src/ccr/hcca.py`
>         The Director sees the artifact + all verification reports,
>         but NOT the raw worker reviews (intentional information restriction).
file: `src/ccr/hcca.py`
>         # If meta produced usable findings, use them; otherwise keep director's
>         if meta_findings:
>             return meta_findings
>         return director_findings

### 6. technique: Reviewer output is forced into a one-line pipe-delimited schema (severity, axis, location, description, suggestion) so findings can be parsed by regex and merged.
file: `src/ccr/prompts.py`
> [SEVERITY] AXIS | Location | Description | Suggestion
file: `src/ccr/prompts.py`
> IMPORTANT: You MUST output each finding as exactly one line in the format above.
