---
name: product-engineering
description: Explicitly coordinate an engineering request across Product Engineering specialists.
---

# Product Engineering · Product Engineering

Apply [scope](references/shared/scope.md) and [coordination](references/shared/orchestration.md). For a handoff-only request, return the [handoff](references/shared/handoff.md) from available evidence and stop. On resume, establish current authority first.

1. Restate the outcome and identify one owner. Preserve explicit and continuing selections. If the requested action is ambiguous, inspect available evidence before asking. Do not turn an explanation or review into a fix.
2. Choose the relevant responsibility. Use systematic-debugging for diagnosis, domain-modeling for language, code-review-and-quality for findings, test-driven-development for implementation and verification-before-completion for evidence. Resolve internal identities within Product Engineering. Check availability before consulting. Describe local reasoning as local work.
3. A standalone router can investigate a failure, compare an actual diff against a requirement or carry out an authorized correction using the shared rules. For an explanation, reproduce safely and isolate the first divergent state. For findings only, give a concrete counterexample without edits. For a fix, own one [regression loop](references/shared/test-first.md) and apply [review](references/shared/review.md) without restarting the loop.
4. If ownership is disputed, separate conflicting evidence from role selection. Pause only the contested step, identify what would resolve it and continue safe independent work. Do not alternate calls without new evidence or silently replace a mandatory specialist. Report owner, actual calls, evidence and unresolved decisions.

Use [verification](references/shared/verification.md) for each claim. State what you observed and what remains unverified.
