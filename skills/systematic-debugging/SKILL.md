---
name: systematic-debugging
description: Diagnose a reproducible defect or verify an authorized fix using Product Engineering evidence rules.
---

# Product Engineering · systematic-debugging

Identify the requested outcome first. Follow [scope](references/shared/scope.md) and [coordination](references/shared/orchestration.md). An explanation leaves the checkout untouched.

1. Compare the reported behavior with a working case. Use the [diagnosis guide](references/diagnosis.md) to isolate the first divergent state and test one hypothesis.
2. For an authorized fix, use the [single regression loop](references/shared/test-first.md) and [review](references/shared/review.md). Never assume a named implementation is interchangeable with a practice.
3. Apply [verification](references/shared/verification.md) to the specific claim. Distinguish observed facts, inference and outstanding checks.
4. For a handoff request, use the [handoff template](references/shared/handoff.md) and stop. A handoff alone authorizes no investigation or changes.
