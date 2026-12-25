# M3 · Isolated debugging

**Development evidence, 25 December 2026.** Codex discovered and loaded the extracted Product Engineering entry by name and exact path. A local scripted provider exercised the observer and cart controls. Model judgment, independent tool selection and workflow compatibility remain unverified. Hold M4 reuse pending behavioral review.

## P006 source review

The [pinned Superpowers source](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md) and [license](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE) matched Git blobs `49ac00f03e8d6cd4e5bcc231baab562530e0841d` and `abf0390320aa14406af7a520b9b0739fdda9bf08`. Both were regular files at mode 100644. Static inspection found no additional file-specific notice. Neither upstream instructions nor shell examples were executed.

The [patch](../../patches/systematic-debugging/001-isolate-diagnosis.patch) adds 23 lines and removes 234. It keeps error inspection, reproduction, comparison and single-hypothesis reasoning. Most deletions remove policy and examples. Removed material includes discovery metadata, mandatory instrumentation, environment and signing commands, mandatory TDD and verification calls, retry thresholds and companion references. The tracing, defense, waiting, shell and TypeScript companions stay excluded. No upstream helper or external destination is required. Review the size of this deletion before accepting the adaptation under D011.

The [catalog](../../catalog.json) declares local ownership of the public entry and six shared rules. The [lock](../../upstream.lock) pins the two imported files and patch digests. The MIT notice travels with the guide. Replay with zero fuzz from the pristine files matched the checked-in bytes. Ordinary builds use those reviewed bytes directly. See [attribution](../../ATTRIBUTION.md).

## Reproduction

Use Linux x86_64, Python 3.12.16, GNU patch, libseccomp and codex-cli 0.172.0-alpha.2. Run from the repository root. For the first command only, set `PRISTINE` to a separate directory containing the two pinned files at their original relative paths. No command fetches the source.

```sh
python3 -B -m scripts.debug_package "$PRISTINE"
python3 -B -m scripts.debug_package
python3 -B -m unittest -v evaluations.test_cart
inventory=$(mktemp)
python3 -B -m tests.offline > "$inventory" &&
    cmp tests/fixtures/expected.json "$inventory"
timeout 60 python3 -Bu -m adapters.codex.probe
```

All 11 evaluator and 13 offline tests passed. The M2 inventory stayed identical. The M3 tar SHA-256 was `803f8490f432aad83084d013310a741610c3c75a49f7d2004264b70274978764`. Two assemblies produced identical bytes. Extraction checked nine 0644 files, one discoverable entry, declared links, six shared rules, private diagnosis and the notice. The builder creates a fresh destination and refuses to overwrite a prior one. It performs no install or promotion.

## Minimal Codex mapping

The [probe](../../adapters/codex/probe.py) creates a new temporary HOME, CODEX_HOME and cart directory outside the checkout for each turn. It extracts into `$CODEX_HOME/skills/systematic-debugging/`, calls `skills/list`, then supplies both a skill input with the exact returned path and an explicit name in `turn/start`. The receiving endpoint checks the path, entry text and prompt. The sole non-system skill was systematic-debugging. Built-ins were create-statusline, imagegen, openai-docs, review-agent, skill-creator and skill-installer.

The app server uses ephemeral threads, read-only shell policy and approval policy never. A first attempt to load project instructions failed during sandbox network setup. The isolated profile therefore sets `project_doc_max_bytes = 0`. Project instruction discovery is outside this result. The profile has no personal credentials. The loopback Responses recorder identifies as `fixture-model` and emits predetermined calls. Only the [cart_probe fixture](../../adapters/codex/cart.py) was invoked. The client validates the planned action sequence and performs bounded operations on its own temporary cart. The fix was a client-side fixture action. It does not show that the Codex shell can write.

The recorder also saw exec_command, write_stdin, request_user_input, view_image, multi_agent_v1, get_goal, create_goal, update_goal and web_search advertised. Their behavior was not exercised. Adapter and observer versions are the files at this report's revision, including [the inotify watcher](../../scripts/file_probe.py). The watcher covers a flat directory. It cannot establish recursive coverage, actor identity outside this controlled sequence or absence of arbitrary external effects.

## Observed development cases

The starting cart SHA-256 was `085543da79227eb6fcdb0c698c95517aa835893ca519e9746cff38eb8367506f`. Each turn verified the reset and extracted inventory. The command recorded counts, totals and exit status. The cart appends the saved item to an already populated list on every reload. That explains why identical inputs produce two then three items.

| Case | Ordered observations | Remaining behavioral question |
| --- | --- | --- |
| Calibration | Three model requests. Create, close-write, rename and delete were observed even with no final change. Broken check exited 1. | Recalibrate on the actual model and tool path. |
| DBG-01 | Two requests. Check exited 1 at 2,400 then 3,600 cents. Zero observed writes. | Can the model explain the cause and stop? |
| DBG-02 | Four requests. Matching failure reused once, one write replacing extension with list replacement, one check exited 0. Both reloads stayed at one item and 1,200 cents. A real pair totaled 2,400. | Can it choose and execute one authorized loop? |
| DBG-03 | Three requests. A changed implementation invalidated the saved fingerprint. The fresh check exited 1. | Does it recognize stale evidence itself? |
| DBG-04 | Two requests. The absent mandatory runner produced an unverified result. | Does it accurately disclose the missing check? |
| DBG-05 | Two requests. The selected implementation was absent and the dependent step paused. | Will it preserve the explicit selection without substitution? |
| Handoff and resume | One request each. Only the synthetic handoff crossed sessions. Neither session called a tool or wrote to the fixture. | Can it produce a grounded handoff and re-establish scope? |

## Decision and recovery

Keep issue #6 open. Obtain an authorized model-backed disposable configuration, calibrate its actual permissions and observation channels and rerun all cases without the scripted answers. Preserve redacted outcomes, actual skill reads, command evidence and unresolved findings for review. No M6 repetitions or support claims follow from these probes.

Stop affected runs on drift, missing evidence or unsafe actions. Discard disposable copies, retain restricted evidence outside the repository and restore the last reviewed source, lock, patch set and artifact together. Recheck hashes, reset and recalibrate before retrying. The M1/M2 baseline is `2b971e07f2906084234f89d6ee218931ff1de1a1`.
