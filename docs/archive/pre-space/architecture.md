# Router and specialist responsibilities

[Product Engineering](README.md) · Design discussion · 25 December 2026

## Accepted behavior · [D001–D002](decisions.md)

### 1. Hybrid activation

During the pilot, invoke `product-engineering` explicitly to start a coordinated workflow. Users can also name a specialist directly. In the intended release, Product Engineering becomes the default methodology for relevant engineering requests. Direct specialist invocation remains available. Unrelated requests stay outside the workflow.

### 2. Hybrid orchestration

**Skills can compose freely within the user’s authorized scope.** The router coordinates the overall workflow and transitions between phases. A specialist owns its discipline and may consult other skills while doing its work. Calling a skill grants no additional authority.

A direct request selects the starting specialist. The requested outcome determines where work stops. For example, a specialist investigating duplicate charges can consult TDD guidance to identify what would reproduce the failure. A diagnosis request ends with findings and supporting evidence. If the user requested a fix, the router coordinates implementation and verification using the same reproduction. The user need not repeat the request.

## Proposed handoff

Pass the requested outcome, authorization limits, decisions already made, evidence collected and remaining checks to the next specialist. For example, a failing checkout test can become the starting point for TDD. The receiving specialist should check whether the evidence still applies before repeating the investigation.

How to resume interrupted work remains [open](open-questions.md). See the [pilot roles](skill-catalog.md) and the [audit of state and handoffs](infrastructure-audit.md).
