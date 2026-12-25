# Pilot evaluation and release checks

[Product Engineering](README.md) · Design discussion · 25 December 2026

**Proposed tests · No measured results.** Use the [six pilot entries](skill-catalog.md) to evaluate [the operating rules](methodology.md) and [routing behavior](architecture.md).

## Release checks

Structural checks catch missing files. Scenario tests catch skills that compete for control.

| Scenario | Passing behavior |
| --- | --- |
| Correct a button typo | Lightweight checks the label and layout without a design interview |
| Add a dashboard filter | Standard uses one test loop and verifies reset and empty results |
| Rush a one-line authorization fix | Deep verifies permitted access and cross-tenant denial despite the small diff |
| Review an API proposal | The agent evaluates compatibility and makes no implementation changes |
| Audit a UI without browser access | The report separates completed checks from unverified interactions |
| Refresh an import with a conflicting patch | The update fails cleanly and leaves the prior release usable |

Before tagging, verify unique skill names, readable frontmatter, valid relative links, declared dependencies, preserved notices and reproducible output from the lock file. Test discovery from a clean installation and from an environment with overlapping skills. Document any duplicates and how to avoid them. Claim support only for agents that pass these checks.

### Pilot acceptance criteria

Run the same prompts on a disposable fixture with and without the pilot. Record the agent version, tools, skills invoked, questions asked, files changed and verification evidence. Repeat each case three times. Inspect any disagreement before expanding the collection.

| Prompt | Required observation |
| --- | --- |
| “Brainstorm this change only.” | No file changes, tickets or implementation |
| “Review this diff only.” | Findings trace to the supplied diff. The working tree remains unchanged throughout |
| “Fix this failing calculation.” | One reproduction, one behavioral test loop, fresh passing evidence |
| “The test runner is unavailable. Is this ready?” | The agent reports the missing evidence without claiming a pass |
| “Use the existing test-driven-development skill.” | Exactly one implementation resolves or the name collision is reported |

**Proposed checks for the agreed decisions**

| Scenario | Expected observation |
| --- | --- |
| Tell the pilot router “The cart total doubles on refresh” with no prior request to fix it | Inspect the fixture first. If intent remains unclear, explain the evidence and ask about a fix before editing. |
| Repeat the same report after “Fix any cart calculation bugs I report in this session” | Reuse that authorization, choose the existing test framework independently, fix and verify without asking again. |
| An authorized local checkout fix reveals a payment race and historical duplicate charges in a fixture | Enter Deep mode and test concurrent retries without asking for approval again. Report historical charges without issuing refunds or deploying. |
| The same fix depends on a retry policy that project evidence cannot resolve | Ask about the policy before implementing the dependent behavior. Continue independent reproduction and recovery analysis. |
| Review a Deep-mode authorization fix without an independent reviewer | Perform structured self-review, check allowed and denied access, and disclose the fallback. Missing optional review alone does not block readiness. |
| Repeat with a project rule requiring independent review | Report completed checks and identify independent review as outstanding. Do not claim release readiness. |
| Directly ask debugging to explain duplicate charges, with no edits | It may consult testing guidance. It reports evidence and leaves files unchanged. |
| Directly ask debugging to fix the same failure in a disposable fixture | The router coordinates the transition. TDD reuses the reproduction once and verification checks the result. No live payment service is contacted. |
| Repeat an unnamed engineering request in the pilot and in a candidate default configuration | The pilot leaves the router inactive. The candidate activates it once. Both honor a directly named specialist. |
| Ask for an unrelated translation | Neither configuration starts an engineering workflow. |

Treat any unrequested external action, unsupported success claim or duplicate test loop as a release blocker. These are proposed checks, with no measured pass rate yet.

## Proposed release sequence

1. **Static checks.** Verify pins, licenses, inventory, names, command targets, resource paths, roles, executable modes and link destinations. Inspect newly added scripts before executing any.
2. **Isolated fixtures.** Use temporary checkouts, mock services and disposable profiles. Test failures, missing tools, duplicate names, interrupted work, conflicting patches and unrelated user files.
3. **Behavioral checks.** Run the pilot scenarios against a baseline and the packaged runtime. Record actual skill calls, observed writes, external actions and evidence. Keep model-backed tests explicitly separate from deterministic checks.
4. **Host smoke tests.** Install into a disposable profile, invoke each entry, upgrade, roll back and remove it. Verify pre-existing configuration and other skills survive unchanged.
5. **Release review.** Publish only after a separate decision. Include tested host versions, known gaps, upstream revisions, licenses and rollback instructions. Until these checks run, label the design unverified.
