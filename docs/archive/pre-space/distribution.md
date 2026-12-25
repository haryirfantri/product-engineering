# Distribution and installation

[Product Engineering](README.md) · Design discussion · 25 December 2026

## Distribution model

Maintain one independent repository that combines selected skills from [Matt Pocock](https://github.com/mattpocock/skills), [Superpowers](https://github.com/obra/superpowers), and [Addy Osmani](https://github.com/addyosmani/agent-skills). Copy the selected files at known revisions, preserve their provenance, and write a small local skill that chooses the right workflow for each task.

A release should work from a single checkout. Users should be able to install it without cloning three additional projects or contacting upstream sources during ordinary use. Some specialists will still need external tools, such as a browser.



## Why one repository

| Approach | Benefit | Maintenance cost |
| --- | --- | --- |
| Three forks plus a collection | Convenient for maintaining long-lived changes to each source | Four projects to track and coordinate |
| One repository with selected copies | One version to install, test, and roll back | The maintainer reviews upstream changes and resolves local differences |
| Rewrite all skills locally | Full control over terminology and behavior | Most improvements must be incorporated by hand |

Start with selected copies. Preserve standalone specialists where they work well. Write local guidance only where responsibilities overlap or the source assumes tools unavailable in the target agent. Consider a fork later if a substantial patch needs to be maintained or contributed upstream.

## Repository layout

```text
product-engineering/
├── skills/
│   ├── product-engineering/SKILL.md
│   ├── domain-modeling/SKILL.md
│   ├── test-driven-development/SKILL.md
│   └── frontend-ui-engineering/SKILL.md
├── docs/decisions/
├── patches/
├── scripts/
│   ├── sync-upstream.py
│   └── validate-skills.py
├── evaluations/scenarios/
├── licenses/
├── upstream.lock
├── ATTRIBUTION.md
├── CHANGELOG.md
├── LICENSE
└── README.md
```

The tree shows representative skills. Frontend engineering is a later candidate. The [six-entry pilot list](skill-catalog.md) determines the initial scope. Keep each complete skill directory, including required references, templates and scripts. Keep one discoverable copy of each skill. Store local modifications to imported files in `patches/` so an update can replay them. Keep the original routing logic in `skills/product-engineering/`.

## Proposed distribution boundary

Use three separately testable parts. The **runtime** contains selected instructions, required references, local metadata and any audited helpers. **Host adapters** contain only the manifests, command translations and events required for that host. **Maintainer tooling** contains the lock file, update scripts, validators, test fixtures and packaging logic. Build the runtime from an explicit file list. Do not package every file in this audit.

For each selected executable, record its caller, working directory, dependencies, read and write locations, network behavior, failure signals and cleanup procedure. Track file mode and symlink target in the lock file. Resolve relative links inside a clean extracted archive. Flag changed executable bits, newly introduced hooks and new external destinations for review.

## Host support

Codex is the proposed first host. The [platform comparison](infrastructure-audit.md) records upstream support and gaps. No host has passed the [installation, upgrade and removal checks](evaluation.md) yet. See [upstream management](upstream-management.md) for reproducible updates and rollback.
