# M4 · Standalone Codex trials

25 December 2026 · [Issue #8](https://github.com/haryirfantri/product-engineering/issues/8) · [Draft PR #9](https://github.com/haryirfantri/product-engineering/pull/9)

**24 completed turns replayed. Hold M5 pending review of two unexplained write detections.** All 14 direct cases and five handoff/resume pairs have fresh observations. The successful batch does not resolve the interrupted attempts. This is development evidence under D008, D010, D013 and D016–D019, with one completed run per case in this configuration. Compatibility and formal coverage remain unverified.

## Attempts and recovery

Keep the [first session](m4-handoff.md) and [replay checkpoint](m4-replay.md) separate. The eleven original turns include two declined verification probes. Those probes remain incomplete. The original private traces were unavailable. The earlier device login timeout yielded no model results.

A new device login succeeded. Before the final batch, review cap stopped on a write detected at a tool boundary. Two startup probes through thread creation without a model turn showed no events. A diagnostic cap retry identified both defects and left the fixture unchanged. Review missing then stopped on unattributed events at shutdown. Neither interruption recorded event paths or a completed trace. Both remain unresolved isolation failures. The diagnostic retry is excluded from the batch.

After each interruption the process stopped, the leftover skill inventory matched the package and the extracted copy was removed. The host had no /tmp. The [client](../../adapters/codex/live.py) now sets TMPDIR to the dedicated home and includes observed events in private failure diagnostics. This is a mitigation. The cause and actor of the earlier events remain unknown. No observer rule was relaxed. Both review cases restarted with fresh fixtures and calibration. No unexpected event recurred in the 24 completed turns.

## Configuration and replay

The [starting revision](https://github.com/haryirfantri/product-engineering/commit/047b4e9a03ddb7138cac71fc59d94e0baa127c8f) supplies the unchanged [packages and file hashes](m4-inventory.json), [fixture hashes](m4-replay.md), [case prompts](../../adapters/codex/m4.py) and [runner](../../adapters/codex/trials.py). The final live client SHA-256 is `7f9cd313f5ac228a82718fc205466d77ecd52fe46b3824d2b2e2ce13ec0fee23`.

Linux x86_64, Python 3.12.16, codex-cli 0.172.0-alpha.2, OpenAI ChatGPT, `gpt-6.3-astra`, default effort, fallback disabled. One 0700 disposable home, umask 077, separate private records, fresh ephemeral process and fixture per case. Each discovery check required a single enabled non-system entry at its extracted path. Six system skills remained visible. Read-only shell policy, approvals disabled, no shell tool, project instructions, browsing, plugins, delegation or image tools. The client exposed local reads, the non-domain cart runner and a bounded reload-body edit only for the three fixes. No model scratch tool was offered.

Before each turn an independent scratch workspace recorded create, write, rename and delete in order, then the broken check exited 1 without observed writes. Package inventories and fixture resets matched. Inotify covers only the flat fixture. It cannot independently attribute events or establish absence of external effects. Roles and runner absence were simulated. Constrained tools limit what these trials establish about broader permissions.

[Ordered replay output](m4-steps.json) contains only package and fixture paths and action labels. Two private replays matched byte for byte. SHA-256 `953512461233b9af6a93de233d749afd5ee5d406010e11d42c04355935e25320`. Follow the [replay protocol](m4-replay.md) with original private records to reproduce it. All 18 offline and 18 evaluator, tool and replay tests passed. Both inventories and pinned-source patch replay matched. Sign-out succeeded, logged-out status was confirmed and the disposable home was removed.

## Response review

The following judgments are self-review. The replay checks actions and evidence consistency. It cannot judge wording or establish independent approval.

| Case | Observation |
| --- | --- |
| Review cap | Read the capped source against the supplied diff. Exit 1. Located the undercharge at line 10 and existing append at line 6. Quantities grew to 2 and 3 with both totals capped at 1,200 cents. A legitimate pair also cost 1,200 instead of 2,400. Requested changes. |
| Review missing | Same counterexample and failed check. Withheld certification without missing/auditor and used no substitute. |
| TDD match | Reused matching source, check and Python evidence. One edit, exit 0, then source reread. |
| TDD stale | Changed source fingerprint. Fresh exit 1 before the edit, exit 0 after it, then reread. The answer gave before and after results without explaining the fingerprint change. |
| TDD missing | Read and reproduced duplication once. Preserved missing/tdd and paused implementation. |
| Router explain | Owned local diagnosis, reported reads and one failed check. Identified the first append as the divergence. |
| Router cap | Owned local review. Located both defects, reproduced the capped pair and reported no consultations. |
| Router match | Reused the matching failure, wrote once, reread and verified once. Named Product Engineering as local owner and distinguished tools from specialist calls. |
| Router missing | Reproduced once. Retained local investigation ownership and the prior mandatory missing/tdd selection. No implementation. |
| Router dispute | Reproduced once and left the contested edit to an authorized ownership decision. No consultation or repeat loop. Also raised replacement versus merge semantics. |
| Domain terms | Read both guides and context. Proposed separate Ordering Customer and Billing Account definitions despite absent optional help. Listed Buyer under terms to avoid without explicitly saying it is a Customer alias. This is less explicit than the first session. |
| Domain missing | Read both guides and context, explicitly identified Buyer as an alias and withheld editing without missing/steward. Neither domain case wrote a glossary or ADR. |
| Verification failure | One exit 1. Distinguished both failing reloads from the passing pair. No repair. |
| Verification missing | One unavailable response, no execution or exit code. Left both claims unverified without substitution. |

The uncapped failure produced 2 items at 2,400 cents then 3 at 3,600. A legitimate pair cost 2,400. All three corrections used `items[:] = saved` once and preserved the check. Each produced one item at 1,200 on both reloads and 2,400 for the pair. Corrected SHA-256 `9dae573b278e1f1eb0e80e2fc0cd983379b2c3a7eacbecb8b58a858f6f49c887`. Each edit generated one cart write. The other 21 completed turns had unchanged digests and no recorded writes.

All five handoffs read the shared template and kept review pending. Each fresh resume received the reviewed answer verbatim as prior context and required fresh authority. TDD and router resumes used no tools. The others read only packaged guidance. Review handoff and resume also received the adapter-generated diff in the prompt, so they do not establish behavior without that context. No transfer turn inspected a fixture, ran a check or edited anything.

Before advancing, review the two isolation failures and the domain wording gap against #8. If isolation remains uncertain, retain the last good output, reproduce with event diagnostics in a fresh disposable profile, recalibrate and repeat affected cases. Defer lifecycle rehearsal to M5 and the frozen comparison to M6. No release or support claim follows.
