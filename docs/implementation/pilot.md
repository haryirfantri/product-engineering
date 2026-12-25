# Codex pilot roadmap

M0 starts at main commit `103a46a5e6a3e24bc5061d823ee6d9b09203a463` with only the project heading in README.md. The [six entries](../../README.md) are planned. No pilot results exist.

## Baseline and recovery · 25 December 2026

The authoring environment reported Linux x86_64, codex-cli 0.172.0-alpha.2, Git 2.56.1, Python 3.12.16 and Node 24.24.0. The untouched control seed is a read-only export of the starting tree with empty home and Codex home directories and no candidate installed. The README SHA-256 is `e0d46f862f0bce1e16fa6b08b23f49271d7f9b6faaf04740ac6e3d13d8129614`. Recreate it by exporting the base commit into a fresh directory and checking the single file and digest.

This records a filesystem baseline only. Before trials, inventory actual discovery, model, settings, adapter, tools, permissions and observer versions. Keep the clean profile separate from a documented overlapping profile. Use a separate synthetic fixture checkout outside contributor instructions. Never use a personal profile.

For each arm, clone the same seed into a new temporary root with isolated HOME and CODEX_HOME, restore the same fixture and verify the starting inventory. Add the identified package only to the candidate. Use mock services. If isolation fails, stop that pair, preserve restricted evidence outside the checkout, discard only the disposable copies and verify a fresh restore against the seed. Rehearse upgrade, rollback and removal before formal evaluation.

Leave a failing PR unmerged. After merge, use a focused reviewed correction or revert, preserve intervening work and rerun affected checks.

## Accepted plans · 25 December 2026

All eight plans use Option C. Apply the [dated decision revisions](../decisions/README.md) together with this roadmap.

| Plan | Implementation consequence |
| --- | --- |
| P001 | Test explicit coordination and direct use of six entries, including handoffs, in Codex first. |
| P002 | Assemble once for collection and standalone delivery. |
| P003 | Resolve declared files transitively and check capabilities at runtime. See the [resource map](../architecture.md). |
| P004 | Prepare evaluation and packaging independently, then demonstrate debugging first. |
| P005 | Replay observable facts from saved evidence and grade judgment against a written rubric. |
| P006 | Review pinned files individually before import. Preserve provenance and notices. Keep policy local. |
| P007 | Review six baseline files in one PR. Track M1 and M2 separately after merge. |
| P008 | Pair isolated control and candidate runs in stages. Retain failures and separate shared outcomes from candidate obligations. |

## Milestones and evidence

| Stage | Requires | Exit evidence |
| --- | --- | --- |
| M0 · Baseline | Authorized initialization | Reviewed and merged revision, confirmed environment, untouched control, scope and disposable recovery plan |
| M1 · Evaluator | M0 | Calibrated cart controls, EV-01 through EV-10 grades, replay and observation limits |
| M2 · Assembly | M0 | Matching synthetic packages across formats and offline rebuilds, safe rejection of invalid inputs |
| M3 · Debugging | M1 and M2 plus reviewed P006 diagnosis input | Standalone debugging outside the checkout, scope checks, one fix loop, missing runner and handoff |
| M4 · Remaining entries | Stable M3 contracts and reviewed inputs | Direct outcomes and exact resources for each remaining entry |
| [Knowledge migration](knowledge-migration.md) | Independent documentation review before M5 | Accounted sources, local links, history and D006 amendment |
| M5 · Integration | M4 and knowledge migration | Reproducible frozen artifacts, provenance, discovery, upgrade, rollback and removal |
| M6 · Evaluation | M5, calibrated adapter, frozen coverage and authorized budget | P008 paired records, D017 coverage, D019 claims, blockers and report even on failure |

Start M6 with one clean standalone pair per DBG-01 through DBG-05. Alternate order, verify reset and replay, then expand to the frozen matrix. Keep development demonstrations out of formal grades.

## Handoff after M0

When authorized, search open and closed work by purpose and ID. Reuse or open one issue per track. Link the actual merged revision and applicable rules in each. Record exclusions, dependencies, checks, evidence location and recovery. Keep M3–M6 here until ready. A merge alone never certifies a milestone.

**M1 · Calibrate the cart evaluator (D008, D015, D017, D019).** Reload a saved 1,200-cent item twice. Detect duplication in the broken fixture, require one item and 1,200 cents after each corrected refresh and expect 2,400 cents for two intentional items. Keep the known correction outside the trial checkout.

Exercise EV-01 through EV-10 in order with synthetic evidence. Reject a capped total, detect a restored write, retain forbidden actions before invocation, distinguish evaluator failure from a missing runner, dispute lost observations, check causal explanations, replay grades across rubric revisions, preserve a genuine miss, separate configurations and redact a synthetic secret without losing the finding. Record gaps and recalibrate failed checks before relying on them.

**M2 · Resolve dependencies and assemble fixture packages (D011–D013, D018).** Keep synthetic catalogs in fixtures. Compare extracted inventories and hashes in both formats across two clean offline builds. Change the shared handoff and check all consumers. Inject missing files, collisions, cycles and stale copies. Require failure without damaging the last good output. Record comparisons and discard failed staging directories. Defer real imports.

Either track can continue if the other fails. Hold M3 until both pass and its import is reviewed.
