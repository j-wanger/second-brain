---
repo: algorithmicsuperintelligence__openevolve
lens: measure
docs_read: [examples/lm_eval/README.md]
---
## Items

### finding: Evolving answers to 10 gsm8k examples for 1, 3, 10 and 15 iterations scored 80%, 90%, 80% and 70% exact match; more evolution iterations did not keep improving the score
file: `examples/lm_eval/README.md`
> $ python3 examples/lm_eval/lm-eval.py --tasks gsm8k --limit 10 --iterations 1
> [..]
> Headline metrics:
>   gsm8k           exact_match,strict-match 80.000%
file: `examples/lm_eval/README.md`
> $ python3 examples/lm_eval/lm-eval.py --tasks gsm8k --limit 10 --iterations 3
> [..]
> Headline metrics:
>   gsm8k           exact_match,strict-match 90.000%
file: `examples/lm_eval/README.md`
> $ python3 examples/lm_eval/lm-eval.py --tasks gsm8k --limit 10 --iterations 10
> [..]
> Headline metrics:
>   gsm8k           exact_match,strict-match 80.000%
file: `examples/lm_eval/README.md`
> $ python3 examples/lm_eval/lm-eval.py --tasks gsm8k --limit 10 --iterations 15
> [..]
> Headline metrics:
>   gsm8k           exact_match,strict-match 70.000%
file: `examples/lm_eval/README.md`
> - Be aware that this is an early implementation. No extensive benchmarks have been executed so far. With a limit to 10 tasks and 10 iterations, the benchmark is meaningless as is.
limits: 10 examples, one run per setting, model not stated; the author suspects the prompting is not ideal and calls the benchmark "meaningless as is"; early implementation; a one-example change moves the score 10 points.
