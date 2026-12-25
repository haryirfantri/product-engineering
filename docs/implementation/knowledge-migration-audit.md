# Knowledge migration audit · PR #10

25 December 2026 · Review of the [frozen import](https://github.com/haryirfantri/product-engineering/commit/c7b3a216877ee691f41288c3cdb1221d02fab81e) and [pre-audit migration branch](https://github.com/haryirfantri/product-engineering/commit/e414c6747ec688b963a5b3ece6dc36ef0add1f5c).

**Accessible source fidelity confirmed.** Corrections in this review clarify authority, precedence and navigation. The original import remains intact in Git. No M4 judgment, release claim or integration result follows.

## Coverage and method

The audit enumerated the Space root and all descendants, including child Pages not linked directly from the overview. It reread each complete Page, all attached Markdown sources and Page comments. It used the manifest to resolve the destination independently of the original migration script.

| Source or check | Observed result |
| --- | --- |
| Page hierarchy | Root, five sections and 39 other Pages. 45 of 45 mapped to one file each. A final enumeration returned the same Page set and revision sequences. |
| Canonical Page content | 1,047 blocks, 486,870 UTF-8 bytes of full Markdown. Each Page's full text matched its ordered blocks. Titles, counts, sequences, source hashes and block IDs/text matched the import inventory and prior captures. |
| Imported files | 45 of 45 matched independently transformed source content at the frozen import commit. All headings, alternatives, evidence, tables, recorded decisions, plans, open questions and revision history were accounted for. |
| Space references | 427 converted links, including 46 links to eight distinct source block targets. Each local fragment points to the corresponding block content. |
| Attachments | 14 of 14 fetched again. Each original SHA-256 matched the manifest. Twelve exported files match byte for byte. The overview and file index differ only by documented private-address removal or Markdown line-break encoding. |
| Comments and presentation | No Page comment threads returned. Native table content is preserved in Markdown, while column widths and editor order metadata are outside the knowledge export. |
| Final branch navigation and structure | 71 Markdown documents checked, all documentation reachable from the repository README, 683 relative links including 46 fragment links resolved, and table columns and Git diff whitespace validated. |
| Decision and plan coverage | D001–D019 and P001–P008 present with their recorded reasoning and alternatives. The open six-entry redundancy question remains unresolved. |

Comparison added the Page title as a heading, mapped actual Space destinations to relative paths, retained the referenced block position with a local anchor, mapped the 14 attachment references, removed the private Library address while keeping the proposal name, converted two-space Markdown hard breaks to backslashes, and normalized terminal whitespace. Everything else was compared in order, including the pinned upstream URLs. No unsupported reconstruction or summary replacement of source reasoning was necessary.

The [source inventory](../archive/sources.md) now records the SHA-256 of each portable Page file at the import commit in addition to the source hashes. Recover an original imported record from any clone:

```sh
git show c7b3a216877ee691f41288c3cdb1221d02fab81e:docs/decisions/log.md
git show c7b3a216877ee691f41288c3cdb1221d02fab81e:docs/decisions/log.md | sha256sum
```

To repeat the source comparison, read the authoritative Page bodies and attachments, verify their source hashes and convert the links using the Page-to-file mapping and source block positions. Compare with the import hashes and inspect later edits separately. No private source IDs or raw traces need to be committed.

## Findings and corrections

| Finding | Correction |
| --- | --- |
| The D006 amendment retained the original rationale but its authority table omitted the current explanatory-document role and historical-record role. It also shortened exact package/adapter/configuration and discrepancy-handling requirements. | [D006](../decisions/D006.md) explicitly carries those boundaries forward, including source-of-truth precedence, semantic release review, mismatched artifacts, evidence gaps and versioned corrections. |
| The same-day D006 changes were traceable through prose but the original decision table could still be read as the governing Space rule after adoption. | The [decision log](../decisions/log.md) marks the earlier row as historical, links the conditional amendment and identifies each prior revision retrospectively. The original wording and prior acceptance remain available. |
| The implementation roadmap adds the knowledge review before M5, but the archived P004 execution sequence and P008 readiness instructions did not identify the extra prerequisite. | [P004](../planning/P004.md) and [P008](../planning/P008.md) now point to the separate migration review while preserving the original plan and all existing milestone prerequisites. |
| Several working documents sent readers to the old Space overview as primary navigation. | Their overview breadcrumbs now point to the [handbook](../README.md). The handbook distinguishes pre-implementation status statements from actual milestone evidence and retains direct archive access. |

The original source content was complete within the frozen import. The edits above resolve interpretation and navigation gaps in the amended branch. They leave the historical snapshots and recorded rationale intact.

## Remaining limits

The separately linked original `engineering-skills-proposal-live.md` version 3 after D005 was unavailable as a Page attachment, and the Page-scoped file search returned no copy of it. The maintainer elected to continue with accessible sources. Both historical references to the filename remain. No claim is made about the unseen file's contents, private conversations, editor revision streams or any restricted trial records. The audit compared external link text and destinations with the source, but did not crawl each pinned upstream file or rerun the pilot.

Review and merge remain separate actions. Space, PR #9 and issue #8 were not modified. M5 still requires independent M4 evidence review and adoption of the migration.
