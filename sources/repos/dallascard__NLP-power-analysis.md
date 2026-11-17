---
repo: dallascard__NLP-power-analysis
url: https://github.com/dallascard/NLP-power-analysis
commit: a3f63b5efc1ef4f0dbbbbb69c33d0241d256e231
studied: 2026-11-16
files_read: [README.md, notebooks_for_power_calculations/accuracy.ipynb, notebooks_for_power_calculations/BLEU.ipynb, notebooks_for_power_calculations/power_sim.R, code_for_figures/Figure 01.ipynb, code_for_figures/Figure 03 (and 7 and 8).ipynb, analyses/GLUE/Analyze_reported_results.ipynb, analyses/SQuAD2/Explore_squad_data.ipynb, analyses/human_eval/meta_analysis.R, data/human_eval/highvar_lowmer_lmer.csv]
---
Companion code and data for "With Little Power Comes Great Responsibility" (Card et al., EMNLP 2020): simulation-based power analysis for comparing NLP systems on accuracy, BLEU and human ratings. It applies directly to deciding how many eval items, raters and runs an agent comparison needs.

## Items

### 1. idea: Before comparing two systems on an eval, estimate statistical power for the effect you expect; an underpowered comparison that comes out significant tends to overstate the gain (Type-M error) and can get its sign wrong (Type-S error).
file: `notebooks_for_power_calculations/accuracy.ipynb`
>     "    power = len([d for i, d in enumerate(diffs) if pvals[i] <= alpha and np.sign(d) == true_sign]) / r\n",
file: `notebooks_for_power_calculations/accuracy.ipynb`
>     "    type_m = np.mean(np.abs(sig_diffs) / np.abs(true_diff))\n",
>     "    type_s = np.mean(np.sign(sig_diffs) != true_sign)\n",
>     "    return power, mean_effect, type_m, type_s\n"

### 2. technique: Power for paired accuracy comparison by simulation: describe the two models as a 2x2 table of joint correct/incorrect probabilities (set by baseline accuracy, delta and agreement rate), draw multinomial test sets, run McNemar on each, count significant right-sign results.
file: `notebooks_for_power_calculations/accuracy.ipynb`
>     "        sample = np.random.multinomial(n=dataset_size, pvals=prob_table.reshape((4,))).reshape((2,2))\n",
>     "        acc_diff = (sample[0,1] - sample[1, 0]) / dataset_size\n",
>     "        test_results = mcnemar(sample)\n",

### 3. finding: Agreement between models decides power. With only the delta known (baseline 0.7, delta 0.02, 1000 items), power ranges from 0.119 (Type-M 3.004) at minimal agreement to 1.000 at maximal; with agreement 0.975, baseline 0.8, delta 0.02, 500 items, power is 0.800 (Type-M 1.118).
file: `notebooks_for_power_calculations/accuracy.ipynb`
>     "# If we ONLY know the difference in accuracy, one option is to compute bounds, assuming the best and worst case scneario\n",
>     "\n",
>     "baseline_acc = 0.7\n",
>     "delta_acc = 0.02\n",
>     "dataset_size = 1000\n",
file: `notebooks_for_power_calculations/accuracy.ipynb`
>       "Upper bounds:\n",
>       "Approx power = 1.000\n",
file: `notebooks_for_power_calculations/accuracy.ipynb`
>       "Lower bounds:\n",
>       "Approx power = 0.119\n",
>       "Approx Type-M error = 3.004\n",
file: `notebooks_for_power_calculations/accuracy.ipynb`
>     "agreement_rate = 0.975\n",
>     "baseline_acc = 0.8\n",
>     "delta_acc = 0.02\n",
>     "dataset_size = 500\n",
file: `notebooks_for_power_calculations/accuracy.ipynb`
>       "Approx power = 0.800\n",
>       "Approx Type-M error = 1.118\n",
limits: simulation with hypothesized parameters (r = 10000 draws, alpha 0.05), not measured on real models; the notebook calls itself starter code that needs consideration to apply to other cases.

### 4. finding: A pairwise human-preference test with true preference 0.65 has power 0.826 with 100 judgments but only 0.305 with 25.
file: `code_for_figures/Figure 01.ipynb`
>     "true_pref = 0.65\n",
>     "null_pref = 0.5\n",
>     "trials = 100000\n",
>     "n = 100\n",
file: `code_for_figures/Figure 01.ipynb`
>       "Power = 0.826\n"
file: `code_for_figures/Figure 01.ipynb`
>       "Power = 0.305\n"
file: `code_for_figures/Figure 01.ipynb`
>     "n = 25\n",
limits: binomial simulation, 100000 trials per setting, null preference 0.5, alpha 0.05; hypothetical effect.

### 5. finding: For BLEU, a true 1.0-point gain on a 2000-sentence test set (baseline 25.8, p_zero 0.13, the share of sentences with zero effect) is detected with power 0.756 under a randomization test, with Type-M error 1.200.
file: `notebooks_for_power_calculations/BLEU.ipynb`
>     "p_zero = 0.13\n",
>     "N = 2000\n",
>     "delta_bleu = 1.0\n",
>     "b_zero = 25.8\n",
file: `notebooks_for_power_calculations/BLEU.ipynb`
>       "Approximate power = 0.756\n",
>       "Approximate Type-M error = 1.200\n",
limits: 500 outer trials x 1000 randomizations, Laplace-mixture model of per-sentence effects with assumed parameters.

### 6. finding: In simulated Likert human evals (mixed-effects model, high-variance setting), a 0.05 mean difference has power 0.27 even with 500 items and 3 workers (0.34 with 10 workers); at a 0.1 difference with 50 items, adding raters lifts power from 0.44 (3 workers) to 0.7 (10 workers).
file: `data/human_eval/highvar_lowmer_lmer.csv`
> "5",0.05,500,0.27,3,"500","High var. settings"
> "6",0.05,500,0.34,10,"500","High var. settings"
> "7",0.1,50,0.44,3,"50","High var. settings"
> "8",0.1,50,0.7,10,"50","High var. settings"
file: `notebooks_for_power_calculations/power_sim.R`
>       power = simulate_power_params(200, num.workers, ex, num.workers, .5, diff, .14, .04, .11, .01, .26)
limits: 200 simulations per cell; variance parameters fixed from fitted public human-eval datasets; each item rated by num.workers annotators per condition; significance by |t| > 1.96.
