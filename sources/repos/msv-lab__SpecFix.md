---
repo: msv-lab__SpecFix
url: https://github.com/msv-lab/SpecFix
commit: f3a36b35ca4390c6024c7b9f1ed9670a6b5eab8d
studied: 2026-11-16
files_read: [README.md, specfix/main.py, specfix/cluster.py, specfix/evaluator.py, specfix/prompting.py, experiment/crosshair_cluster_comparison/README.md, experiment/crosshair_cluster_comparison/cluster.py, experiment_results/cross_model/README.md]
---
SpecFix (ASE 2025 artifact) detects ambiguity in natural-language programming tasks by sampling many LLM programs and clustering them by behaviour on generated inputs, then rewrites the requirement until the samples agree. The repo ships raw per-problem result JSONL but no aggregated numbers beyond one clustering-validity check.

## Items

### 1. idea: Disagreement among many sampled solutions is a signal that the task specification is ambiguous, so repair the requirement rather than the code.
file: `README.md`
> SpecFix is a Python toolkit for repairing ambiguous programming problems by combining large language models with differential testing. It detects inconsistencies in task specifications, clusters candidate solutions by behaviour, and iteratively proposes refined requirements that better match the intended solution space.

### 2. technique: Ambiguity detection: sample 20 programs (default), cluster by outputs on LLM-generated inputs, compute normalized entropy over cluster sizes plus example-consistency; flag ambiguous if entropy > 0 or weighted consistency < 1.
file: `specfix/main.py`
>     parser.add_argument("-c", "--cluster_sample_size", type=int, default=20)
file: `specfix/cluster.py`
>     def calculate_entropy(self):
>         if len(self.cluster_list) == 1 or len(self.cluster_list) == 0:
>             self.entropy = 0
>         else:
>             entropy = sum([-cluster.probability * math.log(cluster.probability) for cluster in self.cluster_list])
>             self.entropy = entropy / math.log(len(self.cluster_list))
file: `specfix/evaluator.py`
>         if clusters.entropy > 0 or 0 <= clusters.weighted_test_consistency < 1:
>             return True, clusters

### 3. technique: Repair loop of up to 3 attempts: take the largest example-consistent cluster as reference, show up to 5 diverging clusters with their differing outputs to localize the ambiguity, rewrite the requirement, re-sample and re-cluster; keep a rewrite only if consistency rises or entropy falls.
file: `specfix/evaluator.py`
>         for repair_attempts in range(3):
>             repair_method, largest_cluster = clusters.select_repair_method()
file: `specfix/cluster.py`
>     def get_other_clusters_and_diff_outputs(self, cluster, cluster_limit=5):
file: `specfix/evaluator.py`
>     def _clusters_improved(self, current, previous) -> bool:
>         current_consistency = current.weighted_test_consistency
>         previous_consistency = previous.weighted_test_consistency
>         if current_consistency > previous_consistency:
>             return True
>         if (
>             current_consistency == previous_consistency
>             and current.entropy < previous.entropy
>         ):
>             return True
>         return False

### 4. technique: The rewrite prompt pins the original examples: the model must keep every example and assertion unchanged and align the new wording with a reference implementation and the diverging input/expected-output pairs.
file: `specfix/prompting.py`
> Important notes:
> - **Do NOT change** the examples, assertions, input/output samples in the original requirement and **KEEP** them in the revised requirement.
> - If the ambiguous requirement contains description of other functions, keep those descriptions in the revised requirement.

### 5. finding: Clustering programs by outputs on generated tests agrees closely with clustering by symbolic-execution equivalence (CrossHair diffbehavior) on MBPP: average Rand index 0.9470435347628331.
file: `experiment/crosshair_cluster_comparison/README.md`
> Execute `./cluster.py diff` to measure average Rand index.
>
> Output: `0.9470435347628331`
file: `experiment/crosshair_cluster_comparison/cluster.py`
> MBPP_DATA = 'mbpp.jsonl'
limits: none stated (MBPP only; CrossHair run with a 30 s timeout per pair in the script; sample size and model not stated)
