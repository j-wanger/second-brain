---
repo: STAMP-project__pitest-descartes
url: https://github.com/STAMP-project/pitest-descartes
commit: 20cbecff6fab5a3bdfcdc048371981cbae973fd5
studied: 2026-11-16
files_read: [README.md, src/site/markdown/how-does-it-work.md, src/site/markdown/comparison.md, src/site/markdown/mutation-operators.md, src/main/java/eu/stamp_project/descartes/reporting/models/MethodClassification.java, src/main/java/eu/stamp_project/descartes/reporting/models/MethodReport.java]
---
Descartes is a PIT mutation engine for Java that applies extreme (method-level) mutation to find pseudo-tested methods: code whose tests pass even when the whole method body is removed. The agent angle is checking whether tests (including agent-written ones) actually constrain the code; the repo itself has no agent content.

## Items

### 1. technique: Extreme mutation checks test-suite adequacy per method: replace the whole body with a constant return or empty body; if no such mutant is detected the method is pseudo-tested, mixed results mean partially-tested.
file: `src/site/markdown/how-does-it-work.md`
> All statements in a `void` method are removed. If the method is not `void`, the body is replaced by a single return statement producing a constant value. 
file: `src/main/java/eu/stamp_project/descartes/reporting/models/MethodClassification.java`
>       // Has detected and not detected transformations at the same time
>       return PARTIALLY_TESTED;
file: `src/main/java/eu/stamp_project/descartes/reporting/models/MethodClassification.java`
>       case DETECTED:
>         return TESTED;
>       case NOT_DETECTED:
>         return PSEUDO_TESTED;

### 2. finding: Across the open-source Java projects tabled, extreme mutation produced far fewer mutants and ran much faster than PIT's default engine, e.g. commons-cli 271 mutants in 0:00:13 vs 2560 in 0:01:26; spoon 2:24:55 vs 56:47:57.
file: `src/site/markdown/comparison.md`
> In all cases Descartes created fewer mutants and employed much less time to complete the analysis.
file: `src/site/markdown/comparison.md`
> | [commons-cli](https://github.com/apache/commons-cli)                    | 0:00:13   | 271     | 0:01:26  | 2560    |
file: `src/site/markdown/comparison.md`
> | [spoon](https://github.com/INRIA/spoon)                                 | 2:24:55   | 4713    | 56:47:57 | 43916   |
file: `src/site/markdown/comparison.md`
> Nevertheless, the results given by Descartes are coarse-grained compared to Gregor but more actionable and easier to understand and fix. It is, in general, not a replacement, but a tool to discover the worst tested methods in a project. Also since it takes less time, Descartes can be used more frequently. 
limits: single run per project, no trial count or hardware stated; authors note results are coarse-grained and not a replacement for fine-grained mutation; score correlation is in a separate experiments repo not included here.
