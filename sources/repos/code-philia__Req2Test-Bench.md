---
repo: code-philia__Req2Test-Bench
url: https://github.com/code-philia/Req2Test-Bench
commit: c0d7138f408bb7935d2c82e0fed82884f519b199
studied: 2026-11-16
files_read: [README.md, CONTRIBUTING.md, docs/metrics.md, docs/evaluation.md, docs/agents.md, docs/views.md, results/leaderboard.md, req2test/score.py, req2test/inference/prompt.py, req2test/inference/run_agent.py, req2test/inference/egress.py, req2test/inference/toolset.py]
---
A benchmark and harness for coding agents that write executable tests from a Gherkin requirement in real projects whose target implementation is hidden; tests are scored by running them on the real code and on injected-fault mutants, with the agent run in a network- and tool-restricted sandbox under a fixed call budget.

## Items

### 1. finding: Passing is far from adequate: the best agent's tests pass 93.2% of the time but only 36.4% kill every mutant the developers' test kills; across ten configurations KillComplete@1 stays between 4.5 and 36.4.
file: `results/leaderboard.md`
> | Codex CLI‡ | DeepSeek-V4.1-Flash | high | 93.2 | 36.4 | 71.0 | 85.3 | 85.9 |
> | Codex CLI | GPT-6.1 Sol | high | 87.2 | 35.5 | 64.9 | 77.6 | 79.4 |
file: `results/leaderboard.md`
> | Aider† | DeepSeek-V4.1-Flash | off | 9.7 | 4.5 | 6.6 | 8.0 | 8.5 |
file: `README.md`
> The `eval` split has 2,051 instances from 8 projects in Python, Java, PHP, Go, and Ruby.
limits: equal-weight means over 8 projects; Benchmark 1.1 scores 2,037 of the 2,051 eval instances; one scored generation per instance (no repeats or seeds stated); ‡ row partly ran on a 17 October 2026 update of DeepSeek-V4.1-Flash; † rows were generated without runtime packs, so not every row shares the same setup.

### 2. finding: Letting the agent run the project's code helps: Codex CLI with DeepSeek-V4.1-Flash (high reasoning) scores 93.2 Pass@1 / 36.4 KillComplete@1 with runtime packs vs 82.8 / 33.8 without.
file: `results/leaderboard.md`
> | Codex CLI‡ | DeepSeek-V4.1-Flash | high | 93.2 | 36.4 | 71.0 | 85.3 | 85.9 |
file: `results/leaderboard.md`
> | Codex CLI† | DeepSeek-V4.1-Flash | high | 82.8 | 33.8 | 64.2 | 75.9 | 76.3 |
file: `results/leaderboard.md`
> † Results reported in the [paper](https://arxiv.org/abs/2610.36584), on the 2,051 eval instances, generated without the runtime packs, so the agent could not run the application.
limits: the two rows also differ in prompt (the runtime-pack prompt) and the ‡ row partly used an updated model ("Algorand SDK, Kapua and 135 PrestaShop instances ran on DeepSeek's 17 October 2026 update of DeepSeek-V4.1-Flash"); Codex CLI 0.153.4 in both; single generation per instance.

### 3. finding: Same model, different harness and reasoning setting swing results widely: DeepSeek-V4.1-Flash scores 82.8 Pass@1 in Codex CLI with high reasoning, 57.6 with reasoning off, 32.7 in OpenHands and 9.7 in Aider (both off).
file: `results/leaderboard.md`
> | Codex CLI† | DeepSeek-V4.1-Flash | off | 57.6 | 23.6 | 41.9 | 53.1 | 53.4 |
> | OpenHands† | DeepSeek-V4.1-Flash | off | 32.7 | 18.1 | 26.4 | 30.9 | 31.2 |
> | Aider† | DeepSeek-V4.1-Flash | off | 9.7 | 4.5 | 6.6 | 8.0 | 8.5 |
file: `results/leaderboard.md`
> | Codex CLI† | DeepSeek-V4.1-Flash | high | 82.8 | 33.8 | 64.2 | 75.9 | 76.3 |
file: `docs/agents.md`
> | LLM calls | 2.0 | 137.8 | 88.9 | 22.3 | 96.6 | 102.4 | 23.6 | 16.8 |
limits: † rows, no runtime packs; the call and time figures for Aider and OpenHands "cover the six and five projects that record them"; versions OpenHands sdk 1.34.0, Aider 0.86.2, Codex CLI 0.153.4; single generation per instance.

### 4. finding: Cost per useful output differs more than cost per run: dollars per kill-complete test range from 0.15 (Codex CLI, GPT-6 Luna) to 3.92 (Codex CLI, GPT-6 Sol), while Claude Code with Sonnet costs 0.680 per generation and 1.99 per kill-complete test.
file: `docs/agents.md`
> | Model, reasoning | DS, off | DS, off | DS, high | Sonnet, high | DS, off | DS, high | Luna, high | Sol, high |
> | $ per generation | 0.061 | 0.187 | 0.158 | 0.680 | 0.121 | 0.236 | 0.039 | 1.16 |
> | $ per kill-complete test | 1.56 | 1.21 | 0.49 | 1.99 | 0.55 | 0.74 | 0.15 | 3.92 |
limits: "Costs are list prices from recorded token counts"; paper's runs (no runtime packs); time and calls for Aider and OpenHands cover only six and five projects.

### 5. technique: Mutation-based test adequacy: a generated test counts as KillComplete only if it passes on the real code and fails on every mutant in the set the ground-truth test kills (recall = 1), with flaky and dropped pairs excluded.
file: `req2test/score.py`
> recall        = killed / scored,  scored = |G_i| - dropped
>     kill_complete = passed and scored > 0 and killed == scored
file: `docs/metrics.md`
> - **KillComplete**: the test passes and kills every scored pair of G_i
>   (recall = 1).

### 6. technique: LLM call budget enforced outside the agent: a relay that holds the API key forwards each model call and answers the 201st with HTTP 429, at which the harness stops the agent and scores what it wrote so far.
file: `req2test/inference/run_agent.py`
> reaches its provider through a relay that holds the API key and stops Codex at
> its 201st LLM call.
file: `req2test/inference/run_agent.py`
> #: The protocol's budget of LLM calls per generation (docs/agents.md).
> CALLS = 200
file: `req2test/inference/run_agent.py`
>         with relay.lock:
>             if relay.calls >= relay.cap:
>                 relay.capped.set()
>                 return self.answer(429, f"the budget of {relay.cap} LLM calls is spent")
>             relay.calls += 1

### 7. technique: Agent egress limited to the model provider: the sandbox has only its own loopback; a bridge passes HTTPS_PROXY traffic over a unix socket to a CONNECT proxy outside that tunnels only to allowlisted host:port and never terminates TLS.
file: `req2test/inference/egress.py`
> The agent's network namespace has nothing but its own loopback (bubblewrap's
> `--unshare-net`, Docker's `--network none`).  Two halves connect it to the
> allowed endpoints, as in the leaderboard's runs:
file: `req2test/inference/egress.py`
> * `tunnel`, which `run_agent.Proxy` serves outside the sandbox, is an HTTP
>   `CONNECT` proxy on a unix socket.  It opens a tunnel to an allowed
>   `host:port` and refuses every other target.  It never terminates TLS, so it
>   sees no request.

### 8. technique: Answer-leak guard: the runner refuses to start if any path bound into the agent's sandbox contains the benchmark home (ground truth), the output directory, the harness clone or the user's home.
file: `req2test/inference/run_agent.py`
>     # Nothing bound for the agent may hold what it must not see (docs/agents.md).
>     hidden = [("REQ2TEST_HOME", kits.req2test_home()), ("the output directory", outdir),
>               ("this clone", REPO_ROOT), ("your home directory", os.path.expanduser("~"))]
file: `req2test/inference/run_agent.py`
>             if path == root or path in root.parents:
>                 ap.error(f"the agent would see {name} ({root}) through {what} {path}")

### 9. technique: Host-independent tool set: the sandbox masks project toolchains, ripgrep and certain Python packages with /dev/null binds and empty read-only tmpfs, so what an agent can run is the same on every host.
file: `req2test/inference/toolset.py`
> MASKED_TOOLS = ("go", "gofmt", "php", "composer", "ruby", "gem", "bundle",
>                 "bundler", "irb", "java", "javac", "jshell", "mvn", "gradle",
>                 "rg")
file: `req2test/inference/toolset.py`
> A mask shadows a file with /dev/null and a directory with an empty
> read-only tmpfs.  It changes the sandbox, never the host, and is resolved at
> each launch, so a toolchain installed later is masked too.

### 10. instance: Comparable agent runs require a fixed generation protocol: one scored generation per instance, re-run only for provider or environment interruptions, no evaluator feedback, and a prompt that gives no advice on how to work (unmeasured).
file: `docs/agents.md`
> - **One scored generation per instance.** A generation is re-run only when a
>   provider-side limit or the benchmark's environment interrupted it, never
>   because of its outcome. Do not submit an interrupted generation as a
>   failure.
> - **No evaluator feedback.** The system may inspect the view and run the
>   project's code and tests, but the harness returns no execution feedback.
>   Only the final files are evaluated, once.
file: `docs/agents.md`
> The leaderboard's prompt (`build_prompt(row)`) gives no advice on how to work
>   and does not tell the agent to run, check or iterate on its tests.

### 11. instance: The task view hides target implementations behind placeholders that fail with "implementation hidden", so the agent can build and run the project but cannot read or execute the code under test (unmeasured).
file: `docs/views.md`
> In the target-hidden
> (TH) view, the bodies of the instance's target methods, and the helpers they
> delegate behaviour to, are also replaced by placeholders that fail with an
> "implementation hidden" error.
