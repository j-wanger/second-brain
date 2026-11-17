---
repo: thinking-machines-lab__batch_invariant_ops
url: https://github.com/thinking-machines-lab/batch_invariant_ops
commit: f22b1fbe534b1fe045080f44a970a441caaf3c4f
studied: 2026-11-16
files_read: [README.md, test_batch_invariance.py, deterministic_vllm_inference.py, batch_invariant_ops/batch_invariant_ops.py, batch_invariant_ops/__init__.py, pyproject.toml]
---
A small PyTorch/Triton library of batch-invariant kernels (matmul, log-softmax, mean) released with the "Defeating Nondeterminism in LLM Inference" post, plus a vLLM script showing temperature-0 completions become reproducible. Relevant to agents through reproducible evaluation and replay: temperature 0 alone does not make a served model deterministic.

## Items

### 1. finding: With vLLM serving Qwen3-8B at temperature 0, 1000 identical 100-token requests gave 18 unique completions; with the batch-invariant kernels via an upstream PR, only one unique completion.
file: `README.md`
> `deterministic_vllm_inference.py` shows an proof of concept of validating that vLLM can be made deterministic with a minor upstream PR to use this library. Without the upstream PR, we see that out of 1000 random length 100 completions we see 18 unique samples. After the upstream PR, there is only one unique sample.
file: `deterministic_vllm_inference.py`
>         "model": "Qwen/Qwen3-8B",
file: `deterministic_vllm_inference.py`
>         "temperature": 0.0,
>         "max_tokens": 100,
limits: one model (Qwen/Qwen3-8B, --enforce-eager), one prompt, one run of 1000 concurrent requests; requires PyTorch 2.9.0+ and vLLM PR 24583; README calls it a proof of concept.

### 2. idea: Nondeterminism at temperature 0 comes from kernels whose reduction order depends on batch size, so a request's output depends on what else is batched with it; fixing per-row results to be independent of batch size makes server outputs reproducible.
file: `test_batch_invariance.py`
>     # Method 1: Matrix-vector multiplication (batch size 1)
>     out1 = torch.mm(a[:1], b)
> 
>     # Method 2: Matrix-matrix multiplication, then slice (full batch)
>     out2 = torch.mm(a, b)[:1]

### 3. technique: Swap aten kernels at dispatch (mm, addmm, _log_softmax, mean.dim) for fixed-tile-config Triton kernels through torch.library inside a context manager, so existing models become batch-invariant without code changes.
file: `batch_invariant_ops/batch_invariant_ops.py`
>     _batch_invariant_LIB = torch.library.Library("aten", "IMPL")
>     _batch_invariant_LIB.impl("aten::mm", mm_batch_invariant, dispatch_key)
>     _batch_invariant_LIB.impl("aten::addmm", addmm_batch_invariant, dispatch_key )
>     _batch_invariant_LIB.impl("aten::_log_softmax", _log_softmax_batch_invariant, dispatch_key )
>     _batch_invariant_LIB.impl("aten::mean.dim", mean_batch_invariant, dispatch_key )
