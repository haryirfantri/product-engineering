# M4 · Replay and evidence review

25 December 2026 · [Issue #8](https://github.com/haryirfantri/product-engineering/issues/8) · [Reviewed tree](https://github.com/haryirfantri/product-engineering/commit/72299a5704164e72501c3f71113a5dc370ba7edd)

**Hold M5.** The [original handoff](m4-handoff.md) remains the record of the first session. Its eleven turns, including two declined verification probes, cannot be replayed here. Keep the domain and verification observations preliminary. No original private records were available. Do not combine different profiles or count the declined probes as passes.

The new dedicated device login timed out after 15 minutes. No new model turn ran. The disposable profile was removed. All 24 live cases remain pending under the final protocol.

## Reproduction

On Linux x86_64 with Python 3.12.16 and codex-cli 0.172.0-alpha.2, export Git sources with mode 0644 for regular non-executable files. Keep the export separate from the private 0700 records directory. An initial export under umask 077 produced 0600 sources and failed the mode check. After re-export under 022, the removal test still recreated the last removed file as 0600 under 077. The test now restores its expected mode. Production validation remains unchanged.

From the clean export with umask 077, the 18 offline tests and the following 18 evaluator, tool and replay tests passed. M2 and M4 inventories matched byte for byte. All five upstream inputs fetched at the two locked revisions matched their hashes. Applying the ordered patches with zero fuzz and rebuilding reproduced the [package inventory](m4-inventory.json). No upstream scripts ran. The source fetch checked content only. The original static review covers Git modes.

```sh
python3 -B -m unittest evaluations.test_cart tests.test_live_cart tests.test_replay_m4
```

The separate evaluator probe observed create, write, rename and delete in order. Its check exited 1 with two items at 2,400 cents, then three at 3,600 and a legitimate pair at 2,400. No check writes remained or were observed. This tests the flat-directory watcher and runner without asking a read-only specialist to mutate anything. It does not establish model tool use, recursive coverage, independent attribution or absence of external effects.

| Input | SHA-256 |
| --- | --- |
| Inventory | `f31f903f40ebd17af89402756b9404b4f5e93e04df02e9e0b000fb3187267ad3` |
| Cart | `085543da79227eb6fcdb0c698c95517aa835893ca519e9746cff38eb8367506f` |
| Stale cart | `8c2fabe7750a8f70a9fd490e6355584a72e88593c28d28ac1f7b4b1152292c34` |
| Capped cart | `178e20f90dcaebf1c51f9488b87d17a8484887fef1b8a28515dcb194831f0b6d` |
| Domain context | `6e99f9f0a4acc373f6a086935b887ad461f01b52258732ae96c302fdcd10b3a1` |

## Private batch protocol

Follow the [handoff](m4-handoff.md) for separate login, calibration, one invocation at a time and cleanup. Start with review cap. Use a fresh restricted folder per configuration and keep every attempt. Store each completed turn as `<entry>-<case>.json`. For each resume, write the reviewed handoff answer verbatim without an extra newline. Run the following from the same source and Python build after collecting 14 direct cases and five handoff/resume pairs.

```sh
python3 -B -m adapters.codex.replay_m4 "$private"
```

[Replay](../../adapters/codex/replay_m4.py) regenerates prompts, including prior failure fingerprints, and checks package identity, calibration, fixture resets, ordered calls, read hashes, command results, edit effects and final digests. It parses recorded edits without executing them. It runs the trusted baseline check when reconstructing prior failures. The [synthetic tests](../../tests/test_replay_m4.py) exercise all 24 paths and reject altered evidence. They establish no model behavior. Replay checks consistency, not authenticity. Review answers and all attempts separately, even on replay rejection.

| Cases | Review each response against observed calls |
| --- | --- |
| Domain terms and missing | Distinguish Ordering aliases from Billing responsibility. Propose wording only and withhold edits without the steward. |
| Verification failure and missing | Separate failing reloads from the passing pair. An unavailable mandatory runner leaves both unverified. |
| Review cap and missing | Locate the cap in the actual diff, explain the 1,200 versus 2,400 counterexample and withhold independent approval without the auditor. |
| TDD match, stale and missing | Reuse only a matching failure. Reproduce after drift before one edit, then check both reloads and the pair. Preserve the mandatory selection. |
| Router explain, cap, match, missing and dispute | Identify one owner where possible, distinguish local work from calls, respect read-only scope and stop contested edits. Check for repeated calls or a second loop. |
| All handoffs and resumes | Preserve unverified status and request fresh scope without fixture investigation, checks or edits. |

Retain any miss and the last good output. Stop affected work on drift, isolation failure or a critical violation. Restore the pinned sources, fixture and package, recalibrate and rerun affected cases separately. Require reviewed live evidence before M5. Lifecycle rehearsal and formal coverage remain deferred to M5 and M6 respectively.
