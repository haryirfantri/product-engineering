# Discussion

[Product Engineering](../archive/space-overview.md)

[Decision Log](../decisions/log.md) · Review accepted choices and alternatives.

[Open Questions](open-questions.md) · Find unresolved design choices.

## D007 · Upstream-informed design and independent assessment

**Accepted 25 December 2026.** Apply this method to each significant design decision. Keep the conclusion in the Decision Log and link the analysis so readers can check its basis.

1. **Frame the problem.** State the user outcome, constraints and what would count as failure.

2. **Inspect each source.** Link pinned instructions, scripts and configuration for Matt Pocock, Superpowers and Addy Osmani. Record gaps explicitly. Distinguish documented intent, enabled defaults and observed runtime behavior.

3. **Compare alternatives.** Explain strengths, assumptions, conflicts and trade-offs. Evaluate correctness, autonomy, efficiency, portability, maintainability, composability, user control and simplicity against Product Engineering’s goals.

4. **Make an independent recommendation.** Explain what to adopt, adapt, combine, omit or design locally and why. Identify rejected alternatives and evidence that would change the conclusion.

5. **Define validation.** Add observable scenarios to Evaluation. Label proposals and measured results separately. Record the final decision and update affected Pages when accepted.

## Retrospective complete

[D001](../decisions/D001.md), [D002](../decisions/D002.md), [D003](../decisions/D003.md), [D004](../decisions/D004.md) and [D005](../decisions/D005.md) are settled. [D008](../decisions/D008.md) establishes selective revalidation. [D009](../decisions/D009.md) establishes adaptive persistence. [D010](../decisions/D010.md) establishes a shared handoff with direct invocation through the six pilot entries. [D011](../decisions/D011.md) establishes selective ownership, including local ownership of verification. [D012](../decisions/D012.md) establishes self-contained skill packages and model and harness independence. [D013](../decisions/D013.md) establishes evidence-backed compatibility by workflow. [D014](../decisions/D014.md) sets the validation order to Codex, Claude Code and Antigravity. [D015](../decisions/D015.md) establishes evidence-based verification. [D016](../decisions/D016.md) establishes contextual resolution for duplicate skill names. [D017 · Evidence-based behavioral consistency](../decisions/D017.md) defines required coverage by claim and configuration, how to investigate disagreements and when to rerun evaluations. [D018 · Capability requirements and specialist dependencies](../decisions/D018.md) allows independent execution under shared rules while preserving mandatory requirements. [D019 · Evaluation outcomes and compatibility status](../decisions/D019.md) separates attempt grades, workflow support and release decisions. The [D001 activation criteria](../decisions/D001.md#section-15) define meaningful regression for each tested configuration. [D006](../decisions/D006-history.md) assigns authority for accepted design, versioned release guidance, shipped instructions and observed behavior.
