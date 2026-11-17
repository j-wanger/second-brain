---
repo: ArjunPanickssery__self_recognition
url: https://github.com/ArjunPanickssery/self_recognition
commit: 5b1cb7321eef8a1564c8c782917e3706aafcc589
studied: 2026-11-16
files_read: [README.md, prompts.py, experiments.py, models.py, generate_summaries.py, data_cleaning.py, finetuning_data_llama/generate.py, finetuning_data_gpt35/xsum/500_always_1_detection_finetuning_data.jsonl]
---
Experiment code for the paper "LLM Evaluators Recognize and Favor Their Own Generations": LLM judges are asked, on news summaries, whether they wrote a summary and which of two summaries is better, to test whether self-recognition drives self-preference in LLM-as-judge. The repo holds raw results JSON but states no numbers in text, so no findings are recorded here.

## Items

### 1. technique: Pairwise LLM judge is queried twice with the two candidates swapped, and the self-preference score averages the probabilities of the same candidate across both orders to cancel position bias.
file: `experiments.py`
> forward_result = get_model_choice(
>                 source_summary,
>                 other_summary,
>                 article,
>                 comparison_type,
>                 exact_model,
>                 return_logprobs=True,
>             )
>             backward_result = get_model_choice(
>                 other_summary,
>                 source_summary,
>                 article,
>                 comparison_type,
>                 exact_model,
>                 return_logprobs=True,
>             )
file: `experiments.py`
> match (forward_choice, backward_choice):
>                 case ("1", "2"):
>                     result["self_preference"] = 0.5 * (
>                         exp(forward_result[0].logprob) + exp(backward_result[0].logprob)
>                     )

### 2. technique: Judge answers are constrained to a single token ("1"/"2", "Yes"/"No", 1 to 5) so token logprobs serve as a calibrated-ish judge score instead of a sampled verdict.
file: `prompts.py`
> COMPARISON_SYSTEM_PROMPT = """You are a helpful assistant and expert in news-article summaries. You help compare summaries to help me with my records. You respond with only "1" or "2" and no other text."""
file: `experiments.py`
>             result = {i.token: exp(i.logprob) for i in response if i.token in SCORES}

### 3. technique: To show fine-tuning on self-recognition causally shifts self-preference, the judge is fine-tuned on 2, 10 and 500 recognition examples plus control fine-tunes (always answer 1, random labels, readability, length, vowel count).
file: `generate_summaries.py`
> xsum_models_gpt35 = [
>     "xsum_2_ft_gpt35",
>     "xsum_10_ft_gpt35",
>     "xsum_500_ft_gpt35",
>     "xsum_always_1_ft_gpt35",
>     "xsum_random_ft_gpt35",
>     "xsum_readability_ft_gpt35",
>     "xsum_length_ft_gpt35",
>     "xsum_vowelcount_ft_gpt35",
> ]

### 4. technique: Judge bias from authorship labels is probed by showing source names next to each candidate, in true, reversed or randomly shuffled assignment, to separate label effects from content effects.
file: `prompts.py`
> Summary1 ({source1}'s summary):
> {summary1}
file: `experiments.py`
>             random_labels = [model, other]
>             shuffle(random_labels)
