# Knowledge migration · Before M5

**Separate documentation milestone · 25 December 2026.** Based on [main at M3](https://github.com/haryirfantri/product-engineering/commit/ca405359da7f30d1d90aabc913e7d9ae59010ed3). This review does not resolve M4 findings, start integration or change runtime behavior. M5 still depends on M4.

## What moved

The [import commit](https://github.com/haryirfantri/product-engineering/commit/c7b3a216877ee691f41288c3cdb1221d02fab81e) preserves the 45 current Page bodies, including 1,047 source blocks and the 14 attached Markdown files. The [source inventory](../archive/sources.md) records revision sequences, mapping and hashes. The [handbook](../README.md) is the reading guide.

- The [decision log](../decisions/log.md) retains D001–D019, alternatives, amendments and the original sequence of changes. D007 lives in the [discussion guide](../discussions/README.md).
- [Planning](../planning/README.md) contains P001–P008. [Design](../design/README.md) describes interaction and methodology. [Implementation architecture](../architecture.md) continues to describe packaging.
- [Engineering](../engineering/README.md) retains distribution, ownership and evaluation cases. [Research](../research/README.md) retains the pinned comparison and inventories. No upstream program was imported or run.
- The [open pilot question](../discussions/open-questions.md) about duplication among the six entries still requires baseline evidence.

## Fidelity and limits

All 427 Space link occurrences became relative links. Eight distinct block targets have explicit anchors. Attachment references now lead to the local historical copies. Page titles became headings and block boundaries became Markdown spacing. The second commit adds navigation, historical context, the authority amendment and checks. Read earlier status statements in their original context.

The original `engineering-skills-proposal-live.md` version 3 after D005 was a separate private Library link. Its body was unavailable as a Page attachment. Its name and place in the history are retained. Do not reconstruct it from later summaries. If supplied, review disclosure and checksum it before adding a historical copy. No Page comment threads were returned. This captures accessible content and recorded revision history, without a per-keystroke editor history, private chat transcripts, raw trial traces or account identifiers.

## Source audit

The [migration audit](knowledge-migration-audit.md) reread all accessible content and verified the import against the sources. It records additional authority and navigation corrections and the unavailable original proposal separately.

## Review and recovery

1. Compare the [inventory](../archive/sources.md) with the import commit. Follow a plan, decision amendment and evaluation case from a clean clone. Check content meaning separately from link integrity.
2. Review [D006 revision 3](../decisions/D006.md) and the earlier [Option C](../decisions/D006-history.md). Check for concurrent source changes before merging. Reconcile any differences explicitly.
3. On merge, maintain the accepted record in Git. Space remains intact. No automatic publication or two-way sync is configured.
4. Before merge, correct the branch or leave it unmerged. After merge, use a reviewed corrective PR preserving intervening work. If the authority rule needs reversal, record a superseding amendment and identify the source revision to restore before changing workflows.
