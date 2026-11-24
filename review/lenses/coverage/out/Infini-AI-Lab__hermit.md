---
repo: Infini-AI-Lab__hermit
lens: coverage
---
## Items

### instance: Hermit learns only a harness adapter. It leaves weight training and methods needing log-probabilities or multiple samples outside scope, because base agents such as Codex do not expose them (unmeasured)
file: `docs/framework/agent-layers.md`
> - Learning a Base Agent itself: full Meta-Harness rewrites the agent's own loop; here only the adapter is learned.
> - Methods that need a model's internals, such as log-probabilities, several samples per call or training the
>   weights: Base Agents such as Codex do not expose them.
decision: improving-the-harness/2 (condition): When the product runs on a closed agent, scaffold is the only lever available, whatever the reasoning-versus-multi-step question.
