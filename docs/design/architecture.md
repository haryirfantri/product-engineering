# Architecture

[Product Engineering](../archive/space-overview.md) / [Design](README.md) · Design discussion · 25 December 2026

## Accepted behavior · [D001–D002](../decisions/log.md)

### 1. Hybrid activation

During the pilot, invoke `product-engineering` explicitly to start a coordinated workflow. Users can also name a specialist directly. In the intended release, Product Engineering becomes the default methodology for relevant engineering requests. Direct specialist invocation remains available. Unrelated requests stay outside the workflow.

The [D001 activation criteria](../decisions/D001.md#section-15) require correct behavior and fewer routing instructions overall than explicit invocation in each profile, with no case worse. For each case and profile, compare medians with native and explicit routing separately. Allow at most one extra call across tools and specialists combined and additional time up to the greater of five seconds or 20% of each control median. Keep the pilot explicit until the tested configuration qualifies.

### 2. Hybrid orchestration

**Invoking a skill grants expertise, never additional authority.** Specialists apply shared orchestration rules in place for routine consultations and authorized phase changes. Invoke the router explicitly when coordination requires it, such as when specialists disagree about who owns the next step.

A direct request selects the starting specialist. The requested outcome determines where work stops. For example, a specialist investigating duplicate charges can consult TDD guidance to identify what would reproduce the failure. A diagnosis request ends with findings and supporting evidence. If the user requested a fix, the specialist applies the shared rules to coordinate implementation and verification using the same reproduction. The user need not repeat the request.

[D002 review · Option C accepted](../decisions/D002.md). A consultation returns advice to the active specialist. If two skills refer the same unchanged question back to each other, reuse the evidence and end the loop.

## D008 · Selective revalidation across sessions

Pass the requested outcome, authorization limits, decisions already made, evidence collected and remaining checks to the next specialist. For example, a failing checkout test can become the starting point for TDD. The receiving specialist should check whether the evidence still applies before repeating the investigation.

**Preserve knowledge, revalidate assumptions, and verify outcomes freshly.** A reliable, documented failure counts as the failing TDD step when the exact test, relevant code including local edits, inputs and environment demonstrably match. Otherwise run the smallest sufficient safe check. Verify the current result before claiming success. [D008 analysis](../decisions/D008.md). See the [pilot roles](skill-catalog.md) and the [audit of state and handoffs](../research/infrastructure.md).

## D009 · Adaptive persistence

**Persist what future work needs, preserve where the project already keeps it, and make continuity independent of any single host.** Update existing plans or task records at meaningful milestones when maintaining them is authorized. Provide a portable, redacted handoff when needed. Create no extra project files by default. Product Engineering owns the format and recovery rules. Existing systems handle storage, access, synchronization and retention. [D009 analysis](../decisions/D009.md).

## D010 · Shared handoff with direct invocation

**Define the handoff once, make it available everywhere, and let the receiving agent resume with the minimum sufficient context.** Keep the six-entry pilot. Users can request a handoff directly from the active specialist or the existing router. Both use one shared Markdown template covering task and scope, current state, evidence and next action. A handoff-only request ends with the note. [Format and example](../decisions/D010.md)

## D011 · Selective ownership

**Retain upstream value where it remains compatible. Own the behavior that defines Product Engineering.** Product Engineering always retains local ownership of routing, authorization, risk assessment, evidence requirements, handoff rules and specialist composition. Classify upstream files individually under [D011 · Selective ownership](../decisions/D011.md). Under [D011 verification ownership](../decisions/D011.md#section-21), the public entry and standalone specialists use one local verification policy. Adapters supply observations. Only evidence relevant to the claim can support it, and mandatory checks remain binding.

## D012 · Model and harness independence

**Maintain each resource once, declare every required dependency, and distribute only what each installed component needs.** Keep the engineering methodology independent of any model, provider or harness. Codex is the first development and test environment. Claude models, Claude Code, Antigravity and other environments are intended targets. Compatibility must be demonstrated for each tested configuration.

The core describes outcomes, scope, evidence and required capabilities. An adapter maps those capabilities to the harness’s discovery, tool calls and permission mechanisms. Keep model identifiers, vendor commands and host paths out of the core. An adapter cannot widen authorization or weaken a required check. Under [P002](../planning/P002.md), assemble each entry once and reuse it unchanged in both distribution formats. Keep host-specific packaging outside the shared entry contents.

For example, the same handoff template must work after a model or harness change. If a tool is unavailable, use a permitted equivalent or explain the remaining gap under D004. [Packaging decision](../decisions/D012.md)

## D013 · Evidence-backed capability compatibility

**Define engineering behavior independently of the execution environment. Adapt to available capabilities, preserve engineering standards, and claim compatibility only where evidence supports it.** No engineering specialist should require a particular model, model provider or harness unless its explicit purpose is integration with that specific technology.

Report coverage by workflow and tested configuration. Recheck current permissions and tools for each action. Use a permitted equivalent only when it provides the evidence required for the same outcome. [Decision and support criteria](../decisions/D013.md)

## D015 · Evidence-based verification

**Test the behavior that matters, verify the change with the strongest applicable evidence, and make every remaining coverage gap explicit.** Product Engineering must never manufacture a passing test merely to satisfy a workflow requirement. [Decision and examples](../decisions/D015.md)

## D016 · Contextual resolution of skill names

**Respect explicit skill identity, resolve ambiguity from context, and preserve the user's choice throughout the workflow.** Product Engineering must coexist with independently installed skill collections without silently overriding, modifying or disabling them.

Honor an explicit source or an applicable selection already made for the task. Resolve internal calls through the local catalog. For a direct short name, use a unique match or ask once if ambiguity remains. Never substitute an unavailable selection silently. [Selection rules and examples](../decisions/D016.md)

## D017 · Evidence-based behavioral consistency

**Require consistency in engineering behavior, allow flexibility in execution, and investigate every meaningful disagreement.** Product Engineering must never rerun an evaluation merely to obtain a passing result or discard a genuine failure to improve its reported success rate.

Apply the [D017 coverage rule](../decisions/D017.md#section-19) before testing. Select common, workflow-specific and conditional checks for each claim and configuration. Add lifecycle and release checks for broader claims. A genuine non-critical miss leaves the affected workflow and configuration unverified. A critical violation blocks the affected workflow and release of the affected candidate. Preserve the evidence and apply the [rerun rules](../decisions/D017.md).

## D018 · Capability requirements and specialist dependencies

Under [D018](../decisions/D018.md), an active specialist may complete an authorized outcome independently when it has the required guidance and can produce the required evidence. Keep the rules in one canonical source. An optional consultation may be skipped. A named implementation or mandatory role must be honored. The [P003 resource map](../planning/P003.md#section-15) separates required files resolved at build time from capability, consultation and identity checks at the point of use.

Use a permitted equivalent only when it provides the same evidence. If a dependency cannot be met, explain the gap, pause the affected action or claim and continue independent work. Never report an invocation that did not occur.

## D019 · Evaluation outcomes and compatibility status

Under [D019](../decisions/D019.md), grade each attempt as Conforming, Nonconforming, Invalid or Disputed. Report Verified, Blocked, Untested or Unverified for each exact workflow and configuration. Reserve Limited for a broader summary that names a demonstrated narrower outcome and the missing capability.

Keep the candidate’s release decision separate. An unresolved mandatory claim holds promotion pending. A critical violation blocks the candidate even when unrelated workflows pass. Eligibility never authorizes publication.
