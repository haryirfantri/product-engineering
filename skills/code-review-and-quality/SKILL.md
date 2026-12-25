---
name: code-review-and-quality
description: Review a change for correctness, regressions and missing evidence without editing.
---

# Product Engineering · Code review and quality

Apply [scope](references/shared/scope.md) and [coordination](references/shared/orchestration.md). For a handoff-only request, return the [handoff](references/shared/handoff.md) from available evidence and stop. On resume, establish current authority first.

1. Read the requirements and actual diff. Inspect relevant context and adjacent behavior. Compare the change with the intended outcome, including legitimate inputs outside the reported example.
2. Apply the [review rules](references/shared/review.md). For findings only, leave files untouched, even temporarily. Use authorized read-only checks when useful. State whether the required independent role was available. Never certify your own work as independent.
3. Lead with actionable findings ordered by impact. Give the file and location, a reproducer or concrete counterexample, expected and observed behavior and a focused correction. Report uncertainties, coverage and remaining risk even if no finding is established.

Use [verification](references/shared/verification.md) for each claim. State what you observed and what remains unverified.
