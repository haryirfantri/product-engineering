# Pilot architecture

The [M3 demonstration](implementation/debugging.md) implements standalone debugging only. The full collection and release paths below remain planned. The [roadmap](implementation/pilot.md) introduces synthetic fixtures before real imports.

## P002 · Assemble each entry once

Maintainers will edit entry instructions and private resources in `skills/<name>/`, common rules in `shared/` and direct declarations in `catalog.json`. Keep discovery, host paths and tool mappings in `adapters/codex/`. Keep scripts, tests, evaluation scenarios and fixtures outside runtime packages.

Resolve each entry into a clean temporary directory with one discoverable `SKILL.md`. Map declared references to package-local files and include applicable notices. Copy that same folder to both `dist/collection/skills/<name>/` and `dist/standalone/<name>/`. These are generated staging locations. Validate both forms outside the checkout before replacing any good output.

Maintain reviewed import revisions, hashes, ordered patches and notices in `upstream.lock`, `patches/`, `licenses/` and `ATTRIBUTION.md` as imports land. Separate networked updates from offline assembly.

## P003 · Resolve files separately from capabilities

Declare stable IDs, owners, source and destination paths, direct requirements and notice references. Follow only required resource edges recursively. Include each resource once. Reject cycles, missing inputs, path escapes, destination conflicts, stale copies and undeclared runtime references.

Every entry needs `scope.md`, `orchestration.md`, `handoff.md` and `verification.md` from `shared/` under `references/shared/`. Load rules as needed. Editing the shared handoff must update all six entries in both formats without adding a seventh skill.

| Entry | Extra shared files | Check at runtime |
| --- | --- | --- |
| product-engineering | test-first.md, review.md | One owner and permission for each action |
| domain-modeling | None | Access to terms and separate permission for glossary edits |
| test-driven-development | test-first.md, review.md | Failure evidence, current result and required review |
| systematic-debugging | test-first.md, review.md | Read-only diagnosis or one authorized fix loop |
| code-review-and-quality | review.md | Actual diff, requirements and reviewer independence |
| verification-before-completion | None | Fresh observations for each claim |

A consultation names a qualified specialist and a reason. It adds no files or permissions. Stop reciprocal calls when evidence has not changed. Check tools and permissions when needed. Accept an equivalent only if it supplies the same evidence. Preserve mandatory identities and roles. If unavailable, disclose the gap and pause the affected step.
