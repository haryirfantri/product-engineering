# Decision Log

> **Historical context.** [D006 revision 3](D006.md) supersedes earlier instructions about where to maintain decisions on adoption. Status statements below reflect the original design discussion.

## Amendment of 25 December 2026

[**D006 revision 3 · Repository authority**](D006.md) moves accepted design and rationale into version control when this migration merges. Release summaries, artifact identity and evidence retain their distinct roles. The earlier table and revision history follow intact.

Until merge, follow the prior [Option C authority rule](D006-history.md). On adoption, apply [D006-2026-12-25-03](D006.md) to the accepted log and linked analyses on main. See the amendment lineage there for the earlier same-day revisions.

## Original Space record (historical)

[Product Engineering](../archive/space-overview.md) / [Discussion](../discussions/README.md) · Design discussion · 25 December 2026

All nineteen decisions were accepted on 25 December 2026. D001–D005 and D008–D010 govern agent behavior. D006 governs documentation and D007 governs design decisions. D011 governs upstream ownership. D012 governs portable packaging and model and harness independence. D013 governs workflow compatibility. D014 sets the validation order. D015 governs regression evidence. D016 governs skill selection. D017 governs evaluation disagreements. D018 governs standalone capabilities and specialist dependencies. D019 separates evaluation outcomes, workflow compatibility and release readiness. [P001](../planning/P001.md) sets the accepted pilot scope. No pilot trials have run.

| ID | Decision | Alternatives considered | Reason and consequence |
| --- | --- | --- | --- |
| D001 | [Hybrid activation](../design/architecture.md) | Always explicit or automatic from day one | Start explicitly and preserve direct access. Apply the [D001 activation criteria](D001.md#section-15) per configuration. Require conforming behavior, reduced routing effort and bounded overhead against native and explicit routing. |
| D002 | [Hybrid orchestration](../design/architecture.md) | Centralize all calls or let specialists control every transition | Apply [shared rules](D002.md) in place. Call the router explicitly when coordination requires it. Invoking a skill grants expertise, never additional authority. |
| D003 | [Contextual judgment](../design/methodology.md) | Ask immediately or assume every report requests a fix | Investigate first. Apply [contextual continuity](D003.md) to the same unresolved outcome within existing authorization. Preserve the user’s intended outcome across the conversation. Reassess authorization when the scope changes. |
| D004 | [Risk-based autonomy](../design/methodology.md) | Require approval at every risk increase or proceed through all consequences | [Evidence-driven autonomy](D004.md). Authorization determines what the agent may do. Risk determines the rigor required. Evidence determines when the agent is ready to proceed. |
| D005 | [Tiered review](../design/methodology.md) | Require independent review for every Deep task or always accept self-review | [Contextual independence](D005.md) permits fresh, separate same-model assessment with disclosed limitations. Self-review remains distinct. Stricter project rules apply. |
| D006 | [Modular documentation and authority](D006-history.md) (prior rule, see [revision 3](D006.md)) | Keep one proposal or split only research from design | Space governs accepted design. Git records the rules for each release. Inspect the exact artifact for shipped instructions and scoped evidence for behavior. Keep the 14 Markdown files and the original proposal as historical snapshots. |
| D007 | [Upstream-informed design and independent assessment](../discussions/README.md) | Follow one repository, combine by majority or design from scratch | Examine all three pinned sources, weigh alternatives against project objectives, explain the synthesis and define tests. Review D001–D005 individually before handoffs. |
| D008 | [Selective revalidation](D008.md) | Always reproduce or trust the previous summary | A reliable, documented failure counts as the failing TDD step when the exact test, relevant code including local edits, inputs and environment demonstrably match. Otherwise run the smallest sufficient safe check. Verify the current result before claiming success. |
| D009 | [Adaptive persistence](D009.md) | Save only on request or maintain a dedicated store for every workflow | Update authorized records at milestones and provide portable handoffs when needed. Leave storage to existing systems. |
| D010 | [Shared handoff with direct invocation](D010.md) | Dedicated skill only or implicit capability only | One template serves direct requests and authorized milestones through the six pilot entries. No seventh entry. |
| D011 | [Selective ownership](D011.md) | Import entire workflows or rewrite everything | Classify each file as adopt, adapt, reimplement or exclude. Product Engineering always retains local ownership of routing, authorization, risk assessment, evidence requirements, the verification workflow, handoff rules and specialist composition. |
| D012 | [Self-contained skill packages](D012.md) | Require a shared runtime directory or maintain copies by hand | Generate independent packages from one source and declared dependencies. Isolate harness integration in adapters. No model or harness is mandatory. |
| D013 | [Evidence-backed capability compatibility](D013.md) | Support by harness name or runtime detection alone | Verify workflows per configuration and recheck current permissions and capabilities. No engineering specialist should require a particular model, model provider or harness unless its explicit purpose is integration with that specific technology. |
| D014 | [Staged multi-ecosystem expansion](D014.md) | Focus on Claude alone or prioritize Antigravity first | Codex baseline, then Claude Code, then Antigravity. These are intended working environments. Verify each workflow under D013. |
| D015 | [Evidence-based verification](D015.md) | Always require automation or accept convenient manual checks | Use repeatable alternatives when automation is genuinely infeasible. Distinguish observed behavior from lasting protection. Product Engineering must never manufacture a passing test merely to satisfy a workflow requirement. |
| D016 | [Contextual resolution](D016.md) | Always prefer Product Engineering or always require a qualified name | Honor an explicit source or an applicable selection already made for the task. Resolve internal calls through the local catalog. For a direct short name, use a unique match or ask once if ambiguity remains. Never substitute an unavailable selection silently. |
| D017 | [Evidence-based behavioral consistency](D017.md) | Accept a majority or require identical execution | Define coverage by claim and configuration before testing. Require three valid conforming runs per required behavioral scenario and passing deterministic checks on the applicable artifact. Allow equivalent approaches, retain genuine failures and block release for critical violations. |
| D018 | [Capability requirements and specialist dependencies](D018.md) | Require the full collection, bundle every specialist or leave fallback to the agent | Option C. Share canonical rules so a specialist can complete authorized work independently when it can meet the evidence requirements. Preserve explicit selections and mandatory roles. |
| D019 | [Evaluation outcomes and compatibility status](D019.md) | Treat misses as Blocked or Untested, or add only a fifth status | Option D. Grade each attempt, publish compatibility per workflow and configuration, and assess candidate release separately. Unverified preserves evidence of incomplete or inconsistent behavior. |

## Maintaining the record

When a decision changes, record what supersedes it and why. Update the relevant design text, close the [open question](../discussions/open-questions.md) and add [evaluation cases](../engineering/evaluation.md) for observable behavior.

## Revision history

- **25 December 2026 · Planning milestone · [P008](../planning/P008.md) accepted.** Option C pairs the frozen Codex candidate with an untouched control in isolated sessions. Start with one pair each for DBG-01 through DBG-05 to check replay and reset before expanding to the full matrix. Report common outcomes separately from candidate requirements. M5 evidence, P005 calibration and an authorized budget are required before trials. No trials have run.

- **25 December 2026 · Planning milestone · [P007](../planning/P007.md) accepted.** Option C preserves repository history and starts with one reviewed six-file M0 baseline. After merge, create or reuse one issue for M1 evaluation and one for M2 packaging. Keep M3–M6 in the roadmap. M0 also requires the control environment and recovery plan. GitHub execution is separate.

- **25 December 2026 · Planning milestone · [P006 import list](../planning/P006.md#section-12) accepted.** Option C selects one Superpowers debugging reference for M3 and two Matt Pocock domain references for M4. Preserve notices and reviewed patches. Keep all six entry points local. Exclude upstream executables, hooks and manifests.

- **25 December 2026 · Planning milestone · [P005](../planning/P005.md) accepted.** Option C combines direct observations, deterministic assertions and human rubric review for semantic judgments. Calibrate the evaluator before relying on its grades. Preserve replayable evidence and grade history under D017 and D019.

- **25 December 2026 · Planning milestone · [P004 milestones](../planning/P004.md#section-12) accepted.** Option C. Establish M0, prepare M1 evaluation and M2 packaging in parallel, exercise debugging alone at M3, complete the other five entries at M4, integrate and rehearse recovery at M5, then run and report the M6 pilot. Early demonstrations cannot certify the final candidate.

- **25 December 2026 · Planning milestone · [P003 resource map](../planning/P003.md#section-15) accepted.** Option C declares direct requirements in catalog.json, resolves indirect files at build time and checks capabilities, consultations and required identities at runtime. Four common resources serve all six entries. Test-first requires review.

- **25 December 2026 · Planning milestone · [P002](../planning/P002.md) accepted.** Option C implements D012 with one assembly path per entry. Reuse identical entry files, modes and notices in the collection and standalone packages. Keep generated output disposable and outside version control.

- **25 December 2026 · Planning milestone · [P001](../planning/P001.md) accepted.** Option C covers the complete six-entry Codex baseline, portable packaging, lifecycle checks and a scoped evidence report. Wider harness validation and automatic activation remain deferred. D001–D019 remain in force.

- **25 December 2026 · [D017 coverage rule](D017.md#section-19) accepted.** Option C. Freeze applicable scenarios and exclusions before trials. One trace can support multiple assertions but counts as one attempt. Retest affected workflows when shared behavior changes. See the [coverage matrix](../engineering/evaluation.md#section-70).

- **25 December 2026 · [D011 verification ownership](D011.md#section-21) accepted.** Option C. Reimplement the verification workflow locally, share one canonical policy across specialists and classify upstream references individually. Preserve fresh, claim-specific evidence and disclose gaps.

- **25 December 2026 · D006 refinement accepted.** Option C assigns authority by responsibility. Trace each release to a specific amendment and preserve earlier records. Resolve policy conflicts through D007. No automatic synchronization or publication.

- **25 December 2026 · D001 refinement accepted.** Option C requires three valid conforming runs per required case and lower total routing effort than explicit invocation in each profile with no case worse. For each case and profile, compare medians with native and explicit routing separately. Allow at most one extra call across tools and specialists combined and additional time up to the greater of five seconds or 20% of each control median.

- **25 December 2026 · D019 accepted.** Option D extends D013 with Unverified and retains D017 grading and rerun rules. Critical violations block the affected candidate. A missing mandatory claim holds promotion pending.

- **25 December 2026 · D018 accepted.** Option C distinguishes required resources, capabilities, optional consultations and required identities or roles. One shared test-first loop supports both standalone and full installations.

- **25 December 2026 · D017 accepted.** Option C. Require consistency in engineering behavior, allow flexibility in execution, and investigate every meaningful disagreement. Product Engineering must never rerun an evaluation merely to obtain a passing result or discard a genuine failure to improve its reported success rate.

- **25 December 2026 · D016 accepted.** Option C. Respect explicit skill identity, resolve ambiguity from context, and preserve the user's choice throughout the workflow. Product Engineering must coexist with independently installed skill collections without silently overriding, modifying or disabling them.

- **25 December 2026 · D015 accepted.** Option C. Test the behavior that matters, verify the change with the strongest applicable evidence, and make every remaining coverage gap explicit.

- **25 December 2026 · D014 accepted.** Option C. Expand support through representative ecosystems, validate behavior across models and harnesses, and let demonstrated user needs guide long-term coverage.

- **25 December 2026 · D013 accepted.** Option C. Define engineering behavior independently of the execution environment. Adapt to available capabilities, preserve engineering standards, and claim compatibility only where evidence supports it.

- **25 December 2026 · D012 accepted.** Option C. Maintain each resource once, declare every required dependency, and distribute only what each installed component needs. Codex is the first pilot. Portability across models and harnesses is a design requirement.

- **25 December 2026 · D011 accepted.** Option C. Retain upstream value where it remains compatible. Own the behavior that defines Product Engineering.

- **25 December 2026 · D010 accepted.** Option C. Define the handoff once, make it available everywhere, and let the receiving agent resume with the minimum sufficient context.

- **25 December 2026 · D009 accepted.** Option C, adaptive persistence. Persist what future work needs, preserve where the project already keeps it, and make continuity independent of any single host.

- **25 December 2026 · D008 accepted.** Option C, selective revalidation. Preserve knowledge, revalidate assumptions, and verify outcomes freshly. Storage and retention remain open.

- **25 December 2026 · D005 amended.** Accepted option C. Review independence comes from independent judgment. Reviewer diversity strengthens that judgment. Evidence determines whether findings stand.

- **25 December 2026 · D004 amended.** Accepted option C. Pause only the action that depends on an unmet critical safety condition. Resolve gaps independently within scope and continue unaffected work. Resume automatically when the condition is satisfied and authorization still applies.

- **25 December 2026 · D003 amended.** Accepted option C. When a follow-up shows the same outcome remains unmet, continue without asking again if the original authorization still applies and the scope has not expanded. A prior completion report does not end that authorization by itself.

- **25 December 2026 · D002 amended.** Accepted option C. Specialists apply shared orchestration rules in place for routine consultations and authorized phase changes. Invoke the router explicitly when coordination requires it, such as when specialists disagree about who owns the next step. Invoking a skill grants expertise, never additional authority.

- **25 December 2026 · D001 amended.** Accepted option C. On each host, fewer user instructions at equivalent engineering quality are sufficient to justify default activation if correctness, efficiency and user control show no meaningful regression. Keep the pilot explicit until tests support that change.

- **25 December 2026 · D007 accepted.** Began the [D001 review](D001.md). Existing decisions stand unless evidence warrants an explicit amendment.

- **25 December 2026 · D006 amended.** Space Pages replace the 14 working files so discussion and edits happen alongside the design. The README now forms the project overview. The modular structure and earlier snapshots remain intact.

- **25 December 2026 · Modular documentation.** Split the proposal after D005. Preserved the source as version 3.

- **25 December 2026 · Tiered review.** Recorded Decision 5 and added scenarios for optional and mandatory independent review.

- **25 December 2026 · Risk-based autonomy.** Recorded Decision 4 and proposed checks for risk escalation, unresolved policy and actions outside scope.

- **25 December 2026 · Contextual judgment.** Recorded Decision 3 and added paired scenarios for ambiguous reports with and without prior authorization.

- **25 December 2026 · Activation and orchestration.** Recorded the explicit pilot, intended automatic activation, direct specialist access and scope limits. Added proposed checks for these decisions.

- **25 December 2026 · Infrastructure audit.** Indexed all 780 files, traced hooks and execution helpers, compared packaging and host behavior, and separated proposed release checks from source observations.

- **25 December 2026 · Inventory and comparison.** Aligned the design with Product Engineering, added the eight phases, pinned the three source snapshots and proposed the six-entry pilot.

- **Initial draft.** Selected one independent collection, selective updates and three risk-based modes.
