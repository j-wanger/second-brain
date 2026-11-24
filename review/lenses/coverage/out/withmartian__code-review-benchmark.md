---
repo: withmartian__code-review-benchmark
lens: coverage
---
## Items

### instance: The code-review benchmark's authors state the limits of measuring review bots in real use. It gives no counterfactuals and confounds tool adoption with repository traits. It cannot separate model quality from harness quality, and it cannot measure new or private tools (unmeasured)
file: `methodology/full.md`
> You can't get counterfactuals. You can't run two tools on the same repo — if only one is installed you don't have a comparison, and if both are installed they have access to each other's output. Even forking the repo and running a second tool separately means you've left the in-the-wild setting. Tool adoption also correlates with repo characteristics — maybe one language tends toward a particular tool, or repos that are easier to review use a less expensive tool. These distributional differences make direct tool-to-tool comparison unreliable.
>
> You can't separate model quality from harness quality. The online benchmark measures the full product — model plus the harness around it (context gathering, prompt engineering, output formatting, integration). A mediocre model with an excellent harness could outperform a better model with a worse one. The online benchmark can't decompose what's driving performance. This is a fundamental confound: if you want to know which model is better, you need to hold the harness constant, which only the offline benchmark with a standardized evaluation harness can do.
>
> You can't measure new or private tools. There's no in-the-wild data for a tool that hasn't been publicly deployed, or a new model that hasn't been integrated into a product yet.
decision: evaluation/10 (condition): Says what real-use measurement cannot carry: head-to-head comparison, model versus harness credit, and undeployed tools. Those stay offline.
