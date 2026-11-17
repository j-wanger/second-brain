---
repo: Balanov__verdict
url: https://github.com/Balanov/verdict
commit: 51322f50e478a58c4ed2e879b51040d5da9f356d
studied: 2026-11-16
files_read: [README.md, HF_MODEL_CARD.md, bench/results.json, src/verdict_tiny/model.py, training/features.py, training/data.py]
---
Verdict is a 197 KB int8 hashed-n-gram logistic-regression classifier that reads a CLI tool call's command, exit code, stdout and stderr and labels the outcome success / failure / blocked / unknown, as an advisory signal for coding-agent harnesses.

## Items

### 1. idea: An exit code is not evidence that a tool call did what was intended; agents need a semantic outcome (succeeded, failed, blocked by environment, or inconclusive) before deciding to retry, stop or claim completion.
file: `README.md`
> A process can exit successfully while running zero tests, returning an HTTP 500, waiting for a worker, or producing incomplete output. Conversely, a non-zero exit can describe an environment blocker rather than a failed assertion. Agents need that distinction before they retry, stop, or claim completion.
file: `README.md`
> | `blocked` | Permissions, dependencies, network, quota, or environment prevented execution. |
> | `unknown` | Evidence is absent, incomplete, skipped, dry-run-only, or otherwise inconclusive. |

### 2. finding: On 192 synthetic examples from 48 CLI families absent from training, the int8 classifier scored 93.2% accuracy and 93.2% macro-F1 versus 47.9% / 31.9% for an exit-code baseline; median latency 0.54 ms over 576 predictions.
file: `README.md`
> Evaluated on **192 synthetic examples from 48 CLI families entirely absent from training**. Training used 1,440 synthetic examples from 60 different families.
file: `README.md`
> | **Verdict 0.1 (int8)** | **93.2%** | **93.2%** | **197 KB** | **0.54 ms** |
> | Exit-code baseline | 47.9% | 31.9% | — | — |
file: `README.md`
> Latency is the median of 576 predictions on Windows 11 / AMD64 / Python 3.12, including feature extraction and the Python API call. These are reproducibility measurements, not cross-hardware promises.
file: `README.md`
> **The corpus is synthetic and English-biased.** The benchmark measures generalization across held-out templates, not reliability on production agent traces. Real-trace validation is the next milestone.
limits: synthetic template corpus only, English-biased; 192 test records (48 per class); held-out template families, not production traces; confidences uncalibrated; one hardware setup for latency; per bench/results.json success recall is weakest (0.854, 7 of 48 success cases labelled unknown).

### 3. technique: Before featurizing, test/failure/error/skip counts in tool output are rewritten into explicit tokens (e.g. SIG_TESTS_ZERO vs SIG_TESTS_POS), and the exit code becomes EXIT_ZERO/EXIT_NONZERO, so "0 tests ran" is separable from a real pass.
file: `src/verdict_tiny/model.py`
> def semantic_signals(text: str) -> str:
>     signals = []
>     for pattern, value_group, name_group in ((DIRECT_COUNT_RE, 2, 1), (LEADING_COUNT_RE, 1, 2)):
>         for match in pattern.finditer(text):
>             value = "ZERO" if int(match.group(value_group)) == 0 else "POS"
>             signals.append(f"SIG_{match.group(name_group).upper()}_{value}")
>     return " ".join(signals)
file: `src/verdict_tiny/model.py`
>         code_token = "EXIT_ZERO" if int(exit_code) == 0 else "EXIT_NONZERO"

### 4. technique: Each output stream is bounded at 12,288 characters by head/tail clipping: the first 2048 characters and the tail are kept, with an explicit "[VERDICT: middle omitted]" marker in between, since outcomes usually show at the start and end of logs.
file: `src/verdict_tiny/model.py`
>         def clip(value: str) -> str:
>             value = (value or "").replace("\r\n", "\n").replace("\r", "\n")
>             if len(value) <= limit:
>                 return value
>             return value[:2048] + "\n[VERDICT: middle omitted]\n" + value[-(limit - 2048):]
file: `README.md`
> - **Input:** command, exit code, stdout, stderr; UTF-8 text, bounded to 12,288 characters per output stream with explicit head/tail clipping.

### 5. technique: The outcome check is marked advisory in every result (an always-true advisory field), and the docs say to keep deterministic checks and authoritative state verification as the source of truth rather than authorize consequential actions on it.
file: `src/verdict_tiny/model.py`
>             "advisory": True,
file: `HF_MODEL_CARD.md`
> Advisory outcome classification inside coding-agent harnesses, CI observability, and tool-output analysis. Keep exit codes, deterministic validators, and authoritative environment-state checks in place. Do not use Verdict alone to authorize destructive actions or declare critical work complete.
