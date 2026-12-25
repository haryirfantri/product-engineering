# Engineering methodology

[Product Engineering](README.md) · Design discussion · 25 December 2026

## Proposed workflow

### Eight phases, entered as needed

| Phase | Useful output |
| --- | --- |
| Discover | User problem, evidence and unresolved assumptions |
| Define | Acceptance criteria and exclusions |
| Design | Domain boundaries, interface decisions and tradeoffs |
| Plan | Ordered steps with a check for each |
| Build | Small, tested changes |
| Verify | Findings, results and remaining gaps |
| Ship | Readiness, recovery steps and authorized release actions |
| Improve | Observed outcomes and the next regression scenario |

A bug can enter at Build, a review at Verify and a retrospective at Improve. A request to brainstorm ends before implementation.

## How the workflow runs

Identify the requested outcome from context. If it remains ambiguous, investigate first as described in Decision 3. Stay within that scope. Choose the mode by consequence and reversibility, then by size. Reassess if new evidence changes the risk.

| Mode | Use when | Expected work |
| --- | --- | --- |
| Lightweight | A local change is easy to reverse and its effects are clear | Make the focused change, inspect the diff and verify the affected output |
| Standard | A feature, integration, bug fix or refactor changes behavior | Define success, plan in small steps, test behavior, review the diff and verify integration |
| Deep | The change touches permissions, sensitive data, payments, migrations, breaking contracts or major architectural decisions | Add failure analysis, tiered review under Decision 5, recovery planning and wider regression checks |

**Example — a dashboard filter.** Use Standard. Clarify whether the filter should survive a refresh if the product has no precedent. Test matching, empty results and reset. Check keyboard use and narrow screens. Bring in API design only if the endpoint contract changes. If the filter also determines which tenants can see records, switch to Deep and verify allowed and denied access on the server.

Ask about unresolved decisions that materially affect the result. Use the full interview only when warranted. If a browser or independent reviewer is unavailable, run the checks that remain possible and state the gap. A mode never grants permission to deploy or modify live data.

## Accepted operating rules · [D003–D005](decisions.md)

### 3. Investigate first and use context to resolve intent

When a report leaves the desired outcome unclear, investigate within the existing scope before asking a question. Inspect relevant code, tests and available evidence without editing the project. Use the conversation, prior authorization and project conventions to interpret the report.

- If the context already authorizes a fix, implement and verify it without asking again.
- If the user wants an explanation or review only, provide the findings and stop.
- If intent remains unclear, summarize what the evidence shows and ask one focused question before editing.

Resolve routine technical decisions independently using available evidence and project conventions. Knowing how to fix a bug does not itself authorize a change.

### 4. Risk-based autonomy

When new evidence raises the risk, switch to Deep mode and strengthen the analysis, testing and recovery plan. Existing authorization still applies. Entering Deep mode alone never triggers an approval request.

Pause only the affected step when a material decision remains unresolved or the next action exceeds the authorized scope. Ask for the missing decision or authorization if needed to proceed. Continue independent work that remains authorized.

For example, an agent asked to fix duplicate checkout charges can prepare and test a local fix. If it discovers earlier duplicate charges, it should report them. Issuing refunds or deploying the fix requires authorization covering those actions.

### 5. Tiered review

| Mode | Review expectation |
| --- | --- |
| Lightweight | Inspect the diff and verify affected behavior. |
| Standard | Perform structured self-review. Seek independent review when it would help. |
| Deep | Prefer independent review. If unavailable, perform structured self-review and disclose the gap. |

For structured self-review, recheck assumptions and acceptance criteria against the diff, look for counterexamples and failure paths, and report which checks support the findings. Identify who performed the review accurately.

An explicit project requirement for independent review applies in every mode. If no independent reviewer is available, continue authorized work and report the requirement as outstanding. Self-review cannot satisfy that requirement. Distinguish what was implemented, what was verified and whether all applicable release requirements are met.

See [pilot checks](evaluation.md) for examples of how to evaluate these rules.
