---
repo: amazon-science__Repoformer
url: https://github.com/amazon-science/Repoformer
commit: 5b0571318e9918fd2af132c4b35077f9ea331133
studied: 2026-11-16
files_read: [README.md, repo_eval/eval_vllm_repoformer.py, finetuning/data_creation/3_generate_labelled_data.py, finetuning/preprocess/preprocess_repoformer.py]
---
Data, training and inference code for Repoformer (ICML 2024), a code LM fine-tuned to decide for itself whether retrieved cross-file context is worth adding before completing code. The repo reports no result numbers; the measurements are in the paper.

## Items

### 1. technique: Self-supervised labels for when retrieval helps: generate each sampled completion twice (with and without retrieved cross-file context), label it "use retrieval" only if the edit-similarity gain beats a threshold, and mark a "negative retrieval" case if ES drops by more than 0.1.
file: `README.md`
> Suppose the previous step's outputs are named as `chunk_shardx/sample_for_completion.jsonl` and `function_shardx/sample_for_completion.jsonl`. To obtain the label for Repoformer, we run inference *twice*: once with the retrieved context and once without. 
file: `finetuning/preprocess/preprocess_repoformer.py`
>             use_cfc = entry['content']['metadata']['es_rg1'] - entry['content']['metadata']['es_infile'] > args.pos_label_es_gain_threshold
>             is_negative_retrieval = entry['content']['metadata']['es_infile'] - entry['content']['metadata']['es_rg1'] > args.neg_retrieval_es_decrease
file: `finetuning/preprocess/preprocess_repoformer.py`
>     parser.add_argument('--neg_retrieval_es_decrease', type=float, default=0.1,
>         help='Threshold of ES decrease for a case to be considered as negative retrieval.')

### 2. technique: Retrieval as a model-emitted decision: after the in-file context the model predicts one token; the softmax probability of the special retrieval token is compared with a threshold to choose between a prompt with and without cross-file context. As written, the branch labelled do_retrieval selects the no-retrieval prompt, which looks swapped.
file: `repo_eval/eval_vllm_repoformer.py`
>             selective_retrieval_prompt = entry['llm_prompt_lrcontext'].replace('<fim_middle>', '')
>             selective_retrieval_pred = llm.generate(selective_retrieval_prompt, sampling_params_selective_rag, use_tqdm=False)
>             logprobs = selective_retrieval_pred[0].outputs[0].logprobs[0]
file: `repo_eval/eval_vllm_repoformer.py`
>             retrieval_prob = torch.softmax(torch.tensor(logits), dim=-1)[49152].item()
>             do_retrieval = retrieval_prob > args.retrieval_threshold
>             if do_retrieval:
>                 cur_pred = llm.generate(entry['llm_prompt_lrcontext'], sampling_params, use_tqdm=False)
>             else:
>                 cur_pred = llm.generate(entry['llm_prompt_right_cfc_left'], sampling_params, use_tqdm=False)
file: `README.md`
> Note that in this repo, `<end_rc>` corresponds to the `<eof>` token in the paper, and `<cfc_info>` corresponds to `<cc>`. Repoformer only need to add these two special tokens. 

### 3. technique: Fixed token budget for prompt assembly: retrieved context is capped at its own length, right context at its own length, and the left context gets what remains after subtracting the generation length, keeping the most recent tokens.
file: `repo_eval/eval_vllm_repoformer.py`
>         left_cxt_truncated = tokenizer.decode(tokenizer.encode(left_cxt)[-(args.max_seq_length - args.gen_length - args.right_context_length - args.cfc_seq_length):])
>         right_cxt_truncated = tokenizer.decode(tokenizer.encode(right_cxt)[:args.right_context_length])
>         crossfile_cxt_truncated = tokenizer.decode(tokenizer.encode('\n\n' + crossfile_cxt)[:args.cfc_seq_length])
