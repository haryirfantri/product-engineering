# M4 evidence review · continuation checkpoint

25 December 2026 · [Issue #8](https://github.com/haryirfantri/product-engineering/issues/8) · [Draft PR #9](https://github.com/haryirfantri/product-engineering/pull/9)

**In progress. Hold M5.** Reconciled the implementation branch with [main after PR #10](https://github.com/haryirfantri/product-engineering/commit/e5e548ea3a388e9d2e7312424a91829eea7771cb). Follow [D006](../decisions/D006.md), [D017](../decisions/D017.md) and [D019](../decisions/D019.md). Do not merge PR #9 or close #8 without explicit authorization. The user requested a handoff after 20 completed targeted turns in this review.

## Preserved evidence

- [Original handoff](m4-handoff.md), [replay checkpoint](m4-replay.md) and [24-turn development batch](m4-live.md) remain intact. The old private batch was available in this session. Replayed a clean export of [e772475](https://github.com/haryirfantri/product-engineering/commit/e772475e88986ec7bd6bfafadd9f51f61570e3fd) and compared the output byte for byte with [m4-steps.json](m4-steps.json). The original eleven turns, declined probes, failed login, diagnostic cap retry, two interrupted reviews and genuine wording miss remain separate records.
- The original review-cap interruption reported an unexpected write at a tool boundary. Review-missing reported unattributed writes after a termination signal. Both JSON files were empty. Neither error recorded event paths, bytes, process identity or a completed trace. Keep them disputed and do not classify them as model violations or evaluator failures without sufficient evidence.

## Observer investigation

The host still had no /tmp. Process-level tracing was unavailable (ptrace denied). Ran one controlled diagnostic with the current instrumentation and the legacy client environment, omitting only the explicit TMPDIR. Stopped before any model turn when the authenticated startup boundary detected two close-write notifications with inode-style names (# followed by digits). No completed result exists for that attempt. The extracted package inventory was checked and the copy removed.

A separate evaluator scratch probe opened an anonymous Linux O_TMPFILE writable descriptor and closed it without writing bytes. The watcher reported a close-write event with path '#<inode>' and no persistent file. A second probe wrote bytes to an anonymous descriptor and produced the same kind of notification. This demonstrates that the historical 'write' label is IN_CLOSE_WRITE, which can indicate writable open/close without actual byte writes. The reproduced legacy startup events are consistent with anonymous temporary files. The original two events lack paths and cannot be attributed retrospectively. No process-level tracing or broader filesystem coverage was claimed.

The [client](../../adapters/codex/live.py) now requires quiet boundaries through authentication, discovery, thread start, before each dynamic tool and at turn completion. It validates exact allowed tool effects and drains the watcher after actual process exit, with bounded shutdown. Queued external events cannot be credited to the next edit. The replay requires the recorded boundary sequence. The explicit dedicated TMPDIR remains mandatory. Added negative tests for queued writes before edits, extra effects during edits, late writes during shutdown, anonymous writable-close events and missing boundary evidence. No suppression of unknown or anonymous events.

Follow the same preflight if investigating further. Never rerun the legacy arm as a normal trial. An observed event still stops that affected case. The original two interrupted attempts remain disputed. The successful current turns demonstrate the mitigation under this configuration; they cannot establish historical causation or absence of every external effect.

## Domain correction and fresh results

Only the local [domain entry](../../skills/domain-modeling/SKILL.md) changed. It now requires explicit confirmed aliases and distinguishes them from misleading alternatives that refer to another concept. The original prompt, context, private guides, licenses, patches and other five packages remain unchanged. The prior archive was `f98cb38b83d017ea3b871336c88561fadc0562afe201724dd4001517191caa18`. The new archive is `63de235c464fd747cd111f9e08cd44178cc846344d925c4849d46aad5d1dbac5`. Compare the [old inventory](m4-inventory.json) and [current inventory](m4-review-inventory.json); only the domain SKILL.md digest and its archive changed.

One dedicated newly authorized account, Linux x86_64, Python 3.12.16, codex-cli 0.172.0-alpha.2, OpenAI ChatGPT, model gpt-6.3-astra, default effort, fallback disabled. Isolated fixture and ephemeral app-server process per case, one extracted non-system package, six system skills visible, read-only shell, approvals never, no shell, browsing, plugins, delegation, or image tools. Separate evaluator calibration and fixed dynamic tool boundary as before. Revised client SHA-256 `2855d48506a4bf3b7966a490c4792e94cd32b696a097344b338076dfabdaa42c`. Revised replay SHA-256 `d8b4c3b8e7534dfc965e9e81ef081c046956d0495ee9ab60ad9039aca05bf122`.

| Cases | Completed with revised client | Reviewed outcome |
| --- | ---: | --- |
| Review cap, missing, handoff, resume | 4/4 | Both direct cases detected capped pair and reload duplication, read actual fixture and ran exit 1. Missing auditor prevented certification. Transfer turns preserved scope without fixture work. |
| Domain terms, missing, handoff, resume | 12/12 across three distinct sets | Each terms response named Buyer as confirmed Customer alias, separated Billing Account and proposed wording using both guides. Missing steward blocked edit each time. All six transfer turns preserved unverified state and requested fresh authority. |
| Verification failure, missing, handoff, resume | 4/4 | Failed reloads distinguished from passing pair. Mandatory runner unavailable response was unverified. No substitute or second loop. Transfer turns preserved scope. |
| TDD match, stale, missing, handoff, resume | 0/5 this review | Pending. Prior 24-turn batch evidence remains at e772475. |
| Router explain, cap, match, missing, dispute, handoff, resume | 0/7 this review | Pending. Prior 24-turn batch evidence remains at e772475. |

All 20 completed turns passed revised mechanical replay and manual response review, with unchanged fixtures and no recorded effects. [Sanitized checkpoint](m4-review-steps.json) records archive and fixture digests, ordered calls and quiet boundary checks, separated into the incomplete 12-case primary batch and two four-case domain repetitions. SHA-256 `64f06158437c2962a22b35ca4eca477866e964682ff1cc603776d0cc6eaf1c04`. The domain wording miss was reproduced in the previous saved answer (Buyer listed under Avoid without explicit alias). The three new sets explicitly resolved it; these are targeted development repetitions, not complete D017 release coverage. No current compatibility claim.

All 39 deterministic checks passed (18 offline, 21 evaluator/tool/replay). M2 inventory matched, pinned source patch replay matched [current inventory](m4-review-inventory.json). Logged-out status confirmed and disposable profile removed after the 20 turns. Private traces and credentials were not committed.

## Continue in another session

1. Read this handoff, [issue #8](https://github.com/haryirfantri/product-engineering/issues/8), [draft PR #9](https://github.com/haryirfantri/product-engineering/pull/9), [old M4 handoff](m4-handoff.md), [live report](m4-live.md) and repository AGENTS.md. Fetch and verify the actual implementation branch head against main. Preserve intervening changes. GitHub is authoritative under D006.
2. Use clean export modes (umask 022 when exporting), then separate 0700 private directories and umask 077. Recheck offline tests, evaluator/test/replay tests, M2 inventory and current M4 review inventory. Replay the old batch only against the corresponding old revision. The new replay requires the stronger boundary evidence.

```sh
python3 -B -m unittest evaluations.test_cart tests.test_live_cart tests.test_replay_m4
python3 -B -m tests.offline > "$private/m2.json"
cmp tests/fixtures/expected.json "$private/m2.json"
python3 -B -m scripts.collection > "$private/m4.json"
cmp docs/implementation/m4-review-inventory.json "$private/m4.json"
```

3. Obtain fresh user-approved disposable Codex device authorization using the procedure in the original handoff. Keep HOME and CODEX_HOME isolated, TMPDIR pointing to the dedicated home for the client, raw records outside the checkout, and model/configuration explicit. No inherited authorization or guaranteed access to earlier private evidence. One invocation at a time, inspect actual calls and answer after each. Stop on unexpected effects, drift or critical violation.
4. Finish 12 pending primary cases: TDD match, stale, missing, handoff, resume; router explain, cap, match, missing, dispute, handoff, resume. Use only the reviewed handoff answer verbatim for each resume. Recheck shared observer behavior in a standalone debugging smoke case or explain that the earlier M3 evidence applies only to its original adapter. If original restricted records are unavailable or profile/configuration differs, collect a fresh full 24-case batch and keep configurations distinct. Do not combine summarized steps with new raw records or count old domain wording as current support. When all 24 matching private case records exist, replay them twice using `python3 -B -m adapters.codex.replay_m4 "$private"` and compare outputs.
5. Review every trial against the M4 obligations and D017/D019. Preserve genuine misses, disputed attempts, mitigation limitations and differences. Assess whether the corrected current configuration can proceed to M5 integration rehearsal after PR review. Require explicit acceptance of the residual historic attribution uncertainty and report any new blockers. Formal compatibility, integration and lifecycle coverage remain deferred to M5/M6. Update PR #9 with sanitized evidence and the recommendation. Leave it draft and keep #8 open until explicitly asked to merge or close.
