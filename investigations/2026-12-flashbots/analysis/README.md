[Case](../README.md) · [Evidence register](../supplement/README.md) · [Data dictionary](../supplement/tables/README.md)

# How to check this edition

Use an unmodified checkout or extract the complete ZIP into an empty directory. From the repository root, run the following command using Python 3.9 or later.

```sh
python3 -IB investigations/2026-12-flashbots/analysis/verify.py
```

The program reads local files using the standard library. It does not import downloaded case material, run samples, make network requests or ask for wallet information. A nonzero exit means the check did not complete successfully. Some file managers add hidden files during browsing. Run the checker on a fresh copy.

## What it checks

1. **Contents.** Every regular file except the root Git metadata and the root checksum file must appear in the root manifest. The nested manifest covers the case. Unexpected extra files, changed bytes, missing files and symbolic links fail the check. Run it on a clean copy before adding personal notes.
2. **Original comparisons.** The checker recalculates the forum counts, block sizes, archive measurements, all 128 one-report-per-domain selections and the time and location controls.
3. **Additional comparisons.** It checks the archive totals, file-length conventions, distinct histories, sample denominators, directory controls, grouped scans, wallet categories and outreach totals. It verifies that the two Wiren Board rows share a single earlier observation, checks the earlier timestamp and the change in UTC calendar date for each forum and compares the two distinct forums with the historical count in the core table.
4. **Integrity versus attribution.** The matching values are expected results for this edition. A passing run shows that the files agree with the included digests and that the tables are internally consistent. It does not authenticate the original capture or establish who made a change. Check the source of the package before relying on its manifest or running any code.

## Calculations you can repeat by hand

**Forum references.** Sum `styles_before` and `theme_scripts_before` in [archive-pairs.csv](../supplement/tables/archive-pairs.csv) to obtain 274. Sum the later columns to obtain 288. Subtract nine new script references and five advertising stylesheet references. The result is 274. The ordered comparison also required the original reference lists, which are withheld.

**The Intervals timeline.** In the [five events](../supplement/tables/intervals-timeline.csv), subtract 561 seconds from 180,587 to get 180,026 seconds, or 50 hours and 26 seconds. The checker recomputes each interval from the reported times and compares the start and end minutes with the public warning as transcribed. It does not contact the site or authenticate the underlying logs.

**The two 71-second gaps.** The checker recounts the [relative times](../supplement/tables/timing-gaps.csv) described in the [timing method](../supplement/themes.md#recount-the-intervals). It includes ties in the total, requires positive intervals for the equal-gap count and checks all 13 offsets in the one window with two 71-second gaps. This tests the arithmetic of the released sample. The underlying site selection and absolute timestamps remain outside the checker.

**Wider sample.** The [hostname table](../supplement/tables/observed-page-hosts.csv) counts 61 reports. Group by opening file first. The remaining two rows are the portal with three later matches and one domain-only record. Every second-script report contains both later scripts. Counting its document 2 matches gives 13 reports on 12 hostnames. The [other five reports](../supplement/browser-comparison.md) match document 1 on five hostnames. Report identifiers, full URLs and live resources are excluded. The code checks arithmetic and internal consistency. It cannot authenticate the original scans.

**Public scan repeats through 11:52 UTC on 28 December.** In [later-scans.csv](../supplement/tables/later-scans.csv), multiply `reports_per_host` by `hosts` and sum by day. Each date yields seven reports across six hostnames. Among rows with two reports, only one has a count in both page columns. The exact cause of the variation is unknown.

To compare a static file you already hold, use its byte count and SHA-256 value against the [fingerprint definitions](../supplement/tables/README.md). There is no reason to visit a forum, request an outside resource, submit a site to a scanner or execute a captured file.

The [MIT licence](LICENSE) covers the verification program. [Rights for the reporting and illustrations](../../../LICENSE) are separate.
