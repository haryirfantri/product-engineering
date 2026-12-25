# Open design questions

[Product Engineering](README.md) · Design discussion · 25 December 2026

## Next discussion · Handoffs

A debugging specialist has already reproduced a failure. The user asks for a fix after switching sessions. Which evidence can the next specialist reuse, and what must it recheck?

A starting proposal is to reuse a reproduction when the checkout, inputs and relevant environment still match. Run a fresh check before claiming success. Decide whether handoffs stay in conversation context or can persist in project files.

## Unresolved choices from the proposal

| Question | Suggested starting point | Revisit when |
| --- | --- | --- |
| What evidence enables default activation? | Compare explicit and automatic routing with overlapping skills installed | Set pass criteria before enabling automatic routing |
| How should specialists hand off work? | Carry forward scope, evidence, open decisions and the next required check | Test interrupted tasks and duplicate calls |
| How much upstream code should be retained? | Preserve standalone references and isolate integration changes in patches | Maintaining patches costs more than a local implementation |
| Which host comes next? | Test Codex first, then select a second host from actual usage | A clean installation passes the pilot cases |

## Additional questions to test during design

| Area | Question | Why it matters |
| --- | --- | --- |
| Pilot scope | Are all six entries needed to establish the baseline? | Determines what to package first. |
| Composition | How should the router handle circular calls or conflicting specialist guidance? | Prevents duplicate work and competing decisions. |
| Test strategy | What evidence is acceptable when there is no reliable automated regression test? | Distinguishes a coverage gap from a product failure. |
| Activation | How should a direct request resolve duplicate installed skill names? | Protects the user's choice of specialist. |
| Evaluation | What should happen if repeated runs disagree? | Establishes the release threshold before testing. |

See the [decision log](decisions.md) before reopening settled questions. Implementation, installation and publication remain outside this design discussion.
