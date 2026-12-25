# Upstream management

[Product Engineering](README.md) · Design discussion · 25 December 2026

Use the [pinned sources](upstream-comparison.md) and [file index](upstream-file-index.md) to identify imported files. The inventory is broader than the set distributed to users.

## Selective upstream updates

Use `upstream.lock` as the inventory of imported components. For each entry record the source URL, full commit SHA, upstream path, local destination, required shared files, license location, local patches and a digest of the resulting files. Locally authored skills have no upstream revision.

1. **Select** one skill or a group that shares dependencies. Compare the pinned revision with a proposed revision.
2. **Stage** the source in a temporary directory. Include linked files and notices. Inspect changed scripts and instructions before running anything.
3. **Reapply** local patches. If a patch conflicts or a dependency disappears, stop that update and leave the current distribution intact.
4. **Validate** the staged collection. Review changes to automatic triggers, permissions, tool requirements and behavior alongside the text diff.
5. **Release** the updated files, patches, lock entries and attribution together after review. Tag the tested version and record behavior changes in the changelog.

For example, updating frontend guidance should leave the testing workflow at its existing revision. If a shared accessibility checklist changes, test both consumers before accepting that update. To roll back, reinstall the last known-good tag with its matching lock file.

Run the [release checks](evaluation.md) on the staged result. The [infrastructure audit](infrastructure-audit.md) identifies helpers, hooks and dependencies that need review.
