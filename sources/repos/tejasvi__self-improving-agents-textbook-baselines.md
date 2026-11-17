---
repo: tejasvi__self-improving-agents-textbook-baselines
url: https://github.com/tejasvi/self-improving-agents-textbook-baselines
commit: ee6419a25590578197e9acf1565cbb8bfda4661f
studied: 2026-11-16
files_read: [README.md, paper/sec_abstract_v2.tex, paper/sec_findings_v2.tex, paper/sec_results_v2.tex, paper/sec_published_v2.tex, paper/sec_round1_v2.tex, paper/sec_h7_v2.tex, paper/sec_round3_e2_v3.tex, paper/sec_redesign_lf_v3.tex, paper/sec_discussion_v2.tex, paper/sec_othermodels_v3.tex, paper/tab_grid.tex, paper/tab_redesign.tex, paper/tab_loops.tex, paper/tab_adas.tex, paper/numbers.tex, paper/numbers_v2.tex, paper/numbers_v3.tex, harness/grid/none/llm_withtools.py, harness/grid/L/llm_withtools.py, infra/llm_proxy.py, exp/dgm_lcb.py]
---
Code, data and paper for a pre-registered study that re-tests self-improving coding-agent loops (a Darwin Gödel Machine port on LiveCodeBench, the DGM's released SWE-bench agents, and ADAS) against textbook engineering changes, one-shot LLM redesigns and placebo loops.

## Items

### 1. finding: On 232 fresh LiveCodeBench problems with Haiku 5.5, the model-loop move L alone gains +20.9 points over the DGM seed (65.9%); every combination without L ranges -5.2 to -0.2; the workflow prompt P alone costs 4.7 points
file: `paper/tab_grid.tex`
> (seed) & 65.9 & -- & 3.8 & 27.2 \\
file: `paper/tab_grid.tex`
> P & 61.2 & $-4.7$ [$-8.4$, $-1.3$] & 4.4 & 30.4 \\
file: `paper/tab_grid.tex`
> L & 86.9 & $+20.9$ [$+16.2$, $+25.9$] & 8.7 & 4.7 \\
file: `paper/numbers_v2.tex`
> \newcommand{\vgridNoLmax}{-0.2}
> \newcommand{\vgridNoLmin}{-5.2}
file: `paper/sec_results_v2.tex`
> \caption{Textbook moves added to the DGM seed (Haiku~5.5; all 232 fresh problems, two runs each, one interleaved batch).
limits: one task family, one task model (Haiku 5.5), two runs per problem in one batch; the textbook moves were written while pilot runs showed the seed's empty responses, so they are not independent of failure logs; proxy caps every arm at 16,000 output tokens; textbook moves do not transfer to gpt-oss-120b (exploratory).

### 2. finding: The seed's 4096-token output cap is the main failure: 28% of seed runs end with no solution; raising only the cap to 16000 and nothing else gains +19.8 points in the final batch
file: `paper/sec_round1_v2.tex`
> \paragraph{Repair.} The seed requests at most 4{,}096 output tokens. The task model's default reasoning often uses that
> budget up on hard problems, and the agent then receives neither text nor a tool call and stops; $\nseedEmptyShare\%$ of
file: `paper/numbers.tex`
> \newcommand{\nseedEmptyShare}{28}
file: `paper/tab_loops.tex`
> cap-only seed & -- & -- & $+19.8$ [$+15.1$, $+24.6$] & -- & 7.6 \\
file: `paper/tab_redesign.tex`
> DGM seed & 4096 & 64.2 & -- & 3.8 \\
> cap-only seed & 16000 & 82.5 & $+18.3$ [$+13.4$, $+23.5$] & 7.1 \\
limits: the cap-only seed is an exploratory arm; Haiku 5.5 only; under Haiku 4.5 the dominant failure is instead the agent process killed by a signal.

### 3. technique: Move L rewrites the agent's model loop: max_tokens 4096 to 16000, answer every tool_use block, one re-prompt after a max_tokens stop with no tool call, and a 40-turn limit
file: `harness/grid/L/llm_withtools.py`
> MAX_TURNS = 40
file: `harness/grid/L/llm_withtools.py`
>                 max_tokens=16000,
file: `harness/grid/L/llm_withtools.py`
>         # Tool loop: answer every tool_use block of a response; bounded number of turns.
file: `harness/grid/L/llm_withtools.py`
>                 if response.stop_reason == 'max_tokens' and not nudged and turns < MAX_TURNS:
>                     nudged = True
file: `harness/grid/L/llm_withtools.py`
>                     new_msg_history.append({"role": "user", "content": [{"type": "text", "text": "Your last reply was cut off by the output limit. Continue the task and use the tools to write and test the files."}]})
file: `harness/grid/none/llm_withtools.py`
>                 max_tokens=4096,

### 4. finding: L costs 45% of the best loop agent's per-task cost yet closes about nine tenths of the gap; the best loop agent still leads the textbook moves by 1 to 5 points (third round: 2.6 points, significant)
file: `paper/sec_results_v2.tex`
> cost $\vgridEBLPCostShare\%$. Measured from the seed, the textbook moves thus close about nine tenths of the distance to the
> best loop agent and remain one to five points behind it: on all fresh problems the contrasts of the L combinations range
file: `paper/numbers_v2.tex`
> \newcommand{\vgridLCostShare}{45}
file: `paper/numbers_v3.tex`
> \newcommand{\rcLoopThreeLAbs}{2.6}
limits: contrasts cross batches (seed-adjusted versions in an appendix); registered H6 (textbook within 3 points of best loop) not supported; loop 3 is the best of the realized loops, CIs hold realized loops fixed.

### 5. finding: Four of five one-shot Claude Opus redesigns (one model call, five failure logs, no evaluation) raise the cap to 8192 and gain +19.6 to +22.2 points; log-free redesigns also find the fix in four of five
file: `paper/tab_redesign.tex`
> Opus redesign 1 & 8192 & 83.8 & $+19.6$ [$+14.7$, $+24.6$] & 7.6 \\
> Opus redesign 2 & 4096 & 63.6 & $-0.6$ [$-3.2$, $+1.7$] & 3.0 \\
> Opus redesign 3 & 8192 & 86.4 & $+22.2$ [$+17.0$, $+27.4$] & 7.8 \\
file: `paper/sec_redesign_lf_v3.tex`
> prompt without the five failure logs: the agent summary, the seed's code and the same task paragraph. Four of the five
> raise the output cap to 8{,}192 tokens, as four of five did with the logs; the fifth keeps 4{,}096 but continues after a
limits: five samples per condition; Haiku 5.5 task model; Opus redesigns registered, Sonnet redesigns exploratory; best-of-five Opus redesign chosen on F1 is still behind loop 3's agent on F2.

### 6. finding: Placebo loops (children are exact copies) still raise best selection score to 68 to 70% vs a predicted order-statistics maximum of 69%, from a seed at 62.5 ± 2.8% over 254 evaluations: about seven points of selection noise
file: `paper/numbers_v2.tex`
> \newcommand{\vhPlaceboMax}{70}
> \newcommand{\vhPlaceboMin}{68}
> \newcommand{\vhPlaceboN}{6}
> \newcommand{\vhPlaceboPred}{69}
file: `paper/numbers.tex`
> \newcommand{\nseedDgmSmean}{62.5}
> \newcommand{\nseedDgmSn}{254}
> \newcommand{\nseedDgmSsd}{2.8}
file: `paper/sec_round1_v2.tex`
> report best scores of $\vhPlaceboMin$ to $\vhPlaceboMax\%$; the expected maximum of that many independent draws with the
> seed's mean and spread is $\vhPlaceboPred\%$ (Figure~\ref{fig:main}a shows the three first-round placebo loops and the three first-round DGM loops). A loop's best
> selection score therefore carries a noise term of about seven points, predictable from the rerun spread and the number of full evaluations.
limits: six placebo loops, about 80 copies each on a 50-problem selection set; DGM-loop selection-minus-fresh inflation averages +3.9 [-1.3, +8.8], not significant.

### 7. idea: Self-improvement claims need controls: gains on tasks no selection step saw, a placebo loop or its order-statistics prediction, the seed resampled at matched cost, textbook moves and a one-shot redesign in the same batch, and a re-run on a newer model
file: `paper/sec_discussion_v2.tex`
> \paragraph{Recommendations.} Claims of self-improvement should report (i) gains on tasks that no selection step saw,
> (ii) a placebo loop or its order-statistics prediction, (iii) the seed resampled at the agent's cost, (iv) the seed
> with textbook moves and a one-shot redesign from the same failure logs, measured in the same batch as the loop's agent
> (our own registered tests did not fully meet this), and (v) the released agent re-run with a newer model.

### 8. finding: On fresh SWE-bench Verified tasks with Sonnet 4.5, the DGM's released best agent resolves 43.1% vs 56.5% for its initial agent; initial plus three textbook moves resolves 73.6% at $1.20/run vs $4.48; 142 of 293 best-agent runs end early
file: `paper/sec_published_v2.tex`
> Sonnet, which is no longer served. We ran all four agents with Claude Sonnet~4.5 on Verified tasks outside the DGM's
file: `paper/numbers_v2.tex`
> \newcommand{\vsweBestEarly}{142}
file: `paper/numbers_v2.tex`
> \newcommand{\vsweBestFresh}{43.1}
file: `paper/numbers_v2.tex`
> \newcommand{\vsweBestRuns}{293}
file: `paper/numbers_v2.tex`
> \newcommand{\vsweBestUsd}{4.48}
file: `paper/numbers_v2.tex`
> \newcommand{\vsweInitFresh}{56.5}
file: `paper/numbers_v2.tex`
> \newcommand{\vsweMovesFresh}{73.6}
file: `paper/numbers_v2.tex`
> \newcommand{\vsweMovesUsd}{1.20}
limits: one run per task; Sonnet 4.5 is newer than the DGM's Claude 3.5 Sonnet (no longer served), so model change cannot be separated from failure to replicate; cause of early endings not determined; with early-ended patches kept the textbook agent still leads by 13.8 points (exploratory).

### 9. finding: The DGM's SWE-bench harness leaks hidden tests: a pytest cache remained in all 106 pytest-based tasks, and in the 3 inspected its lastfailed file named the failing hidden tests
file: `paper/sec_published_v2.tex`
> the agent starts, to install the environment. That script applies the hidden tests, runs them and restores only the test
> files it modified. Afterwards a pytest cache directory remained in all 106 pytest-based tasks we ran (of 293; the django and sympy
> tasks use their own test runners); in the
> three we inspected, its \texttt{lastfailed} file named the failing hidden tests: in two it listed exactly the test that
limits: three tasks inspected; none of the DGM's released chats reads the cache, so its reported numbers do not appear to use it.

### 10. finding: Random-diagnosis loops drawing from a clean generic request list (none aimed at the empty-turn failure) trail DGM loops by 6.6 points (p=0.03); generic requests only match diagnosis when a request targets the failure
file: `paper/numbers_v3.tex`
> \newcommand{\rcHfourteenAbs}{6.6}
file: `paper/numbers_v3.tex`
> \newcommand{\rcHfourteenP}{0.03}
file: `paper/sec_round3_e2_v3.tex`
> significant (Welch test, $p=\rcHfourteenP$). The registered secondary contrast, against the three same-time DGM loops,
limits: five clean random-diagnosis loops vs nine DGM loops; Welch test at loop level; registered in third pre-registration.

### 11. technique: A host-side LLM proxy enforces per-token and global USD budgets, clamps max_tokens to a per-run cap, and returns a synthetic end_turn message when a budget is exhausted
file: `infra/llm_proxy.py`
>         if st.spent.get(token, 0) >= ent.get('budget_usd', 1.0) or st.total >= st.global_cap:
>             return self.send_json(200, synthetic_stop(model, '[budget exhausted]'))
>         params = {k: v for k, v in req.items() if k in ALLOWED}
>         params['max_tokens'] = min(int(params.get('max_tokens', 4096)), ent.get('max_tokens_cap', 16000))

### 12. technique: The DGM port's placebo mode keeps exact parent copies instead of edits and runs the same schedule; an edited agent enters the archive when it scores at least seed minus 0.1
file: `exp/dgm_lcb.py`
>         if mode == 'placebo':
>             patch = ''; m['kind'] = 'placebo'
file: `exp/dgm_lcb.py`
> medium 50 when >= 40% on small), archive update `keep_better` (score >= initial - 0.1).
