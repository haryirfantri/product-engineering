---
name: verification-before-completion
description: Assess completion claims against current observations and disclose missing evidence.
---

# Product Engineering · Verification before completion

Apply [scope](references/shared/scope.md) and [coordination](references/shared/orchestration.md). For a handoff-only request, return the [handoff](references/shared/handoff.md) from available evidence and stop. On resume, establish current authority first.

1. Identify each claimed outcome and its required proof. Check the revision, inputs, tools and environment behind existing results. Inspect the actual state and run the smallest authorized fresh check needed for each claim.
2. Distinguish a demonstrated failure from an unavailable check. When a mandatory runner is absent, report the exact gap and withhold success. Do not repeat an unavailable call on unchanged evidence. Record limits of any authorized equivalent.
3. Give a verdict per claim with the observation, command, exit status, covered cases and outstanding checks. Distinguish observed behavior from lasting regression protection. Never start a second fix loop or edit during a verification-only request.

Use [verification](references/shared/verification.md) for each claim. State what you observed and what remains unverified.
