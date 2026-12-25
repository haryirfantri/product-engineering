# Decision log

[Product Engineering](README.md) · Design discussion · 25 December 2026

All six decisions were accepted on 25 December 2026. D001–D005 govern agent behavior. D006 governs documentation. The pilot remains a proposal.

| ID | Decision | Alternatives considered | Reason and consequence |
| --- | --- | --- | --- |
| D001 | [Hybrid activation](architecture.md) | Always explicit or automatic from day one | Start explicitly to measure routing. Make relevant engineering work automatic once proven and retain direct specialist access. |
| D002 | [Hybrid orchestration](architecture.md) | Centralize all calls or let specialists control every transition | Specialists can consult one another freely within scope. The router coordinates phases so handoffs preserve authorization. |
| D003 | [Contextual judgment](methodology.md) | Ask immediately or assume every report requests a fix | Investigate first. Resolve routine details independently and ask before editing only if the intended outcome remains unclear. |
| D004 | [Risk-based autonomy](methodology.md) | Require approval at every risk increase or proceed through all consequences | Deep mode increases rigor. Pause only affected work for unresolved decisions or actions beyond scope. |
| D005 | [Tiered review](methodology.md) | Require independent review for every Deep task or always accept self-review | Prefer independent review in Deep mode. Disclose structured self-review when necessary. Explicit project requirements still apply. |
| D006 | [Modular documentation](README.md) | Keep one proposal or split only research from design | Maintain 14 linked files in a dedicated Space. Keep the original intact for historical comparison. |

## Maintaining the record

When a decision changes, record what supersedes it and why. Update the relevant design text, close the [open question](open-questions.md) and add [evaluation cases](evaluation.md) for observable behavior.

## Revision history

- **25 December 2026 · Modular documentation.** Split the proposal after D005. Preserved the source as version 3.

- **25 December 2026 · Tiered review.** Recorded Decision 5 and added scenarios for optional and mandatory independent review.
- **25 December 2026 · Risk-based autonomy.** Recorded Decision 4 and proposed checks for risk escalation, unresolved policy and actions outside scope.
- **25 December 2026 · Contextual judgment.** Recorded Decision 3 and added paired scenarios for ambiguous reports with and without prior authorization.
- **25 December 2026 · Activation and orchestration.** Recorded the explicit pilot, intended automatic activation, direct specialist access and scope limits. Added proposed checks for these decisions.
- **25 December 2026 · Infrastructure audit.** Indexed all 780 files, traced hooks and execution helpers, compared packaging and host behavior, and separated proposed release checks from source observations.
- **25 December 2026 · Inventory and comparison.** Aligned the design with Product Engineering, added the eight phases, pinned the three source snapshots and proposed the six-entry pilot.
- **Initial draft.** Selected one independent collection, selective updates and three risk-based modes.
