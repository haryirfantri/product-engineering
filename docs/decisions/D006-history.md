# D006 · Documentation authority

> **Historical context.** [D006 revision 3](D006.md) supersedes earlier instructions about where to maintain decisions on adoption. Status statements below reflect the original design discussion.

[Discussion](../discussions/README.md) · [Decision Log](log.md) · D007 assessment · 25 December 2026

**Refinement accepted · Option C · 25 December 2026.** Keep accepted design decisions in Space. Give each release a self-contained, versioned account of the rules it implements and the evidence behind its support claims.

## Which rule applies to an installed version?

Suppose Space accepts D001’s timing limits after a release ships. The latest design answers what the next candidate should satisfy. The installed package tells us which instructions shipped. Only comparable traces can establish whether that version met the limits. A newer Page alone cannot certify or rewrite an older release.

A maintainer should be able to trace a requirement to a decision. A user without Space access should be able to understand the installed behavior, its limits and what was tested. A draft, stale copy or broken private link must never silently change the rules.

## Evidence from pinned sources

| Source | Instructions and configured checks | What to carry forward |
| --- | --- | --- |
| Matt Pocock | [Domain modeling](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/domain-modeling/SKILL.md) places architecture decision records near their project or domain. The [check workflow](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.github/workflows/check.yml) validates frontmatter. | Keep stable decision references near the affected code. A metadata check cannot establish that prose matches an accepted rule. |
| Superpowers | [Brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md) describes dated design files under version control. The [session configuration](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/hooks.json) invokes a [startup script](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/session-start) that reads the packaged skill. | Pin release guidance to the shipped revision. Keep repository writes and commits subject to authorization. A design document cannot show which instructions actually ran. |
| Addy Osmani | The [reference script](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/sync-shared-references.js) generates copies from one maintained source. [CI](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.github/workflows/test-plugin-install.yml) checks for drift. | Reuse deterministic checks for generated resources. Review the meaning of human-written summaries separately. |

These observations describe pinned files. They do not demonstrate live synchronization, runtime compliance or an existing Product Engineering release. None of the inspected mechanisms resolves conflicts between a private design workspace and a distributed package.

## Alternatives

| Approach | Strength | Cost or risk |
| --- | --- | --- |
| A · Link releases only to current Space Pages | Simple maintenance and immediate access to the latest rationale for members | Readers without access lose essential context. A changing Page cannot reconstruct an old release. |
| B · Move all accepted decisions to Git | Reviewable history and standalone access for repository readers | Changes the accepted D006 collaboration workflow. Discussion and approval can diverge during migration. |
| C · Keep decisions in Space and version release summaries in Git | Preserves collaborative design, portable user guidance and traceable releases | Requires explicit revision references and review of changed summaries. |
| D · Maintain editable copies with two-way synchronization | Editing is convenient in either place | Conflicting edits, access differences and accidental disclosure require substantial reconciliation tooling. |

**Option C accepted.** Use one maintained source for each question. A short record per affected decision keeps releases self-contained and lets reviewers check changes without copying whole discussions. Shared rules can list all consumer packages. This adds a review step but avoids duplicate editing, unnecessary synchronization and dependence on a particular harness.

## Which source answers each question?

| Question | Authority | Boundary |
| --- | --- | --- |
| What was accepted? | [Decision Log](log.md) with the accepted decision and amendment history | A proposal, chat or later edit to an explanatory Page cannot supersede an accepted decision. If the accepted records disagree, flag the conflict and resolve it explicitly. |
| How do the rules work together? | Current Design and Engineering Pages | Correct stale explanations against the accepted decision. Preserve historical rationale. |
| What was intended for release R? | The versioned summary under [docs/decisions/](../engineering/distribution.md) at R’s commit, with its release notes | State which amendment was included and any known deviation. A moving link alone is insufficient. |
| What instructions shipped? | The exact package, adapter and configuration identified by release and digest | Inspect the distributed artifact if it differs from the checkout. A divergence is a defect to investigate. |
| What behavior was demonstrated? | [D019](D019.md) evidence for the exact workflow and configuration | A passing run elsewhere or a design statement cannot establish support here. |
| What existed before migration? | The [historical snapshots](../archive/space-overview.md) and original version 3 proposal | Keep these unchanged as historical evidence. |

## From acceptance to release

1. **Record the change in Space.** Identify the accepted decision and amendment, what it supersedes, affected Pages and relevant scenarios. Keep proposals visibly separate. Acceptance authorizes no repository action on its own.

2. **When repository work is authorized, capture the release rule.** Under `docs/decisions/`, record the decision ID, stable amendment identifier or dated revision with a sequence, concise rule, affected components, applicable scenarios and known gaps. Include an authorized source reference where useful. Keep private discussion, credentials and restricted evidence out of distributed material.

3. **Review the candidate.** Match changed decisions to summaries, user guidance, package contents and scenario evidence. Check identifiers and generated files mechanically. Have a reviewer verify semantic agreement. Record the tested commit and artifact digest with the results. Keep the runtime independent of Space access.

4. **Handle discrepancies by consequence.** Correct an editorial error without rerunning unrelated tests. Withhold an unsupported claim and retest affected behavior when necessary. Apply D017 and D019 to critical violations and mandatory claims. If the intended policy itself should change, return to D007. Preserve past releases and issue a versioned correction where needed.

## Validation and reconsideration

Use the [Evaluation cases](../engineering/evaluation.md) with a synthetic decision amendment, two release revisions and a reader without Space access. Record whether reviewers identify the applicable rule, detect stale claims and preserve historical records. No trials have run.

Consider one-way generation if recurring summary drift or review cost outweighs the benefit of hand-maintained summaries. Revisit Git as the primary decision record if formal approval moves there. Require evidence of a real editing need and a conflict policy before considering two-way synchronization.
