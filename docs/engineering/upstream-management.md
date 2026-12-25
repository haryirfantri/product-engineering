# Upstream Management

[Product Engineering](../archive/space-overview.md) / [Engineering](README.md) · Design discussion · 25 December 2026

Use the [pinned sources](../research/comparison.md) and [file index](../research/file-index.md) to identify imported files. The inventory is broader than the set distributed to users.

## D011 · Selective ownership

**Retain upstream value where it remains compatible. Own the behavior that defines Product Engineering.** Product Engineering always retains local ownership of routing, authorization, risk assessment, evidence requirements, handoff rules and specialist composition. [Decision and examples](../decisions/D011.md)

Adopt compatible files unchanged. Adapt narrow integration differences with separate patches. Reimplement locally owned behavior and merged workflows. Exclude unneeded files from distribution. Keep provenance and applicable notices for retained material. Under [D011 verification ownership](../decisions/D011.md#section-21), keep the verification workflow local. Review imported references individually. Reject updates that silently change completion criteria, even if patches apply cleanly. Preserve attribution for design influences without assigning upstream revisions to local files.

The [P006 import list](../planning/P006.md#section-12) fixes the first batch. Stage Superpowers diagnosis for M3 and Matt Pocock terminology and glossary formatting for M4. Review the three adaptations, their transitive references and applicable notices. Exclude upstream executables, manifests and startup hooks. Rehearse selective updates and failure recovery at M5.

## Selective upstream updates

Under [D012](../decisions/D012.md), apply [D018](../decisions/D018.md) to distinguish required resources, capability requirements and permitted equivalents, optional consultations and mandatory roles in `catalog.json`. Build each skill with its required resources. Regenerate all affected packages when a shared resource changes. Use `upstream.lock` as the inventory of imported components. For each entry record the source URL, full commit SHA, upstream path, local destination, required shared files, license location, local patches and a digest of the resulting files. Locally authored skills have no upstream revision. Under [P002](../planning/P002.md), rebuild each affected entry once, compare its collection and standalone copies and preserve the last good output on failure. Under the [P003 resource map](../planning/P003.md#section-15), use both the previous and updated dependency graphs to find affected consumers. Include removals, check for stale files and retest affected claims even when a change to tool availability leaves file digests unchanged.

1. **Select** one skill or a group that shares dependencies. Compare the pinned revision with a proposed revision.

2. **Stage** the source in a temporary directory. Include linked files and notices. Inspect changed scripts and instructions before running anything.

3. **Reapply** local patches. If a patch conflicts or a dependency disappears, stop that update and leave the current distribution intact.

4. **Validate** the staged collection. Review changes to automatic triggers, permissions, tool requirements and behavior alongside the text diff.

5. **Release** the updated files, patches, lock entries and attribution together after review. Tag the tested version and record behavior changes in the changelog. Under [D006](../decisions/D006-history.md), reconcile changed decision revisions, release summaries, packaged instructions and scoped evidence before tagging. Withhold unsupported claims under D019 and preserve prior release records.

For example, updating frontend guidance should leave the testing workflow at its existing revision. If a shared accessibility checklist changes, test both consumers before accepting that update. To roll back, reinstall the last known-good tag with its matching lock file.

Run the [release checks](evaluation.md) on the staged result. The [infrastructure audit](../research/infrastructure.md) identifies helpers, hooks and dependencies that need review.
