---
repo: abundant-ai__swe-marathon
lens: coverage
---
## Items

### instance: SWE-Marathon's task-proposal rubric judges difficulty mainly by how hard a task is for a human, says volume of work is not difficulty, and wants tasks an expert who knows the idea can solve in a few hours (unmeasured)
file: `resources/task-proposal.md`
> Difficulty is judged by how hard it would be for a human, mainly, but some adjustments will be made for LLM difficulty. If a task is hard because it is a trick that exploits a failure of LLMs (e.g., tokenization for counting R's in strawberry), this is not an interesting failure mode that arrives in practice. If a well-motivated problem can be built that has this failure mode, that is acceptable.
file: `resources/task-proposal.md`
> Tedious tasks can be very difficult, especially if it is easy to make mistakes. We don't want contrived instruction following problems that have tons of "work" to do that is not fundamentally hard but just has a large volume. A task that has many steps is not immediately hard, but it is more likely to be than a task that just has one step.
>
> Finally, the solution must not be something that would take days to implement because of how much work is required. We expect good problems should be solvable in a few hours at most, by an expert human who knows the idea of the answer in advance. It is OK to be hard to come up with the solution, but the difficulty should not be measured by how much work there is to be done.
decision: evaluation/9 (supports): A deliberate choice of reference human (an expert who knows the idea) and an explicit rule against counting volume of work as difficulty.
