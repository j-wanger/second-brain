---
repo: intel__dokimi
lens: measure
docs_read: [dokimi/docs/evaluating-treatments.md, dokimi/docs/repo-evaluation-contract.md]
---
## Items

### finding: Giving the LLM judge each arm's skill material raised mean intact scores 85.9 to 89.9 but lowered pairwise accuracy on deliberate degradations 0.869 to 0.808; better on contradictions (20/24, p = 0.002), worse on wrong tool names (0.891 → 0.674).
file: `dokimi/docs/evaluating-treatments.md`
> What this changes is the evidence the judge has, not how well it separates good
> answers from bad ones. On 81 skill-arm answers to the perf golden set (Haiku 4.5
> judge, 24 bases, one run), the full material raised the mean intact score from
> 85.9 to 89.9, while pairwise accuracy on deterministic degradations went from
> 0.869 to 0.808: better on an appended contradiction of the skill (score drop
> +11.5, 20/24 pairs, sign test p = 0.002), worse on wrong tool names (0.891 →
> 0.674, not significant at this size), unchanged on wrong numbers. A skill arm's
> delta measured with the material is therefore on a higher level than one
> measured without it, and the difference between the two is not evidence that
> the skill helps.
limits: 81 answers, 24 bases, one run, Haiku 4.5 judge, one golden set (perf); the wrong-tool-name drop is "not significant at this size".

### finding: A one-call tool-preference proxy overstated a wording effect about twofold versus the real harness: −0.42 on the proxy against −0.20 on Claude Code, same direction.
file: `dokimi/docs/evaluating-treatments.md`
> - **Treat a proxy as an upper bound on effect size.** A one-call proxy (the
>   `skill-catalog:` arm, `tools preference`, `novelty routing`) shows every
>   description in full and gives the model no reason to explore first. In one
>   measured case the effect kept its direction on Claude Code but was about half
>   as large (−0.42 on the proxy, −0.20 on the harness;
limits: one measured case; sample size and model not given here (pointed to tool-preference.md).

### finding: Regrading archived agent runs on another host changed the grade for 14 of 308 copied oneDAL runs because build answers named absolute artifact paths; a fixed in-container mount path removes that.
file: `dokimi/docs/repo-evaluation-contract.md`
>   thing after a run directory is archived or regraded on another host. On
>   oneDAL, 14 of 308 copied runs regraded differently because build answers
>   name an absolute artifact path; a fixed mount fixes that without changing
>   any repository.
limits: one repository (oneDAL); the after-fix regrade count is not reported.
