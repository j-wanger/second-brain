---
url: https://storage.googleapis.com/gweb-research2023-media/pubtools/7525.pdf
title: "Resolving Code Review Comments with Machine Learning (ICSE-SEIP '24)"
publisher: "Google (Fr\u00f6mmgen et al.)"
published: "2024-04"
fetched: 2026-11-24
source_type: paper
method: second-source wave 2 (review/second-source/wave2-result.json); quotes re-fetched verbatim by an independent checker; independence and claim checked
---
Web source: Resolving Code Review Comments with Machine Learning (ICSE-SEIP '24) (Google (Frömmgen et al.), 2024-04).

## Items

### 1. finding: Google's first version showed ML-suggested edits only to the author. Reviewers objected, so V2 showed edits to the reviewer as they typed. Reviewers approved about half, and the minimum precision dropped to 40% from 50%. Authors apply an ML edit to 7.5% of reviewer comments.
url: https://storage.googleapis.com/gweb-research2023-media/pubtools/7525.pdf
> Pitfall: decoupled reviewer from ML assistant.
> reviewers who were uncomfortable having an ML model “interpret” their comment into a suggested edit, and would prefer to preview the suggestion before providing it to the code author
> This led to a UI revision in V2, in which the reviewer is shown the ML-suggested edit (Figure 8) as they type their comment.
> reviewers only approved about half of the ML-suggested edits to their own comments
> dropping the V2 minimum precision to 40% from 50%
> code-change authors at Google address 7.5% of all reviewer comments by applying an ML-suggested edit.
limits: Here the reviewer wrote the comment the fix responds to, so the reviewer partly owns the fix. The paper also notes reviewers are pressed for time and move on quickly, which is partial support for the burden concern. The quotes come from pdftotext of the PDF and span line breaks, so the re-check should match on whitespace-normalised text.
idea: show-machine-fix-to-who-acts (against): The existing source is MetaMateCR (arXiv 2507.13499), a Meta system. This is Google's Critique and ML-suggested-edit system, a separate company and team.
