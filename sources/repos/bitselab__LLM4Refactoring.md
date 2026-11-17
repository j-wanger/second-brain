---
repo: bitselab__LLM4Refactoring
url: https://github.com/bitselab/LLM4Refactoring
commit: 28108cde5d802181e934411aa39207af00cbc669
studied: 2026-11-16
files_read: [README.md, data/taxonomy/README.md, data/prompts/Rename Attribute/9/prompt4.txt, data/bugs/13/prompt3.txt, data/bugs/13/gemini.txt, tool/RefactoringMirror/src/main/java/org/refactoringmirror/RefactoringMirror.java]
---
Replication package for an empirical study of LLMs performing Java refactorings on 180 real-world instances, with prompt variants of increasing specificity, a set of unsafe LLM refactorings, and a tool (RefactoringMirror) for mitigating them. The results live in a spreadsheet (data/evaluations.xlsx), so no measured numbers can be quoted from text files here.

## Items

### 1. instance: Detect-and-reapply mitigation of unsafe LLM edits: identify which refactorings the LLM performed by diffing its output against the input, then reapply them with a trusted refactoring engine instead of keeping the LLM's code; the repo's code implements only the detection half. (unmeasured)
file: `README.md`
> RefactoringMirror: the implementation of the proposed detect-and-reapply based bug mitigation.
file: `tool/RefactoringMirror/src/main/java/org/refactoringmirror/RefactoringMirror.java`
>                     System.out.println("The identified refactoring conducted by LLMs: ");
file: `README.md`
> The refactoring solutions suggested by LLMs are unsafe in that they either change the functionality of the source code or introduce syntax errors.

### 2. instance: Prompts escalate in specificity: generic review request, then refactoring type, then a named target ("there is a low-quality method name"); per-subcategory prompts add a before/after worked example and limit the search space to the enclosing method or class. (unmeasured)
file: `README.md`
>   Rename method refactorings are frequently employed to modify low-quality identifiers to improve readability.
>   In the preceding code, there is a low-quality method name: [low-quality name]
>   You may employ rename method refactorings to improve the preceding code and generate the refactored code.
file: `data/taxonomy/README.md`
> &emsp;**Search Space Limitation:** The to-be-refactored method.
