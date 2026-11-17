---
repo: binwiederhier__ntfy
url: https://github.com/binwiederhier/ntfy
commit: 59f9931f0f365f1e33871ed9d641b33e8039c190
studied: 2026-11-16
files_read: [docs/ai-policy.md, docs/releases.md, docs/integrations.md]
---
A self-hostable HTTP pub-sub push notification service (server, web app, CLI and phone apps). Its in-scope content is the maintainer's stated process for shipping AI-written code, not the product itself.

## Items

### 1. instance: A large AI-written change (PostgreSQL backend, one PR) shipped only after weeks of line-by-line human review, AI-generated before/after comparison documents, load and manual regression tests, and an opt-in community test period (unmeasured).
file: `docs/releases.md`
> The code was written by Cursor and Claude, but reviewed and heavily tested over 2-3 weeks by me. I created comparison documents,
> went through all queries multiple times and reviewed the logic over and over again. I also did load tests and manual regression tests,
> which took lots of evenings.
file: `docs/ai-policy.md`
> For larger changes, I usually read through the diff several times and ask the AI to put together before-and-after
> comparisons to help me check the logic. I also run manual regression tests and load tests on a staging server before
> releasing those changes on ntfy.sh.

### 2. instance: Contributor policy accepts AI-assisted pull requests but closes ones that look unreviewed: the submitter, not the maintainer, must be the first human to read the code (unmeasured).
file: `docs/ai-policy.md`
> **AI-assisted pull requests are welcome**, but please **don't make me the first human to read your code**. Before you
> submit a pull request, review the code, make sure you understand it, and test it yourself. Don't pass along whatever
> your AI tool produced and leave the review to me. **[Don't meat proxy me!](https://nomeatproxy.com/)**
file: `docs/ai-policy.md`
> Pull requests that appear to have been generated and submitted without human review will be closed.
