# Distribution

> **Historical context.** [D006 revision 3](../decisions/D006.md) supersedes earlier instructions about where to maintain decisions on adoption. Status statements below reflect the original design discussion.

[Product Engineering](../archive/space-overview.md) / [Engineering](README.md) · Design discussion · 25 December 2026

## Distribution model

Maintain one independent repository that combines selected skills from [Matt Pocock](https://github.com/mattpocock/skills), [Superpowers](https://github.com/obra/superpowers), and [Addy Osmani](https://github.com/addyosmani/agent-skills). Copy the selected files at known revisions, preserve their provenance, and write a small local skill that chooses the right workflow for each task.

Maintainers build the collection from a single checkout. Users can install the full release or one generated skill without running a build or fetching upstream projects. Declare any external tools needed for a particular check.

## Why one repository

| Approach | Benefit | Maintenance cost |
| --- | --- | --- |
| Three forks plus a collection | Convenient for maintaining long-lived changes to each source | Four projects to track and coordinate |
| One repository with selected copies | One version to install, test, and roll back | The maintainer reviews upstream changes and resolves local differences |
| Rewrite all skills locally | Full control over terminology and behavior | Most improvements must be incorporated by hand |

Apply [D011 selective ownership](../decisions/D011.md) file by file. Preserve compatible references, patch narrow integration differences, keep defining behavior local and exclude unused files. Consider a fork later if a substantial patch needs to be maintained or contributed upstream.

## Repository layout

| Path | Owner and purpose |
| --- | --- |
| `skills/<name>/` | Six discoverable entry points and their private runtime files. Use the [Skill Catalog](../design/skill-catalog.md) for the names. |
| `shared/` | Canonical local guidance and templates such as `handoff.md`. No additional skill entry. |
| `adapters/<harness>/` | Installation metadata and tool mappings for each harness. Codex is first. |
| `catalog.json` | Human-maintained entry list, runtime paths, dependency relationships, D011 ownership and optional capabilities. |
| `upstream.lock`, `patches/`, `licenses/`, `ATTRIBUTION.md` | Pinned import provenance, narrow adaptations and notices. Keep imported runtime files in their intended source locations so ordinary use requires no upstream fetch. |
| `scripts/`, `evaluations/scenarios/`, `docs/decisions/` | Maintainer commands for synchronization, validation, packaging and evaluation, disposable test cases and decision references. Exclude maintainer tooling from the runtime. |
| `dist/` | Disposable package output built from the declared file list. Never edit generated copies by hand. |

Under [D006](../decisions/D006.md), keep concise release guidance in `docs/decisions/`. Include the decision ID, unique amendment revision, rule, affected components, scenarios and known gaps. The release must be understandable without Space access. Keep private discussion and restricted traces out of distributed material. Link test results to the exact commit and artifact digest.

The [six-entry pilot list](../design/skill-catalog.md) defines the [P001](../planning/P001.md) deliverables. Build one complete collection and six independently extractable packages. Verify clean and overlapping Codex profiles, upgrades, rollback and removal. Package all required references, templates and audited scripts for each chosen skill. Exclude unrelated files. Keep one discoverable copy of each skill. Store local modifications to imported files in `patches/` so an update can replay them. Keep the locally authored routing logic in `skills/product-engineering/`. The [P006 import list](../planning/P006.md#section-12) limits the pilot to three adapted private engineering references plus their applicable notices and attribution. No upstream executables, hooks or manifests ship.

Under [P002](../planning/P002.md), assemble each entry once in clean staging. Use the same folder under `dist/collection/skills/<name>/` and `dist/standalone/<name>/`. Verify identical relative files, modes, digests and applicable notices. Ignore generated output in Git. Install from extracted release content. Confirm host-specific paths in disposable profiles.

[D012 · Portable packaging](../decisions/D012.md). Maintain each resource once, declare every required dependency, and distribute only what each installed component needs. A maintainer build generates each skill’s required resources from canonical sources and verifies references inside the extracted package. For [D011 verification ownership](../decisions/D011.md#section-21), generate private copies of the canonical verification rules only for consuming packages. Check every generated copy for drift and keep one discoverable verification entry.

Under [D018](../decisions/D018.md), package the canonical rules required for each supported outcome as private resources. Validate each extracted package without sibling folders. Missing required resources fail validation. An optional consultation does not pull in another discoverable skill. Test runtime capabilities and required roles separately. Follow the [P003 resource map](../planning/P003.md#section-15) from direct declarations to all required files. Map shared sources into `references/shared/` once per entry. Reject missing files, required-file cycles, path escapes and destination collisions before promotion.

## Distribution boundary

Use three separately testable parts. The **runtime** contains selected instructions, required references, local metadata and any audited helpers. **Host adapters** contain only the manifests, command translations and events required for that host. **Maintainer tooling** contains the lock file, update scripts, validators, test fixtures and packaging logic. Build the runtime from an explicit file list. Do not package every file in this audit.

For each selected executable, record its caller, working directory, dependencies, read and write locations, network behavior, failure signals and cleanup procedure. Track file mode and symlink target in the lock file. Resolve relative links inside a clean extracted archive. Flag changed executable bits, newly introduced hooks and new external destinations for review.

## Model and harness compatibility

Keep the engineering methodology independent of any model, provider or harness. [D014 validation order](../decisions/D014.md). Codex, Claude Code and Antigravity are the intended working environments. Establish the Codex baseline, then validate Claude Code with Sonnet, followed by Antigravity CLI with Gemini. Compare matching model revisions where available. Assess IDE and app behavior separately. Compatibility must be demonstrated for each tested configuration. The [platform comparison](../research/infrastructure.md) records upstream support and gaps. No host has passed the [installation, upgrade and removal checks](evaluation.md) yet. See [upstream management](upstream-management.md) for reproducible updates and rollback.

Under [D019](../decisions/D019.md), publish the evidence and status for each tested workflow and configuration. Show the narrower verified outcome behind any Limited summary. Hold promotion for unmet mandatory claims and block the candidate for critical violations. Release eligibility still requires separate authorization to publish.
