# M2 · Offline package comparison

Run from the repository root on Linux x86_64 with Python 3.12, glibc with renameat2, and libseccomp.so.2.

```sh
inventory=$(mktemp)
python3 -B -m tests.offline > "$inventory" &&
    cmp tests/fixtures/expected.json "$inventory"
```

The launcher denies socket creation and connection in its own process before importing the builder. It verifies enforcement and fails closed. It creates no persistent filter. All inputs and outputs live in fresh temporary directories. No installation, publishing or networked import occurs.

## Comparison record

M0 base `015663f0d5f383c87b602662987e196f4d71baae`. Use this report's Git revision for the builder, [synthetic catalog generator](fixtures/synthetic.py) and tests. Generator SHA-256 `4266bd3fabfad3d2f43287dcd017db625e8a77271381daff8b2e2fc70654ed4a`. No upstream lock or real pins apply.

On Python 3.12.16 all nine tests passed. Two clean input trees produced identical normalized files. The [per-entry inventory](fixtures/expected.json) records each relative path, SHA-256 and mode for both formats. Its SHA-256 is `17b6703710bdc5fcd7c0b7228ca9a23676dc4d0f2dbb8fc5a9487dfefd710672`. Compare extracted contents, not tar timestamps.

| Probe | Observed |
| --- | --- |
| Assembly | Six collection entries, one per standalone. Each included one synthetic notice and the four common rules. Every mode was 0644. |
| Extraction | Both copies of each entry were archived and extracted separately. Debugging resolved its helper and guide without siblings. |
| Handoff | All six changed. |
| Review | Router, TDD, debugging and code review changed. |
| Test-first | Router, TDD and debugging changed. |
| Private guide | Only debugging changed. Removal eliminated the guide from both forms. |
| Exclusions | Optional calls and tool changes left files unchanged. Stray entry, trace, patch and environment inputs stayed out. |
| Rejection | Unknown and duplicate IDs, required cycles, missing or blank notice, missing input, path escapes, symlinks, collisions, unexpected entries, undeclared and dangling reads, extra hook and stale copy all failed before promotion. |
| Recovery | Before and after inventories of the last good output matched on each rejection and on a simulated exchange failure. No staging directory remained. |

The resolver rebuilds all six from scratch and compares changed consumers. Its fixture grammar supports package-root Markdown targets and explicit READ lines only. It does not analyze arbitrary helper programs. Use a single writer and a dedicated disposable dist directory. Correct invalid declarations and rerun both builds. Never promote after a failed comparison. Real import review, installation, runtime capability checks and behavior remain separate work.
