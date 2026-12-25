# Vision

[Product Engineering](../archive/space-overview.md) / [Design](README.md) · Design discussion · 25 December 2026

## Recommendation

Build a single, independently installable collection. Keep one local entry point, `product-engineering`, and give each engineering decision one owner. Start by testing whether the agent can follow a request from clarification through verification without asking the same question twice or taking an unrequested action.

## Portability across models and harnesses

Keep the engineering methodology independent of any model, provider or harness. Codex is the first development and test environment. Claude models, Claude Code, Antigravity and other environments are intended targets. Compatibility must be demonstrated for each tested configuration. An engineer should be able to switch models or move a task to another harness without rewriting the workflow, losing its scope or repeating an investigation solely because the environment changed.

## What a user should experience

An engineer can ask for a diagnosis, a review, or a complete change in ordinary language. The agent carries earlier answers and evidence forward. A direct request for one specialist stays focused on the requested outcome.

## What success looks like

A small edit takes little ceremony. A one-line change to tenant permissions receives deeper checks. In both cases the agent explains what it verified and flags missing evidence. The [pilot scenarios](../engineering/evaluation.md) make those expectations observable.

## Scope

The collection should work from one checkout and retain upstream attribution. It should avoid competing startup workflows, repeated interviews, duplicate test loops and unsolicited publication. The [architecture](architecture.md) describes how the router and specialists share responsibility.
