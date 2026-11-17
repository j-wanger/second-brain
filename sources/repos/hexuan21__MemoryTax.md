---
repo: hexuan21__MemoryTax
url: https://github.com/hexuan21/MemoryTax
commit: 179e6a79da415a4e1eabe9eb3110754955360d05
studied: 2026-11-16
files_read: [README.md, docs/index.html, common/judge/README.md, common/judge/prompts.py, common/api/README.md, common/bench/bench_readme.md, reproduction/_naive_rag/README_naive_rag.md, reproduction/amem/README_amem.md]
---
Evaluation repo and project page for "Memory Tax", which compares 11 agent memory systems against naive RAG over raw history on three long-term memory benchmarks and three backbones. Per-baseline harness code is not yet released (TODO); results are on Hugging Face and the project page.

## Items

### 1. finding: Most dedicated agent memory systems underperform naive RAG over raw chunks: 90 of 99 memory results fall below naive RAG, across 11 systems, 3 benchmarks and 3 backbones.
file: `docs/index.html`
> <p>Across 11 representative memory systems, 3 benchmarks and 3 backbones, we find many dedicated memory systems
>         <b>underperform a naive RAG</b>.
file: `docs/index.html`
> <div class="stat"><div class="num"><span>90</span><span style="font-size:20px;color:var(--muted)"> / 99</span></div><div class="lbl">memory results below Naive RAG</div></div>
file: `README.md`
> | PersonaMem-v2 (128k) | 20% (40 personas, 934 questions) |
> | MINT-Eval | 10% (60 corpora, 1,557 questions) |
limits: subsets (LongMemEval-s 500 questions, 100 for GPT-5.6-luna; PersonaMem-v2 40 personas / 934 questions; MINT-Eval 60 corpora / 1,557 questions); backbones Qwen3.5-4B, Qwen3.6-27B, GPT-5.6 Luna (low); reference is RAG (2 rounds); single LLM judge (Qwen3.6-27B); harness code not yet released.

### 2. idea: Judge a memory system per question against a naive-RAG baseline on the same questions: questions only memory gets right are benefit, questions only RAG gets right are tax, and net value is benefit minus tax.
file: `docs/index.html`
> We match each memory system against naive RAG (1 round) on the same questions.
file: `docs/index.html`
>       Some questions only the memory system gets right. That is the <span class="benefit">memory benefit</span>.

### 3. finding: Adding retrieval from raw history alongside memory, reranked jointly (src-aug), cuts memory tax (Qwen3.6 backbone): on LongMemEval-s SimpleMem 73.6 to 82.8 accuracy (tax 12.0 to 5.2), MemoryOS 73.4 to 76.4 (11.4 to 7.8), Mem-T 75.0 to 80.0 (10.8 to 5.2).
file: `docs/index.html`
> As a proof of concept, we retrieve from the raw history alongside memory and rerank both jointly (<b>src-aug</b>).</p></div>
file: `docs/index.html`
> <tr><td><b>SimpleMem</b></td><td>73.6</td><td>12.0</td><td>46.7</td><td>11.2</td></tr>
>               <tr><td class="sub">+ src-aug</td><td class="good">82.8</td><td class="good">5.2</td><td class="good">49.6</td><td class="good">7.2</td></tr>
file: `docs/index.html`
> <tr class="grp-start"><td><b>MemoryOS</b></td><td>73.4</td><td>11.4</td><td>48.2</td><td>17.1</td></tr>
>               <tr><td class="sub">+ src-aug</td><td class="good">76.4</td><td class="good">7.8</td><td class="good">53.0</td><td class="good">8.5</td></tr>
file: `docs/index.html`
> <tr class="grp-start"><td><b>Mem-T</b></td><td>75.0</td><td>10.8</td><td>42.1</td><td>15.2</td></tr>
>               <tr><td class="sub">+ src-aug</td><td class="good">80.0</td><td class="good">5.2</td><td class="good">49.0</td><td class="good">8.7</td></tr>
limits: Qwen3.6-27B only; three systems; LongMemEval-s and PersonaMem-v2 only; presented as a proof of concept.

### 4. idea: Memory construction always deviates from raw history and some deviations hurt later queries, so keep a lightweight path back to the source to make harmful deviations recoverable.
file: `docs/index.html`
>           Since harmful deviations are hard to remove entirely, a more practical goal is to make them <b>recoverable</b> through a lightweight path back to the source.

### 5. idea: Memory tax has three sources: lossy construction (faithfulness), evidence made harder to retrieve by fragmenting, diluting or rephrasing it (accessibility), and greater sensitivity to swapping the reading model than RAG (robustness).
file: `docs/index.html`
>       <p>Memory operations such as compression and rewriting may drop or distort evidence before retrieval begins, and such loss cannot be recovered later.
file: `docs/index.html`
>         Compared with raw chunks, memory systems recover fewer questions in the first round, so the evidence is buried deeper.
file: `docs/index.html`
> <b>More interestingly</b>, with the memory store fixed, changing the answering model causes a larger drop than it does for RAG in many systems.

### 6. finding: Long-term memory benchmarks leave little headroom over simple retrieval: an IDF-keyword matcher (two rarest query words, no embedding or LLM) passes 50% on some, and RAG-Hybrid reaches about 70%.
file: `docs/index.html`
> an IDF-keyword matcher passes 50% on some, and RAG-Hybrid reaches about 70%.
file: `docs/index.html`
> <b>IDF-keyword</b> takes the two rarest words of the query (highest IDF in the corpus) and fills the top-<i>k</i> budget with chunks containing both, then either one,
limits: Qwen3.6-27B; "on some" benchmarks, not all; exact per-benchmark numbers are in a figure.

### 7. technique: Scoring keeps the judge out where possible: one judge model fixed across backbones at temperature 0; multiple-choice answers scored by exact letter match, and only unparsable replies go to the judge, which must see a single committed option.
file: `common/judge/prompts.py`
> The judge model is fixed across backbones (Qwen3.6-27B, temperature 0, reasoning
> disabled), so score differences between backbones are not mixed with differences
> in judging ability. Each judge call is a single user message.
file: `common/judge/prompts.py`
> - Output CORRECT only if the response commits to exactly one option AND that option is the correct one.
file: `common/judge/prompts.py`
>     if b.startswith("persona_mem_v2"):
>         return "PERSONA_MCQ_UNPARSED"

### 8. idea: Ahead-of-time memory must process everything for unknown queries and grows expensive; just-in-time memory moves cost online; a middle path models future demand from past access patterns so construction effort is spent selectively.
file: `docs/index.html`
> To cover a broader range of possible queries, AoT systems may need to process more information in more elaborate ways, making it increasingly expensive. <b>Just-in-time (JiT)</b> memory waits for the query and can choose
