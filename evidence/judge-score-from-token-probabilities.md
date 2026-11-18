---
name: Read a judge's score from its answer-token probabilities
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Constrain the judge to answer with a single token (1 or 2, Yes or No, 1 to 5) and read the token probabilities as its score, instead of one sampled verdict.

## Sources
- sources/repos/ArjunPanickssery__self_recognition.md: prompts.py and experiments.py; the repo states no numbers in text (unmeasured)
- sources/repos/R2E-Gym__R2E-Gym.md: run_ef_verifier.py reads YES and NO from the top 20 logprobs at temperature 0 and scores P(YES)/(P(YES)+P(NO)); unmeasured
- sources/repos/SWE-Gym__SWE-Gym.md: infer_rm_sglang.py constrains a verifier to " YES" or " NO" and ranks candidates by length-normalized log-probabilities (unmeasured)
- sources/repos/TIGER-AI-Lab__StopLoss.md: a stop monitor's failure score is the softmax over next-token logits of the first tokens of CONTINUE, DELIVER and ABORT, read at ABORT, with no generation; unmeasured
- sources/repos/TianyuCodings__S1-Arena.md: local models answer in one forward pass ending at the answer slot; label-token log-probabilities, with equal-length padded labels past 26 options and yes/no case variants summed, are softmaxed; unmeasured
- sources/repos/eous__turnstone-memory.md: batched Yes/No logprob rerank

## History
- 2026-11-17 b88: created from the self-recognition paper's code repo
- 2026-11-17 f-b88: verifier b88 (log 13204): moved from independent-verifier to judge-eval-by-signal-to-noise, whose statement names scoring continuously as a way to raise the ratio; it neither separates maker from judge nor measures the checker
- 2026-11-17 b103: Sources line from the R2E-Gym repo study
- 2026-11-17 b104: Sources line from the SWE-Gym repo study
- 2026-11-17 b106: Sources line from the StopLoss repo; statement unchanged
- 2026-11-17 b106: Sources line from the S1-Arena repo study; statement unchanged
- 2026-11-17 b123: Sources line from the turnstone-memory repo study
