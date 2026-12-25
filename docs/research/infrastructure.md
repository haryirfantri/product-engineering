# Infrastructure Audit

[Product Engineering](../archive/space-overview.md) / [Research](README.md) · Source research · 25 December 2026

**Pilot proposal.** Package the six selected entries and the references they actually use. Keep installation, session startup, task execution and release automation separate. A user who asks for a review should be able to load the reviewer without starting a server, altering a checkout or publishing anything.

## Coverage and evidence

The three recursive GitHub trees were complete at the [pinned revisions](comparison.md). They contain **780 tracked file entries** including 73 marked executable and one symbolic link. This count excludes directory nodes. The audit retrieved 777 regular text files and compared their byte lengths with the tree metadata. The OpenCode link target was read from its Git blob. Two PNGs were inventoried by path, mode and size only. The [complete path index](file-index.md) covers every entry, including support files that have no role in the proposed distribution.

This is a static source review. Direct code inspection focused on entry points, dependencies, side effects, output contracts and tests. Inventory coverage does not establish that every branch works. No package was installed, no upstream script was run, and no CI run history, private settings, external service or local host configuration was audited.

| File group | Matt Pocock | Superpowers | Addy Osmani | Total |
| --- | --- | --- | --- | --- |
| Other root files and project guidance | 15 | 11 | 8 | 34 |
| Project documentation and change records | 94 | 32 | 17 | 143 |
| Host packages, adapters and assets | 2 | 20 | 6 | 28 |
| GitHub workflows and community files | 7 | 6 | 2 | 15 |
| Repository scripts and script tests | 4 | 5 | 22 | 31 |
| Skill resources and metadata | 80 | 66 | 29 | 175 |
| Skill definitions | 39 | 15 | 26 | 80 |
| Hooks, their docs and tests | 0 | 4 | 9 | 13 |
| Tests, evaluations and fixtures | 0 | 80 | 138 | 218 |
| Commands, agent profiles and shared references | 0 | 0 | 43 | 43 |
| **Total** | 241 | 239 | 300 | 780 |

The groups are mutually exclusive by location. For example, a script under a skill counts as a skill resource, and a hook test under `hooks/` counts with hooks. The executable bit is a separate property. Node scripts launched by an interpreter can run without that bit.

## Runtime architecture

| Stage | What happens upstream | Contract for Product Engineering |
| --- | --- | --- |
| Discovery | Matt enumerates selected directories. Superpowers and Addy expose host-specific packages. | Build one catalog with stable, unique names and a declared owner for each phase. |
| Startup | Some hosts inject instructions before the first request. Others rely on native discovery. | Start with explicit invocation. Load the router once. A host wrapper must not silently add a second router. |
| Selection | Commands, skill descriptions and reviewer personas can all direct work. | A command maps to one entry. An agent profile supplies expertise within that scope. |
| Execution | Plans, local scripts, external CLIs and agent sessions may create state. | Resolve resources from the installed skill root. Resolve project paths from the intended checkout. Check capabilities before starting. |
| Verification | Test logs, diffs, scanner reports and reviews answer different questions. | Store the command, scope, result and unavailable checks. Reject partial results as evidence of success. |
| Completion | Some workflows commit, open a PR, send data to a service or suggest release actions. | Stop at the requested deliverable. Keep external operations separate and explicit. |
| Maintenance | Source manifests, copied references, host wrappers and generated files can diverge. | Make drift visible before release. Test both upgrades and removal from a clean fixture. |

**Concrete example.** For a request to review a checkout change, read the diff and acceptance criteria. A reviewer can identify a missing test without modifying the code. If the user later requests a fix, begin a separate implementation step with the failing test. Run any browser checks against a safe fixture and report what was actually observed. Neither step implies publishing a branch.

## Hooks and side effects

| Source and trigger | Behavior and dependencies | Proposed treatment |
| --- | --- | --- |
| Matt · [`block-dangerous-git.sh`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/misc/git-guardrails-claude-code/scripts/block-dangerous-git.sh) | Optional Claude Code pre-tool filter. Reads JSON with jq, matches command text and rejects selected Git operations, including ordinary pushes. Lives inside a miscellaneous skill. | Defer. Text matching is a convenience, not an authorization boundary. Test false positives before enabling it. |
| Superpowers · [`hooks.json`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/hooks.json) and [`hooks-cursor.json`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/hooks-cursor.json) | Claude registration covers startup, clear and compact. Cursor has a separate session-start configuration. [`run-hook.cmd`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/run-hook.cmd) bridges Windows and shell invocation. | Keep these host-specific. Check resume and compaction for duplicate instructions. |
| Superpowers · [`session-start`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/session-start) | Reads the bundled `using-superpowers` file and encodes its instructions for the host. The Codex manifest has an empty hooks object. Muse and Kimi also have their own entry points. | Exclude upstream bootstrap from the pilot. Test context injection only on a host that requires it. |
| Addy · [`session-start.sh`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/session-start.sh) | Optional, unwired by default. Uses jq to wrap `using-agent-skills` in a session event and emits a fallback message when jq is missing. | Leave disabled where native discovery is available. Corrects the assumption that both upstream routers necessarily run at startup. |
| Addy · [`sdd-cache-pre.sh`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/sdd-cache-pre.sh) and [`sdd-cache-post.sh`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/sdd-cache-post.sh) | Optional WebFetch hooks. The post hook stores a response and prompt metadata under `.claude/sdd-cache/` when HTTP validators exist. The pre hook revalidates a URL and can substitute a prior result on 304. Requires curl, jq and a checksum utility. | Defer. The cache key is URL-based while prior output depends on the question. Require prompt isolation, retention limits and a clear-cache test before adoption. |
| Addy · [`simplify-ignore.sh`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/simplify-ignore.sh) | Optional Read, Edit, Write and Stop hooks use Bash, jq and a checksum utility. They temporarily replace protected blocks in the actual working file and restore content at stop. | Exclude from the default package. Interruption or a concurrent reader can expose placeholders. Prefer an isolated review copy. |

**Hook tests.** Superpowers includes session and Windows launcher tests in `tests/hooks/`. Addy keeps session, caching and placeholder tests alongside the hooks. Add cases for interrupted sessions, missing dependencies, two concurrent worktrees and a second startup event. A review-only test should observe writes during the run, since a clean final diff can hide temporary edits.

## Script and dependency register

The register groups helpers by operation. The path index includes each individual helper, test file, prompt, asset and fixture. Use the links to inspect the exact revision.

### Matt Pocock

| Component | Inputs, output and implications |
| --- | --- |
| [`list-skills.sh`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/scripts/list-skills.sh) and [`check-frontmatter.mjs`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/scripts/check-frontmatter.mjs) | Shell discovery lists definitions. The Node validator parses YAML strictly, checks duplicate keys and requires nonempty names and descriptions. Reuse the validation rules and separately check discovery scope. |
| [`link-skills.sh`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/scripts/link-skills.sh) | Maintainer tool that links into local Claude and agent skill locations. It can replace existing targets. Exclude it from a user-facing installer and test preservation of unrelated files. |
| [`sync-plugin-version.mjs`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/scripts/sync-plugin-version.mjs) and [`package.json`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/package.json) | The version process copies package metadata into the Claude plugin and marketplace. The npm lockfile pins contributor tooling. Use one version source for our own manifests. |
| [`hitl-loop.template.sh`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/diagnosing-bugs/scripts/hitl-loop.template.sh) and [`template.sh`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/wizard/template.sh) | Interactive Bash templates capture human observations or walk manual stages. Require a terminal and deliberate customization. Avoid collecting sensitive inputs in transcripts. |
| [`dependency-cruiser.config.cjs`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/setup-ts-deep-modules/dependency-cruiser.config.cjs) | Project-specific JavaScript dependency rules. Keep this experimental TypeScript tooling outside a general installation. |

The [`plugin.json`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.claude-plugin/plugin.json) manifest selects 27 of 39 definitions. The other 12 sit in miscellaneous and in-progress groups. Setup resources include local, GitHub and GitLab issue tracker instructions. A setup pointer in prose is distinct from an installed tracker integration.

### Superpowers

| Component | Inputs, output and implications |
| --- | --- |
| [`task-start`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans/scripts/task-start) and [`task-done`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans/scripts/task-done) | Bash tools extract the task, record the base revision, run a supplied test command and retain output. The completion ledger advances only on success. Test command execution is a real side effect. |
| [`sdd-repo`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/sdd-repo) and [`sdd-workspace`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/sdd-workspace) | Git selects the working tree from the caller or explicit directory. A plan-specific directory under `.superpowers/sdd/` holds state and a marker to detect naming collisions. The plan location alone does not choose the checkout. |
| [`task-brief`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/task-brief) and [`review-package`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/review-package) | Extract the requested task and collect commit summaries and the net diff over a recorded range. Package these with their callers. Test multi-commit tasks and plans sharing a basename. |
| [`start-server.sh`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/scripts/start-server.sh), [`server.cjs`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/scripts/server.cjs) and [`stop-server.sh`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/scripts/stop-server.sh) | Optional visual companion starts a Node HTTP service, defaults to loopback and serves the bundled HTML frame and JavaScript helper. Require explicit use and test process cleanup and port conflicts. |
| [`find-polluter.sh`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/find-polluter.sh) | Runs project tests individually via npm and checks when a path appears. The helper tolerates test failures during the search. Its result cannot certify a passing suite. The adjacent TypeScript waiting example is instructional. |
| [`render-graphs.js`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/render-graphs.js) and [`render-antigravity-logo.sh`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/scripts/render-antigravity-logo.sh) | Authoring utilities render Graphviz diagrams and marketplace artwork. Keep these build dependencies outside the runtime. |
| [`lint-shell.sh`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/scripts/lint-shell.sh), [`bump-version.sh`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/scripts/bump-version.sh) and [`.version-bump.json`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.version-bump.json) | Shell syntax and ShellCheck checks, optional formatting, and coordinated manifest edits with drift detection. Keep formatting distinct from read-only validation. |
| [`package-codex-plugin.sh`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/scripts/package-codex-plugin.sh) | Builds a rootless distribution archive and expects metadata from a prior official package. Design independent metadata and packaging for this project. |
| [`sync-to-codex-plugin.sh`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/scripts/sync-to-codex-plugin.sh) | Targets an upstream-specific external fork, stages files, commits, pushes a branch and opens a PR. Exclude entirely. Local source refresh should produce a reviewable diff only. |

**Packaging consequence.** The executor and its sibling helpers form a unit even if no subagent is used. A future importer should test installation under a path containing spaces, invocation from a different directory and a failed command followed by a retry. The pilot can avoid that dependency by executing a short plan directly.

### Addy Osmani

| Component | Inputs, output and implications |
| --- | --- |
| [`idea-refine.sh`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/idea-refine/scripts/idea-refine.sh) | Creates `docs/ideas` and reports readiness. Skip this initialization when discussion is the requested output. |
| [`audit-a11y.sh`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/accessibility-engineering/scripts/audit-a11y.sh) | Invokes pinned axe CLI 4.13.0 and pa11y 9.1.1 through npx for URL checks. File mode uses pa11y. Package downloads and browser availability are prerequisites. Keep missing reports visible. |
| [`quality-gate.mjs`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/constraint-driven-development/scripts/quality-gate.mjs) | Reads previously generated Semgrep or axe JSON. Exit 0 is below threshold, 1 is blocking and 2 indicates unusable input. Keep invalid reports separate from clean results. |
| [`validate-skills.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/validate-skills.js), [`skill-lint.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/lib/skill-lint.js) and [`skill-resources.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/lib/skill-resources.js) | Validate skill and agent conventions and resource references. Adapt the rules to our package layout. |
| [`validate-versions.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/validate-versions.js) and [`validate-commands.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/validate-commands.js) | Check manifest alignment and command names and descriptions across hosts. Add behavior tests for command bodies. |
| [`validate-artifact-paths.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/validate-artifact-paths.js) | Checks that specification and plan producers agree with downstream consumers about file locations. Reuse this principle before introducing persistent plans. |
| [`sync-shared-references.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/sync-shared-references.js) and [`validate-reference-links.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/validate-reference-links.js) | Copy shared checklists into consuming skills and validate paths. Use check-only mode in CI and explicit generation in the update process. |
| [`run-evals.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/run-evals.js), [`behavioral-record.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/lib/behavioral-record.js) and [`execution-status.js`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/scripts/lib/execution-status.js) | Separate deterministic trigger scoring from optional model runs. Record evidence and check execution traces for completion. Treat model runs as a separate cost and data boundary. |

**Direct comparison.** All 20 shared checklist copies matched the corresponding root reference text. Five of ten root and Gemini TOML pairs differed in content, covering `a11y`, `code-simplify`, `constraints`, `ship` and `webperf`. For example, the root accessibility command requests an independent agent while Gemini uses a persona in the current session. These are meaningful host adaptations. Identical names alone cannot establish equivalent review independence.

## State and handoffs

| Data | Upstream behavior | Proposed ownership and failure handling |
| --- | --- | --- |
| Product documents | Matt uses tracker configuration and project terminology. Superpowers writes dated specs and plans under `docs/superpowers/`. Addy checks paths such as `SPEC.md`, `tasks/plan.md` and `tasks/todo.md`. | Prefer a project’s existing convention. Pass the resolved path to the next phase. Prompt only when competing sources disagree. Discussion alone creates no project documents. |
| Version control | Superpowers brainstorming includes a design commit. Addy’s [`build.toml`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/build.toml) includes per-task commits. Matt’s ticket and PR flows can write to a remote. | Remove implicit commits from imported instructions. A plan approval authorizes only the work within the user’s request. Verify that unrelated working changes remain intact. |
| Task and review state | Superpowers uses an isolated checkout where appropriate, transient plan artifacts and base-to-head review ranges. | Test the target worktree, prevent ledger reuse across plans, preserve diagnostic evidence after failure and scope cleanup to owned artifacts. |
| Visual sessions | The visual companion’s stop script distinguishes temporary sessions from persistent project mockups. | Keep mockups only when requested. Verify that stopping a session closes the intended server and leaves unrelated work untouched. |
| Diagnostic bundles | [`SKILL.md`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/diagnosing-superpowers/SKILL.md) includes session discovery, redaction guidance, analyst prompts and issue templates. | Keep session history outside routine discovery. Use synthetic traces for evaluation. Require a separate decision before transmitting diagnostic material. |
| Quality evidence | Browser captures, scanner reports, evaluation transcripts and test logs may contain user data or code. | Keep only evidence needed for the task. Distinguish a skipped check, failed tool and failing product assertion. |

## Platform compatibility

The rows describe upstream packaging at the pinned revisions. **No platform has been certified for the proposed collection.** A host may read skill text while lacking command aliases, agent dispatch, shell access or startup events.

| Host | Source evidence | First compatibility check |
| --- | --- | --- |
| Codex | Matt documents a marketplace route and has 38 skill metadata files. Superpowers and Addy ship dedicated Codex manifests and agent marketplace metadata. | **Pilot first.** Discover the six entries once with no global hook. Test both individual invocation and routing in a clean profile, then with an overlapping skill installed. |
| Claude Code | All three provide Claude plugin manifests. Addy has command directories. Superpowers uses a conventional hook config. | **Second candidate.** Exercise namespaced commands and verify startup, clear and compact do not duplicate context. |
| Gemini CLI | Matt documents manual installation. Superpowers uses [`gemini-extension.json`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/gemini-extension.json) and [`GEMINI.md`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/GEMINI.md). Addy has ten Gemini TOML wrappers. | Map tools explicitly. Record whether review is independent or performed in the same context. |
| Cursor | Superpowers’ [`plugin.json`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.cursor-plugin/plugin.json) links its own hook format. Addy documents a separate installation path. | Test skill discovery independently of the Cursor startup adapter. |
| GitHub Copilot | Matt and Superpowers provide installation guidance. Addy’s [`copilot-setup.md`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/copilot-setup.md) describes skill discovery and persona reuse without lifecycle aliases. | Test by skill name before advertising any slash command. |
| OpenCode | Superpowers uses [`index.js`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/index.js), package metadata and [`superpowers.js`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.opencode/plugins/superpowers.js) for two plugin interfaces. Addy provides a relative link to the skills directory. | Test directory and package resolution. Verify that archive extraction preserves the link or replace it with an explicit directory. |
| Pi | Superpowers registers a skill path and [`superpowers.ts`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.pi/extensions/superpowers.ts) through package metadata. | Verify one context injection and correct resource roots. |
| Hermes | [`__init__.py`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.hermes-plugin/__init__.py) resolves sibling and flattened install layouts. | Test both layouts and ensure missing resources do not trigger a duplicate bootstrap. |
| Kimi Code | [`plugin.json`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.kimi-plugin/plugin.json) names a session-start skill and includes tool mapping. | Remove the upstream router reference and test question handling. |
| Muse | [`plugin.json`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.muse-plugin/plugin.json) lists individual capabilities and a Bash session hook. | Regenerate the list from the chosen catalog and verify shell availability. |
| Antigravity and Devin CLI | Superpowers provides [`plugin.json`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.antigravity-plugin/plugin.json) and [`plugin.json`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.devin-plugin/plugin.json) with separate tests. | Verify manifest discovery, asset references and actual invocation separately for each host. |

A generic skills installer can transport directories. The installer alone does not recreate plugin events or register external tools. For Windows, test shell launchers, path separators, executable modes and symlinks. On macOS and Linux, test the supported shell versions and utility names. Keep Node, Python, Graphviz, scanners and browser tooling optional unless a selected operation requires them.

## CI, releases and evaluation

| Project | What is wired at this revision | Scope to borrow |
| --- | --- | --- |
| Matt | [`check.yml`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.github/workflows/check.yml) checks frontmatter on PRs and main pushes with Node 22. [`release.yml`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.github/workflows/release.yml) uses Changesets to prepare a version PR and tags. The tree contains 54 entries under `.changeset/`. | Validate metadata and coordinate version changes. Keep publishing permissions out of ordinary validation. |
| Matt · issue administration | [`triage-label.yml`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.github/workflows/triage-label.yml) labels opened issues. [`needs-info.yml`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.github/workflows/needs-info.yml) handles inactive requests for information, including closure after 14 days. | Do not inherit issue lifecycle policy. Templates, labels and stale rules require separate decisions. |
| Superpowers | 80 files under `tests/` span 20 subdirectories. No tracked GitHub Actions workflow appears in this snapshot. [`.pre-commit-config.yaml`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.pre-commit-config.yaml) refers to Python tooling under `evals/`, which is absent from this tree. | Borrow the test designs. Check required fixtures and commands before adopting any test or local hook. The tree alone cannot establish external CI coverage. |
| Addy | [`test-plugin-install.yml`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.github/workflows/test-plugin-install.yml) defines six jobs for skills, commands, platform validation, hooks, plugin structure and installation. Node 24 validation spans Ubuntu, macOS and Windows. Hook jobs target Ubuntu and macOS. The install job uses Claude Code and changes Git configuration on the runner. | Split offline checks from installation tests. Use disposable profiles and runners. Never apply runner setup directly to a personal machine. |

**What the tests measure**

- Superpowers covers explicit requests, multi-turn behavior, worktrees, helper resolution, plan execution, server lifecycle, Windows launch, host adapters, skill layout, size and packaging. Some tests invoke an agent or require installed host tools. Keep those separate from local syntax checks.

- Addy’s 138 evaluation files comprise 26 case files, 70 fixture files, 40 plugin evaluation files and two guides. Parsing the 26 cases yielded **112 positive prompts, 58 negative prompts and 45 behavioral cases**. These are test inputs, not successful runs.

- Addy’s deterministic runner checks description ranking, negative prompts, similarity, schemas and fixture coverage. CI passes a rank-one threshold of 95 percent. Its optional behavioral path runs headless Claude on fixtures or dialogues. A lexical ranking score cannot demonstrate that a host executed the intended skill.

- Addy’s script tests also cover report validation, scanner failures, reference drift, command parity, artifact paths, quality thresholds and execution status. The hook and accessibility jobs use stubs for network or scanner behavior. Repeat with actual tools before claiming end-to-end coverage.

- Matt’s automated frontmatter check cannot establish good behavior by itself. Use his explicit invocation conventions and scope notes as a source of negative tests, especially requests that must stop at discussion.

## Infrastructure comparison matrix

| Component | Disposition | Acceptance test |
| --- | --- | --- |
| File inventory, name and metadata validation | **Merge** Matt’s strict parsing and Addy’s resource validation | Reject duplicate names, malformed YAML, missing files and stale copied references. |
| Selection and activation | **Create** a single, explicitly invoked pilot router | A discussion stays read-only. One request cannot trigger two competing routers. |
| Release archive and host metadata | **Create** from a curated manifest | Unpack offline and resolve all six entries and their assets without a second checkout. |
| Task workspace and ledger | **Adapt later** from Superpowers | Two identically named plans remain isolated. Failure never advances progress. |
| Commands and persona adapters | **Adapt later** from Addy | Different host syntax yields the same requested scope. Report genuine differences in capability. |
| Shared checklist synchronization | **Adapt** Addy’s copy and validation approach | One changed source produces a reviewable diff in all dependent copies. |
| Evaluation and regression suites | **Merge** deterministic routing, host tests and our own scenarios | Track false activations, missed skills and unauthorized writes separately from task correctness. |
| Browser, scanners and visual companion | **Opt in** per capability | Unavailable tools produce explicit evidence gaps. Interrupted runs release owned processes. |
| Startup injection, cache and in-place masking | **Exclude by default** | A clean install registers no unsolicited startup, fetch or file-rewriting hook. |
| Upstream release destinations, PR automation and issue rules | **Exclude** | A dry run cannot push, publish, open an issue or change account configuration. |

See [distribution](../engineering/distribution.md) for packaging boundaries and [evaluation](../engineering/evaluation.md) for the release sequence.
