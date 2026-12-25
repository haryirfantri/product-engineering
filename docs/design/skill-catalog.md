# Skill Catalog

[Product Engineering](../archive/space-overview.md) / [Design](README.md) · Design discussion · 25 December 2026

## Pilot

**Accepted Codex pilot scope · [P001](../planning/P001.md).** Start with six discoverable entries. Only an explicit router request starts the full pilot workflow. A directly invoked specialist may use the router to coordinate a transition already covered by the request. Each specialist must also work when the user asks for just that deliverable.

| Entry | Responsibility | Boundary |
| --- | --- | --- |
| `product-engineering` | Read project conventions, identify scope, choose a mode and call relevant specialists | No global hooks or automatic publication |
| `domain-modeling` | Clarify terms and identify consequential ambiguity | No unsolicited glossary edits |
| `test-driven-development` | Own the shared rules for the single test-first loop | Test observable behavior |
| `systematic-debugging` | Reproduce and isolate a failure | For an authorized fix, reuse the reproduction in one shared test-first loop |
| `code-review-and-quality` | Check requirements, standards and quality | Findings only for a review request |
| `verification-before-completion` | Apply the shared, locally owned verification policy | Match each claim to fresh evidence and disclose gaps |

Under the [P006 import list](../planning/P006.md#section-12), keep all six public SKILL.md files local. Debugging receives diagnosis.md. Domain modeling receives terminology.md and glossary-format.md. These three adapted references are private. No other upstream runtime files are selected for this batch.

The [P003 resource map](../planning/P003.md#section-15) gives all six entries scope, orchestration, handoff and verification guidance. The router, TDD and debugging also require test-first, which includes review. Code review requires review directly. These are resource dependencies. They never trigger another specialist automatically.

Under [D011 verification ownership](../decisions/D011.md#section-21), standalone specialists can apply the same rules directly. Do not claim an invocation that never occurred or start a second test loop.

Under [D018](../decisions/D018.md), debugging alone can apply the shared TDD rules and verify an authorized fix. A diagnosis ends with findings. A request for a specific missing TDD implementation pauses the dependent work. Using the shared rules does not count as invoking that implementation.

[D016 · Contextual resolution](../decisions/D016.md). Identify each entry by collection and skill name. Honor an explicit source or an applicable selection already made for the task. Resolve internal calls through the local catalog. For a direct short name, use a unique match or ask once if ambiguity remains. Never substitute an unavailable selection silently. Installation order does not establish user intent.

For this pilot the router can outline a short plan and execute directly. Postpone a separate planning and execution package until its cross-folder scripts are resolved. Browser and API examples in [evaluation](../engineering/evaluation.md) are evaluation targets for later expansion.

## Expansion candidates

Use the [comparison matrix](../research/comparison.md) for the proposed source and adaptation strategy in each discipline. The [inventory](../research/skills.md) records the status of each upstream candidate and its companion files. Multiple sources for a discipline can contribute to one local skill.

Before adding a specialist, identify the decision it owns, the evidence it consumes, where it stops and what happens when its tools are missing. Check for overlap with the six pilot roles.

[D010 · Shared handoff](../decisions/D010.md). Keep the six-entry pilot. Users can request a handoff directly from the active specialist or the existing router. Both use one shared Markdown template covering task and scope, current state, evidence and next action. A handoff-only request ends with the note. A separate handoff skill is outside this pilot.
