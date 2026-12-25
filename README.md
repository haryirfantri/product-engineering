# product-engineering

Product Engineering is a methodology for coordinating engineering work and calling specialists directly. Can an engineer request an explanation, review or fix for the same cart defect and keep control over what changes?

[Engineering handbook](docs/README.md) · [Decision log](docs/decisions/log.md) · [Knowledge migration](docs/implementation/knowledge-migration.md)

**M3 · Development only.** The [model-backed debugging report](docs/implementation/live-debugging.md) covers one isolated Codex run per development case. Compatibility remains unverified. No release or formal pilot trials have run. The pilot starts with explicit invocation in Codex. Claude Code and Antigravity follow separately.

| Planned entry | Example outcome |
| --- | --- |
| `product-engineering` | Coordinate the request and identify who owns the next step. |
| `domain-modeling` | Clarify what counts as a saved item and a refresh. |
| `test-driven-development` | Demonstrate the defect and protect the correction with a regression check. |
| `systematic-debugging` | Explain why the total doubles without editing files. |
| `code-review-and-quality` | Flag a proposed cap that breaks legitimate two-item carts. |
| `verification-before-completion` | Report what the latest checks prove and what remains uncertain. |

Each entry should support a session handoff. Start with the [pilot roadmap](docs/implementation/pilot.md) for milestone dependencies. See the [architecture](docs/architecture.md), [decision index](docs/decisions/README.md) and [contributor guidance](AGENTS.md).
