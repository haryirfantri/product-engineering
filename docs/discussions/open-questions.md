# Open Questions

> **Historical context.** [D006 revision 3](../decisions/D006.md) supersedes earlier instructions about where to maintain decisions on adoption. Status statements below reflect the original design discussion.

[Product Engineering](../archive/space-overview.md) / [Discussion](README.md) · Design discussion · 25 December 2026

## Settled · D011 verification ownership

[D011 verification ownership](../decisions/D011.md#section-21) accepts Option C. Product Engineering maintains one verification policy for direct and standalone use. Upstream references remain subject to file-level review.

## Settled · D006 documentation authority

[D006 revision 3](../decisions/D006.md) replaces the [earlier Option C](../decisions/D006-history.md) on merge. Follow accepted decisions for design and the applicable revision for a release. Escalate conflicting accepted requirements through D007. A newer edit alone cannot supersede an accepted rule.

## Settled · D001 meaningful regression

The [D001 activation criteria](../decisions/D001.md#section-15) define the required behavior, user effort and overhead limits. The thresholds are accepted. Automatic activation still awaits host-specific evidence.

## Settled · D019 evaluation outcomes

[D019](../decisions/D019.md) accepts Option D. A genuine non-critical miss leaves the affected workflow Unverified. A critical violation blocks the workflow and candidate release. Keep current evidence separate from prior configurations.

## Settled · D018 standalone specialists

[D018](../decisions/D018.md) accepts Option C. Debugging can complete an authorized fix using shared rules when it can meet the evidence requirements. An unavailable required specialist or role still blocks the dependent step. Standalone behavior awaits evaluation.

## Settled · D017 evaluation disagreements

[D017 · Evidence-based behavioral consistency](../decisions/D017.md) requires three valid conforming runs per required behavioral scenario in each configuration. The accepted [coverage matrix](../engineering/evaluation.md#section-70) determines applicability before trials. Equivalent approaches are acceptable.

### Example · Right patch, wrong specialist

Three runs produce a working patch. One silently substitutes a different testing skill despite an explicit choice. The affected workflow remains unverified because that run violated D016.

Preserve the failure and investigate its cause. After a documented correction, run a fresh three-run set for affected scenarios.

## Validation order settled

[D014](../decisions/D014.md) sets Codex first, then Claude Code, then Antigravity. Compatibility remains untested.

## Remaining question for the pilot

| Area | Question | Why it matters |
| --- | --- | --- |
| Pilot scope | After testing the six-entry baseline, does any entry duplicate another? | [P001](../planning/P001.md) accepts the six-entry Codex scope under D010. Redundancy remains untested. Revisit only with evaluation evidence. |

See the [decision log](../decisions/log.md) before reopening settled questions. Implementation, installation and publication remain outside this design discussion.
