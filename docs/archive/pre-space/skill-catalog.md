# Skill catalog

[Product Engineering](README.md) · Design discussion · 25 December 2026

## Pilot

**Proposed Codex pilot.** Start with six discoverable entries. Only an explicit router request starts the full pilot workflow. A directly invoked specialist may use the router to coordinate a transition already covered by the request. Each specialist must also work when the user asks for just that deliverable.

| Entry | Responsibility | Boundary |
| --- | --- | --- |
| `product-engineering` | Read project conventions, identify scope, choose a mode and call relevant specialists | No global hooks or automatic publication |
| `domain-modeling` | Clarify terms and identify consequential ambiguity | No unsolicited glossary edits |
| `test-driven-development` | Own the only test-first loop | Test observable behavior |
| `systematic-debugging` | Reproduce and isolate a failure | Hand the reproduction to the existing test loop |
| `code-review-and-quality` | Check requirements, standards and quality | Findings only for a review request |
| `verification-before-completion` | Match claims to fresh evidence | Name missing checks explicitly |

For this pilot the router can outline a short plan and execute directly. Postpone a separate planning and execution package until its cross-folder scripts are resolved. Browser and API examples in [evaluation](evaluation.md) are evaluation targets for later expansion.

## Expansion candidates

Use the [comparison matrix](upstream-comparison.md) for the proposed source and adaptation strategy in each discipline. The [inventory](upstream-inventory.md) records the status of each upstream candidate and its companion files. Multiple sources for a discipline can contribute to one local skill.

Before adding a specialist, identify the decision it owns, the evidence it consumes, where it stops and what happens when its tools are missing. Check for overlap with the six pilot roles.
