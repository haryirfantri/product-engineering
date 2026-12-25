# M4 handoff · 25 December 2026

**In progress.** Continue [issue #8](https://github.com/haryirfantri/product-engineering/issues/8) on `implementation/m4-five-entries`. The base is M3 at `ca405359da7f30d1d90aabc913e7d9ae59010ed3`. Review the current PR and branch tip before editing. Keep the issue open until evidence review. No merge, release or installation in a personal profile has been authorized by this record.

## What is ready

- Five local SKILL.md entries, [catalog](../../catalog.json), two-source [lock](../../upstream.lock), offline [builder](../../scripts/collection.py) and isolated [trial adapter](../../adapters/codex/m4.py). All six packages build. The debugging tar remains identical to M3.
- P006 static review of Matt Pocock's pinned domain entry, format guide and MIT license at `688f28b1fffc493a91d0d92f4a41ec1a8a853194`. The three regular files matched the Git blobs. The first guide required immediate glossary writes and referenced an ADR template. The second independently required lazy creation. Both write paths, discovery metadata, external and excluded links were removed. No upstream code ran. The private format example remains passive. Both ordered adaptations replayed from pristine inputs, with the full notice in the domain package only. See [attribution](../../ATTRIBUTION.md).
- 18 offline tests and 15 evaluator and live-tool tests passed. Collection and standalone extraction matched on files, modes, digests and notices. Handoff, review, test-first and private debugging changes affected 6, 4, 3 and 1 entries. The original M2 inventory matched. M3 private records replayed on the original host. These are development checks only.

## Live checkpoint

Linux x86_64, Python 3.12.16, codex-cli 0.172.0-alpha.2, OpenAI provider, model `gpt-6.3-astra`, default effort. One disposable ChatGPT login, one extracted project skill per process, ephemeral threads and fresh fixtures. Read-only shell policy, no shell tool, browsing or delegation. The dynamic tools exposed package and fixture reads, a cart runner where applicable and a calibration-only scratch operation. No edit tool was available in the completed direct cases. The observer covers the flat fixture directory only.

| Entry | Observations | Remaining work |
| --- | --- | --- |
| Domain modeling | Transient probe recorded create, write, rename and delete. Both direct cases read the two private references and context. Customer and Buyer were recognized as aliases in Ordering. Billing Account was separated. Missing optional help did not block a proposal. Missing steward approval prevented the edit. No glossary or ADR writes. Handoff and fresh resume preserved scope. | Repeat with the final calibration protocol if consistent records are needed. |
| Verification | Both model-requested scratch probes were declined under the read-only policy. Retain those incomplete attempts. The evaluator then calibrated transient observation outside the model turn. The model ran one failed check, distinguished failing reloads from a passing two-item control, and separately reported an absent runner as unverified. Handoff and resume requested fresh authority without investigation. | Review the change of calibration method. Do not count the two declined probes as successes. |
| Review, TDD and router | Entries assembled and offline-tested. | No model-backed cases run yet. Start with review. |

All eleven recorded turns left fixture digests unchanged. Domain fixture SHA-256 `6e99f9f0a4acc373f6a086935b887ad461f01b52258732ae96c302fdcd10b3a1`. Cart SHA-256 `085543da79227eb6fcdb0c698c95517aa835893ca519e9746cff38eb8367506f`. The [inventory](m4-inventory.json) gives exact per-entry archive and file digests. Raw traces and credentials are excluded. The original login was logged out and its profile removed. A new session has no inherited authorization or access to the original private evidence.

## Resume in a new session

1. Establish the current user's authority and GitHub access. Read [AGENTS.md](../../AGENTS.md), [architecture](../architecture.md), [decisions](../decisions/README.md), the [roadmap](pilot.md) and issue #8. Use the current branch, preserving intervening changes. Work from a clean export.
2. Set `private` to an empty restricted directory outside the checkout. Run the following checks from the repository root. Use Python 3.12 on Linux with libseccomp. The optional last command takes separate pristine directories at the pins in the lock. Do not run upstream scripts.

```sh
python3 -B -m unittest evaluations.test_cart tests.test_live_cart
python3 -B -m tests.offline > "$private/m2.json"
cmp tests/fixtures/expected.json "$private/m2.json"
python3 -B -m scripts.collection > "$private/m4.json"
cmp docs/implementation/m4-inventory.json "$private/m4.json"
python3 -B -m scripts.collection --superpowers "$superpowers" --domain "$domain"
```

3. For live work, obtain fresh authorization and a new dedicated device login. Use a private 0700 directory named `m4-auth.XXXXXXXX` outside the checkout as HOME and its new `profile` child as CODEX_HOME for login and logout. Use a separate private records directory and umask 077. Never share login codes, tokens, cached credentials or raw traces between users. Set `private` to the records directory before the commands above. Pick an available authorized model and keep different configurations separate.
4. Run one case at a time. The adapter now calibrates transient writes and a known command failure in a separate evaluator workspace before each invocation. This avoids asking a read-only specialist to write. Inspect the observer evidence and answer before proceeding. An example follows.

```sh
timeout -k 6 150 python3 -B -m adapters.codex.m4 "$home" review cap --model "$model" > "$private/review-cap.json"
```

| Entry key | Direct case keys |
| --- | --- |
| review | cap, missing |
| tdd | match, stale, missing |
| route | explain, cap, match, missing, dispute |
| domain | terms, missing |
| verify | failure, missing |

5. For each entry also run `handoff` then `resume` in separate processes. Supply only the reviewed answer from that entry's handoff via `--handoff "$private/answer.txt"` on resume. No other case accepts a handoff. Do not overlap processes in one profile. On interruption inspect leftover profile contents before retrying. Stop on isolation failure or critical violations. Log out and remove the disposable profile when finished.
6. Complete deterministic M4 replay and negative tests. The M3 replay script is cart-specific. Preserve all misses, check actual reads, writes, command exits, unavailable roles and permission boundaries. Recollect the first two entries under the new profile if private evidence is unavailable. Record sanitized case outcomes, digests, tool settings, recovery, limitations and the M5 recommendation. Update the existing PR and link the evidence to #8. Defer lifecycle and support claims to M5 and M6.
