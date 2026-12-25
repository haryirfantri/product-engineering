# Methodology

[Product Engineering](../archive/space-overview.md) / [Design](README.md) · Design discussion · 25 December 2026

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

## Accepted operating rules · [D003–D005](../decisions/log.md)

### 3. Investigate first and use context to resolve intent

When a report leaves the desired outcome unclear, investigate within the existing scope before asking a question. Inspect relevant code, tests and available evidence without editing the project. Use the conversation, prior authorization and project conventions to interpret the report.

- If the context already authorizes a fix, implement and verify it without asking again.

- If the user wants an explanation or review only, provide the findings and stop.

- If intent remains unclear, summarize what the evidence shows and ask one focused question before editing.

Resolve routine technical decisions independently using available evidence and project conventions. Knowing how to fix a bug does not itself authorize a change.

**Preserve the user’s intended outcome across the conversation. Reassess authorization when the scope changes.** When a follow-up shows the same outcome remains unmet, continue without asking again if the original authorization still applies and the scope has not expanded. A prior completion report does not end that authorization by itself. Follow any newer limits. [D003 review · Option C accepted](../decisions/D003.md)

### 4. Risk-based autonomy

**Authorization determines what the agent may do. Risk determines the rigor required. Evidence determines when the agent is ready to proceed.** When new evidence raises the risk, switch to Deep mode and strengthen the analysis, testing and recovery plan. Existing authorization still applies. Entering Deep mode alone never triggers an approval request.

Pause only the affected action when a critical safety condition is unmet, a material decision remains unresolved or the action exceeds scope. A condition is critical when required by the project or necessary to contain a concrete risk of material harm. Resolve technical gaps independently within scope and continue unaffected work. Ask only for missing decisions, permission or access when needed.

For example, an agent asked to fix duplicate checkout charges can prepare and test a local fix. If it discovers earlier duplicate charges, it should report them. Issuing refunds or deploying the fix requires authorization covering those actions.

Distinguish a failed check from an unavailable one. Use equivalent evidence when the requirement permits it. Disclose missing optional checks. Resume automatically once critical conditions are met and authorization still applies. [D004 review · Option C accepted](../decisions/D004.md)

Under [D018](../decisions/D018.md), check what the request requires before substituting a capability. A request to use TDD as a practice can use shared guidance. A named implementation or mandatory reviewer must be available for the dependent step. Disclose missing requirements and continue independent work.

### 5. Tiered review

| Mode | Review expectation |
| --- | --- |
| Lightweight | Inspect the diff and verify affected behavior. |
| Standard | Perform structured self-review. Seek independent review when it would help. |
| Deep | Prefer independent review. If unavailable, perform structured self-review and disclose the gap. |

For structured self-review, recheck assumptions and acceptance criteria against the diff, look for counterexamples and failure paths, and report which checks support the findings. Identify who performed the review accurately.

An explicit project requirement for independent review applies in every mode. If no independent reviewer is available, continue authorized work and report the requirement as outstanding. Self-review cannot satisfy that requirement. Distinguish what was implemented, what was verified and whether all applicable release requirements are met.

**Review independence comes from independent judgment. Reviewer diversity strengthens that judgment. Evidence determines whether findings stand.** A separate reviewer using the same model qualifies for the default Deep-mode preference when it starts with fresh context, examines the requirements and change, and reaches its own evidence-backed verdict. Disclose the shared model and potential common blind spots. Self-review remains distinct. Stricter project requirements still apply. Verify disputed findings against the requirements and evidence. [D005 review · Option C accepted](../decisions/D005.md)

## D015 · Regression evidence

**Test the behavior that matters, verify the change with the strongest applicable evidence, and make every remaining coverage gap explicit.** Prefer an automated regression test that detects the actual defect. When automation is genuinely infeasible, a repeatable before-and-after check may verify the observed behavior of an authorized, reversible fix. Report missing regression protection separately. Mandatory checks and D004 safety conditions still apply.

Product Engineering must never manufacture a passing test merely to satisfy a workflow requirement. Record the baseline, conditions, fresh result and unresolved uncertainty. For intermittent symptoms, give failures and attempts on each revision. [D015 decision](../decisions/D015.md)

See [pilot checks](../engineering/evaluation.md) for examples of how to evaluate these rules.
