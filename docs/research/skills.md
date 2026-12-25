# Skill Inventory

[Product Engineering](../archive/space-overview.md) / [Research](README.md) · Source research · 25 December 2026

The [source snapshots](comparison.md) identify the three revisions. See the [local catalog](../design/skill-catalog.md) for the proposed runtime entries.

## Inventory

Each row links to the original instructions. The companion column lists files relative to that skill folder, excluding routine OpenAI metadata. The final column records **name mentions**, including optional handoffs and comparisons. A mention alone does not establish a hard dependency. The scan matches hyphenated sibling names and the terms `grilling` and `tdd`. It cannot detect every runtime call or dependency described in prose.

**Pilot** means selected for the first experiment. **Later** means a candidate for a subsequent phase. **Reference** means reuse ideas without enabling a second workflow. **Defer** means outside the proposed distribution for now. “Manual” reflects upstream frontmatter.

### Matt Pocock · 39 definitions

The [Claude plugin manifest](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.claude-plugin/plugin.json) lists 27 entries. The tree also includes miscellaneous and in-progress work. There are 38 per-skill OpenAI metadata files. The nine in-progress definitions stay out of the pilot.

#### Engineering

| Skill | Use | Companion files | Sibling mentions |
| --- | --- | --- | --- |
| [`ask-matt`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/ask-matt/SKILL.md) · Manual | Defer | `PHASE-BOUNDARIES.md` | code-review, codebase-design, diagnosing-bugs, domain-modeling, grill-with-docs, implement-spec, improve-codebase-architecture, setup-matt-pocock-skills, tdd, to-spec, to-tickets, grill-me, grilling, to-questionnaire, wait-what, writing-for-agents |
| [`code-review`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/code-review/SKILL.md) | Pilot input | — | setup-matt-pocock-skills |
| [`codebase-design`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/codebase-design/SKILL.md) | Later | `DEEPENING.md`, `DESIGN-IT-TWICE.md` | — |
| [`diagnosing-bugs`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/diagnosing-bugs/SKILL.md) | Reference | `scripts/hitl-loop.template.sh` | — |
| [`domain-modeling`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/domain-modeling/SKILL.md) | Pilot | `ADR-FORMAT.md`, `GLOSSARY-FORMAT.md` | — |
| [`grill-with-docs`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/grill-with-docs/SKILL.md) · Manual | Reference | — | domain-modeling, grilling |
| [`implement-spec`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/implement-spec/SKILL.md) · Manual | Reference | — | code-review, setup-matt-pocock-skills, tdd, to-spec, to-tickets |
| [`implement`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/implement/SKILL.md) · Manual | Reference | — | code-review, tdd |
| [`improve-codebase-architecture`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/improve-codebase-architecture/SKILL.md) · Manual | Later | `HTML-REPORT.md` | codebase-design, domain-modeling, grilling |
| [`pr`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/pr/SKILL.md) | Defer | `CREDITS.md` | — |
| [`prototype`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/prototype/SKILL.md) | Later | `LOGIC.md`, `UI.md` | — |
| [`research`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/research/SKILL.md) | Later | — | — |
| [`retro`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/retro/SKILL.md) · Manual | Later | — | writing-for-agents |
| [`setup-matt-pocock-skills`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/setup-matt-pocock-skills/SKILL.md) · Manual | Defer | `domain.md`, `issue-tracker-github.md`, `issue-tracker-gitlab.md`, `issue-tracker-local.md`, `triage-labels.md` | to-spec, to-tickets |
| [`tdd`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/tdd/SKILL.md) | Pilot input | `mocking.md`, `tests.md` | code-review, codebase-design |
| [`to-spec`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/to-spec/SKILL.md) · Manual | Reference | — | setup-matt-pocock-skills |
| [`to-tickets`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/to-tickets/SKILL.md) · Manual | Reference | — | setup-matt-pocock-skills |
| [`triage`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/triage/SKILL.md) · Manual | Reference | `AGENT-BRIEF.md`, `OUT-OF-SCOPE.md` | domain-modeling, setup-matt-pocock-skills, grilling |
| [`wayfinder`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/wayfinder/SKILL.md) · Manual | Defer | — | domain-modeling, setup-matt-pocock-skills, grilling |
| [`wizard`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/wizard/SKILL.md) | Defer | `template.sh` | — |

#### In Progress

| Skill | Use | Companion files | Sibling mentions |
| --- | --- | --- | --- |
| [`claude-handoff`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/claude-handoff/SKILL.md) · Manual | Defer | — | — |
| [`ea`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/ea/SKILL.md) · Manual | Defer | — | implement-spec, to-spec, to-tickets, writing-for-agents |
| [`loop-me`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/loop-me/SKILL.md) · Manual | Defer | — | grilling |
| [`perfect-docs`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/perfect-docs/SKILL.md) | Defer | `examples.md`, `guides.md`, `learn.md`, `links.md`, `reference.md`, `style.md` | — |
| [`setup-ts-deep-modules`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/setup-ts-deep-modules/SKILL.md) · Manual | Defer | `dependency-cruiser.config.cjs` | codebase-design |
| [`software-factory`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/software-factory/SKILL.md) · Manual | Defer | `EXAMPLE-TASKS.md`, `GIT-HOSTS.md`, `OBSERVABILITY-PLATFORMS.md`, `RUNNERS.md`, `TICKET-TRACKERS.md` | — |
| [`writing-beats`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/writing-beats/SKILL.md) · Manual | Defer | — | — |
| [`writing-fragments`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/writing-fragments/SKILL.md) · Manual | Defer | — | grilling |
| [`writing-shape`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/in-progress/writing-shape/SKILL.md) · Manual | Defer | — | grilling |

#### Misc

| Skill | Use | Companion files | Sibling mentions |
| --- | --- | --- | --- |
| [`git-guardrails-claude-code`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/misc/git-guardrails-claude-code/SKILL.md) | Defer | `scripts/block-dangerous-git.sh` | — |
| [`migrate-to-shoehorn`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/misc/migrate-to-shoehorn/SKILL.md) | Defer | — | — |
| [`scaffold-exercises`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/misc/scaffold-exercises/SKILL.md) | Defer | — | — |

#### Productivity

| Skill | Use | Companion files | Sibling mentions |
| --- | --- | --- | --- |
| [`grill-me`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/grill-me/SKILL.md) · Manual | Reference | — | grilling |
| [`grilling`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/grilling/SKILL.md) | Reference | — | — |
| [`handoff`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/handoff/SKILL.md) · Manual | Defer | — | — |
| [`teach`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/teach/SKILL.md) · Manual | Defer | `LEARNING-RECORD-FORMAT.md`, `MISSION-FORMAT.md`, `RESOURCES-FORMAT.md` | — |
| [`to-questionnaire`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/to-questionnaire/SKILL.md) · Manual | Defer | — | — |
| [`wait-what`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/wait-what/SKILL.md) · Manual | Defer | — | — |
| [`writing-for-agents`](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/writing-for-agents/SKILL.md) | Reference | `SKILL-MECHANICS.md` | — |

### Superpowers · 15 definitions

The reviewer and implementer prompts are embedded in individual skills. The execution pair needs a joint packaging test, including paths resolved from sibling directories.

| Skill | Use | Companion files | Sibling mentions |
| --- | --- | --- | --- |
| [`brainstorming`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md) | Reference | `builder-check-prompt.md`, `scripts/frame-template.html`, `scripts/helper.js`, `scripts/server.cjs`, `scripts/start-server.sh`, `scripts/stop-server.sh`, `visual-companion.md` | writing-plans |
| [`diagnosing-superpowers`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/diagnosing-superpowers/SKILL.md) | Defer | `prompts/analyst-common.md`, `prompts/cost-and-time.md`, `prompts/plan-adherence.md`, `prompts/quality-evidence.md`, `prompts/repeated-work.md`, `prompts/request-conflicts.md`, `prompts/scrub-audit.md`, `prompts/scrub.md`, `prompts/similar-session.md`, `prompts/skill-timeline.md`, `prompts/stumbles.md`, `references/context-safety.md`, `references/github-issues.md`, `references/redaction-policy.md`, `references/session-discovery.md`, `templates/bundle-README.md`, `templates/case.md`, `templates/issue.md`, `templates/report.md` | — |
| [`dispatching-parallel-agents`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/dispatching-parallel-agents/SKILL.md) | Defer | — | — |
| [`executing-plans`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans/SKILL.md) | Later | `scripts/task-done`, `scripts/task-start` | finishing-a-development-branch, requesting-code-review, subagent-driven-development, systematic-debugging, test-driven-development, using-git-worktrees, using-superpowers, verification-before-completion, writing-plans |
| [`finishing-a-development-branch`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/finishing-a-development-branch/SKILL.md) | Defer | — | — |
| [`receiving-code-review`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/receiving-code-review/SKILL.md) | Later | — | — |
| [`requesting-code-review`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/requesting-code-review/SKILL.md) | Reference | `code-reviewer.md` | executing-plans, subagent-driven-development |
| [`subagent-driven-development`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md) | Reference | `implementer-prompt.md`, `re-review-prompt.md`, `references/batching.md`, `references/branch-guard.md`, `references/cannot-verify.md`, `references/final-review.md`, `references/fix-loop.md`, `references/handling-reports.md`, `references/preflight.md`, `references/resuming.md`, `scripts/review-package`, `scripts/sdd-repo`, `scripts/sdd-workspace`, `scripts/task-brief`, `task-reviewer-prompt.md` | executing-plans, finishing-a-development-branch, using-git-worktrees |
| [`systematic-debugging`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md) | Pilot | `condition-based-waiting-example.ts`, `condition-based-waiting.md`, `defense-in-depth.md`, `find-polluter.sh`, `root-cause-tracing.md` | test-driven-development, verification-before-completion |
| [`test-driven-development`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md) | Pilot | `writing-good-tests.md` | — |
| [`using-git-worktrees`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-git-worktrees/SKILL.md) | Defer | — | — |
| [`using-superpowers`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-superpowers/SKILL.md) | Defer | `references/antigravity-tools.md`, `references/claude-code-tools.md`, `references/codex-tools.md`, `references/gemini-tools.md`, `references/hermes-tools.md`, `references/muse-tools.md`, `references/pi-tools.md` | systematic-debugging |
| [`verification-before-completion`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md) | Pilot | — | — |
| [`writing-plans`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md) | Later | — | executing-plans, subagent-driven-development, using-git-worktrees |
| [`writing-skills`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/SKILL.md) | Reference | `references/CLAUDE_MD_TESTING.md`, `references/anthropic-best-practices.md`, `references/bulletproofing.md`, `references/discovery.md`, `references/flowcharts.md`, `references/graphviz-conventions.dot`, `references/persuasion-principles.md`, `references/testing-skills-with-subagents.md`, `render-graphs.js` | test-driven-development, using-superpowers, verification-before-completion |

### Addy Osmani · 26 definitions

The 26 definitions include the discovery workflow. Twenty shared reference copies are distributed across skill folders. Keep their relative paths intact or rewrite and validate every consumer.

| Skill | Use | Companion files | Sibling mentions |
| --- | --- | --- | --- |
| [`accessibility-engineering`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/accessibility-engineering/SKILL.md) | Later | `references/shared/accessibility-checklist.md`, `scripts/audit-a11y.sh` | frontend-ui-engineering |
| [`api-and-interface-design`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/api-and-interface-design/SKILL.md) | Later | — | deprecation-and-migration |
| [`browser-testing-with-devtools`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/browser-testing-with-devtools/SKILL.md) | Later | — | — |
| [`ci-cd-and-automation`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/ci-cd-and-automation/SKILL.md) | Defer | — | debugging-and-error-recovery |
| [`code-review-and-quality`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md) | Pilot | `references/shared/agent-first-clis.md`, `references/shared/performance-checklist.md`, `references/shared/security-checklist.md` | constraint-driven-development, performance-optimization, security-and-hardening |
| [`code-simplification`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md) | Defer | — | — |
| [`constraint-driven-development`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/constraint-driven-development/SKILL.md) | Reference | `references/floor-guard.md`, `scripts/quality-gate.mjs` | ci-cd-and-automation, code-review-and-quality, interview-me, performance-optimization, security-and-hardening, test-driven-development |
| [`context-engineering`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/context-engineering/SKILL.md) | Reference | `references/shared/agent-first-clis.md` | — |
| [`debugging-and-error-recovery`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/debugging-and-error-recovery/SKILL.md) | Reference | `references/shared/agent-first-clis.md` | test-driven-development |
| [`deprecation-and-migration`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/deprecation-and-migration/SKILL.md) | Later | — | incremental-implementation |
| [`documentation-and-adrs`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/documentation-and-adrs/SKILL.md) | Reference | — | — |
| [`doubt-driven-development`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/doubt-driven-development/SKILL.md) | Later | `references/shared/orchestration-patterns.md` | code-review-and-quality, debugging-and-error-recovery, source-driven-development, test-driven-development |
| [`frontend-ui-engineering`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/frontend-ui-engineering/SKILL.md) | Later | `references/shared/accessibility-checklist.md` | — |
| [`git-workflow-and-versioning`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/git-workflow-and-versioning/SKILL.md) | Defer | `references/shared/agent-first-clis.md` | api-and-interface-design, code-review-and-quality, deprecation-and-migration, shipping-and-launch |
| [`idea-refine`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/idea-refine/SKILL.md) | Reference | `examples.md`, `frameworks.md`, `refinement-criteria.md`, `scripts/idea-refine.sh` | interview-me, spec-driven-development |
| [`incremental-implementation`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/incremental-implementation/SKILL.md) | Reference | `references/shared/definition-of-done.md` | git-workflow-and-versioning, test-driven-development |
| [`interview-me`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/interview-me/SKILL.md) | Reference | — | doubt-driven-development, idea-refine, planning-and-task-breakdown, source-driven-development, spec-driven-development |
| [`observability-and-instrumentation`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/observability-and-instrumentation/SKILL.md) | Later | `references/shared/observability-checklist.md` | debugging-and-error-recovery, performance-optimization, security-and-hardening, shipping-and-launch |
| [`performance-optimization`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/performance-optimization/SKILL.md) | Later | `references/optimization-patterns.md`, `references/shared/performance-checklist.md` | — |
| [`planning-and-task-breakdown`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/planning-and-task-breakdown/SKILL.md) | Reference | `references/shared/definition-of-done.md` | — |
| [`security-and-hardening`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/security-and-hardening/SKILL.md) | Later | `references/hardening-patterns.md`, `references/shared/security-checklist.md` | debugging-and-error-recovery, observability-and-instrumentation |
| [`shipping-and-launch`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/shipping-and-launch/SKILL.md) | Later | `references/shared/accessibility-checklist.md`, `references/shared/definition-of-done.md`, `references/shared/performance-checklist.md`, `references/shared/security-checklist.md` | observability-and-instrumentation |
| [`source-driven-development`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/source-driven-development/SKILL.md) | Reference | — | security-and-hardening |
| [`spec-driven-development`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/spec-driven-development/SKILL.md) | Later | — | api-and-interface-design, context-engineering, incremental-implementation, planning-and-task-breakdown, test-driven-development |
| [`test-driven-development`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/test-driven-development/SKILL.md) | Reference | `references/shared/testing-patterns.md` | browser-testing-with-devtools |
| [`using-agent-skills`](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/using-agent-skills/SKILL.md) | Defer | `references/shared/definition-of-done.md` | accessibility-engineering, api-and-interface-design, browser-testing-with-devtools, ci-cd-and-automation, code-review-and-quality, code-simplification, constraint-driven-development, context-engineering, debugging-and-error-recovery, deprecation-and-migration, documentation-and-adrs, doubt-driven-development, frontend-ui-engineering, git-workflow-and-versioning, idea-refine, incremental-implementation, interview-me, observability-and-instrumentation, performance-optimization, planning-and-task-breakdown, security-and-hardening, shipping-and-launch, source-driven-development, spec-driven-development, test-driven-development |

### Commands, agents and shared resources

Addy’s command families have three wrapper locations. The Claude command `plan` corresponds to `planning` in the TOML variants. Keep these wrappers out of the pilot so a command cannot quietly select an alternative implementation workflow.

| Command | Root | Claude | Gemini |
| --- | --- | --- | --- |
| /a11y | [a11y.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/a11y.toml) | [a11y.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/a11y.md) | [a11y.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.gemini/commands/a11y.toml) |
| /build | [build.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/build.toml) | [build.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/build.md) | [build.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.gemini/commands/build.toml) |
| /code-simplify | [code-simplify.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/code-simplify.toml) | [code-simplify.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/code-simplify.md) | [code-simplify.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.gemini/commands/code-simplify.toml) |
| /constraints | [constraints.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/constraints.toml) | [constraints.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/constraints.md) | [constraints.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.gemini/commands/constraints.toml) |
| /plan | [planning.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/planning.toml) | [plan.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/plan.md) | [planning.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.gemini/commands/planning.toml) |
| /review | [review.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/review.toml) | [review.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/review.md) | [review.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.gemini/commands/review.toml) |
| /ship | [ship.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/ship.toml) | [ship.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/ship.md) | [ship.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.gemini/commands/ship.toml) |
| /spec | [spec.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/spec.toml) | [spec.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/spec.md) | [spec.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.gemini/commands/spec.toml) |
| /test | [test.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/test.toml) | [test.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/test.md) | [test.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.gemini/commands/test.toml) |
| /webperf | [webperf.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/commands/webperf.toml) | [webperf.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.claude/commands/webperf.md) | [webperf.toml](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/.gemini/commands/webperf.toml) |

**Agent profiles** — [accessibility-auditor.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/accessibility-auditor.md), [code-reviewer.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/code-reviewer.md), [security-auditor.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/security-auditor.md), [test-engineer.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/test-engineer.md), [web-performance-auditor.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/web-performance-auditor.md)

**Shared reference originals** — [accessibility-checklist.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/accessibility-checklist.md), [agent-first-clis.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/agent-first-clis.md), [definition-of-done.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/definition-of-done.md), [observability-checklist.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/observability-checklist.md), [orchestration-patterns.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/orchestration-patterns.md), [performance-checklist.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/performance-checklist.md), [security-checklist.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/security-checklist.md), [testing-patterns.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/testing-patterns.md)

**Superpowers hooks** — [hooks-cursor.json](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/hooks-cursor.json), [hooks.json](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/hooks.json), [run-hook.cmd](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/run-hook.cmd), [session-start](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/session-start)

**Addy Osmani hooks and hook tests** — [SDD-CACHE.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/SDD-CACHE.md), [SIMPLIFY-IGNORE.md](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/SIMPLIFY-IGNORE.md), [sdd-cache-post.sh](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/sdd-cache-post.sh), [sdd-cache-pre.sh](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/sdd-cache-pre.sh), [sdd-cache-test.sh](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/sdd-cache-test.sh), [session-start-test.sh](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/session-start-test.sh), [session-start.sh](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/session-start.sh), [simplify-ignore-test.sh](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/simplify-ignore-test.sh), [simplify-ignore.sh](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/hooks/simplify-ignore.sh)

### Dependencies to verify before expansion

| Component | Dependency or assumption | Proposed check |
| --- | --- | --- |
| Matt’s ticket workflows | Project tracker setup, labels and publication rights | A draft must work without a connected tracker |
| Superpowers execution | Bash, Git, plan files, local helpers and sibling scripts such as `sdd-workspace` and `review-package` | Run from a clean checkout with the caller in a different directory |
| Addy’s accessibility audit | The helper uses npm tooling for axe and pa11y. Manual checks remain necessary | Check tool availability and report partial results if a tool fails |
| Live browser testing | Chrome DevTools MCP for the upstream workflow | Detect the actual browser capability before promising measurements |
| Review and challenge | Independent contexts, optional external tools and permission to make changes | Keep reviews read-only unless scoped otherwise. Disclose unavailable independent review |
| Host integration | Session hooks, plugin manifests and command aliases vary by host | Test one entry point with hooks disabled before adding host-specific packaging |

**Evaluation resources** — [Addy’s evaluation guide](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/evals/README.md) accompanies 26 case files. Compare trigger accuracy and observable behavior with the local scenarios. Review [Matt’s metadata checks](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/scripts/check-frontmatter.mjs) and [the Superpowers Codex packager](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/scripts/package-codex-plugin.sh) before writing equivalent utilities.

**License sources** — [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/LICENSE) · [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/LICENSE)
