[Case overview](../README.md) · [Methodology](../methodology.md) · [Offline checker](../analysis/verify.py)

# Evidence guide

The [two address histories](../supplement/themes.md#two-histories-and-a-shared-compiled-portion) explain the archived Roon file and the matching Wiren Board fingerprint. The [timing table](../supplement/tables/earlier-versions.csv) contains two rows for Wiren Board because we checked two hostnames. We count that forum once.

These 16 CSV files contain grouped observations. Twelve preserve the 26 December comparison. Four add evidence reviewed on 27 December. A row can represent several reports or several domains. The same underlying records appear in different comparisons. Do not add the row counts across tables. The file comparison includes the corrected historical count of two. The 28 December scan and outreach follow-up is separate from these tables. It covers seven public scans of other sites and updated correspondence.

## What readers can verify

| Evidence | What the public files support |
| --- | --- |
| Wider forum evidence | Count input hostnames, check aliases and compare the two groups of scripts. The table omits site names. The [case overview](../README.md#the-ten-forums) lists the ten forums separately. |
| Flashcam file | Compare a separately preserved copy with the length and SHA-256 below. The original bytes and capture log are withheld. |
| Forum changes | Recompute filename overlap, stylesheet timing, page totals and block sizes, then compare the results with the reported losses. |
| Outside archive | Count saved response headers, distinguish revisits and check how the dates vary within a digest group. |
| Other-site scans | Recount reports and domains, try every one-per-domain selection and test the time, location and cache comparisons. |

**Flashcam file** · 1,465 bytes · recorded 23 December 2026

```text
af8013227a973fe645440dfe7489f83cac4bf51558e3ffcf04b0be59982398df
```

This digest belongs to the forum add-on. The 418-byte outside script is a different file. The [case manifest](../SHA256SUMS) covers only the files distributed with this edition.

The original collection record, sent mail and private browser data are withheld. The [forum list](../README.md#the-ten-forums) and [three public username spellings](../supplement/accounts.md) are separate. We do not pair usernames with forums. The CSV files contain grouped counts. We omit account identifiers beyond those spellings, private contact records, scan identifiers, direct links to suspect infrastructure and captured code. The tables cannot independently authenticate the original collection or reproduce the comparison of individual file contents. Group membership also depends on the newsroom records. For example, the tables do not show which addresses used each stylesheet set, which countries fell into each group or which domains occurred in each time period. The [timeline](../timeline.md) distinguishes our observations from third-party records.

## Table dictionary

All tables use a header row and comma separators. Counts are integers. In flags, 1 means recorded or changed as indicated in the column name. A 0 means the condition was unobserved or unchanged in the available records. `na` marks a field outside the comparison. A missing observation cannot prove absence.

### Other forums and frame versions

| Table | Unit and interpretation |
| --- | --- |
| [forum-survey.csv](forum-survey.csv) | One row per pass. Inputs, recognized pages, rows with no recognized theme asset, matched input hostnames and already counted positive aliases. Final hosts count only additions to the combined set. An unrecognized asset does not rule out code on a page. |
| [forum-followup.csv](forum-followup.csv) | The recheck revisited the original inputs with no recognized theme asset. The map lead was a separate, deliberately selected hostname outside both surveys. Broad detector flags need confirmation against the destination. Only the map lead matched. |
| [forum-code.csv](forum-code.csv) | One row per destination group among the nine additional forums on 27 December. Prefix bytes stop immediately before the final source-map comment, retaining the preceding line feed. The earlier matches column counts two of the seven forums in the second row. An archive preserved Roon’s 24 December script. A reconstruction matched the size and fingerprint recorded for Wiren Board on 26 December. Both earlier files pointed to the first address. Flashbots is excluded. |
| [frame-versions.csv](frame-versions.csv) | Disjoint groups of the 44 original reports, grouped by the exact document fingerprint and the presence of a selection-file fingerprint. The archived document and the version without the analytics line both differ from the original page fingerprint. The seven later scans of the second address are separate. |

In the survey and follow-up tables, the last five columns count input hostnames with at least one HTTP 200 response, theme script requests attempted, HTTP 200 responses, responses reaching the 600,000-byte read limit and hostnames for which every recognized script returned HTTP 200 below that limit. The last measure requires at least one request. Sum the first two passes and the recheck row for script coverage of the original sample. The recheck only revisited rows with no recognized asset, so these coverage counts do not overlap. Exclude the map lead.

### The forum

| Table | Unit and interpretation |
| --- | --- |
| [filenames.csv](filenames.csv) | Each row counts distinct theme script names with the same presence flags for the four earlier browser runs and the later inventory. Multiply each flag by `names` to count that inventory. |
| [stylesheets.csv](stylesheets.csv) | One add-on per row, with the two saved stylesheet sizes and the later response’s modification time in UTC. Reader refers to the Agentic MEV Day reader. Explorer refers to The MEV Letter Explorer. |
| [page-groups.csv](page-groups.csv) | Counts by stylesheet set and page-type group. `matched_type` is the single type with overlapping addresses. `other_types` combines all other pages. The later set includes one repeat of an address absent from the earlier set. |
| [matched-pages.csv](matched-pages.csv) | The three shared addresses give three before-and-after pairs. Two have unique size assignments. The third has two possible losses because a separate size table contains two candidate records. Only the differences are public. Each row gives the minimum and maximum possible loss per pair, in bytes. |
| [inline-blocks.csv](inline-blocks.csv) | Five elements in order on a separate archived page. Code, enclosing tags and following line feeds are measured in decoded bytes. |

### The outside address

[archive-entries.csv](archive-entries.csv) groups Internet Archive entries by capture day, resource class, archive digest group, response modification day and stated length. Sum `entries`, not the number of rows. A–D denote equality of archive digests only within the script subset. Different labels may reflect how an archive represents content. `unstated` means the original length was absent from the saved headers. We omit script-specific fields for HTML and revisit records.

### Other-site scans

| Table | Unit and interpretation |
| --- | --- |
| [domain-profiles.csv](domain-profiles.csv) | Each row describes `domains` primary domains with identical profiles. The four outcome columns count reports **per domain**. A row for two domains with two reports apiece contributes four reports. `neither` includes other fingerprints and missing evidence. |
| [scan-periods.csv](scan-periods.csv) | The 38 detailed reports in four time bins. The 22 December split is at 10:00 UTC. Outcome counts here are **reports**. `selector_request` counts reports recording a selector request, independently of the exact fingerprint test. |
| [repeat-pairs.csv](repeat-pairs.csv) | Grouped pairs on five repeated domains. `host` marks whether the two hostnames match. Multiply each change flag by `relation_count`, the number of pairs. `request_changed` refers to selector requests. `status_changed` refers to a recorded HTTP 200 on the collection request. |
| [analytics.csv](analytics.csv) | `reports` counts scans and `beacon` counts scans recording a beacon request. Inside covers the EEA, UK and Switzerland. Early and late are the 38 detailed reports. Additional contributes two more. `omit_two_largest` is a sensitivity check on those 40 and overlaps them. |
| [file-controls.csv](file-controls.csv) | Three resource types measured on the same 38 reports. The control is the Thumbmark file. Cache fields were compared only for the hidden page and tracker. |
| [cache-groups.csv](cache-groups.csv) | Network suffixes grouped by equal counts within each period. Multiply each report and HTTP 200 column by `locations`. A and B label tracker fingerprints. Suffixes may recur across periods. They are distinct from scanner countries. |

In the domain table, `response_linked` refers to urlscan reports with the opening fingerprint tied to a response. `report_indicator` refers to URLQuery reports listing it separately. The frame and selector columns concern exact matches for two later files. One hidden-page match is a report-level co-occurrence. We do not count it as a directly verified response.

## Reproducing the checks

From the repository root, use Python 3.9 or later.

```sh
python3 -IB investigations/2026-12-flashbots/analysis/verify.py
```

The checker reads local files only. It tests the case manifest and the relationships between tables. It does not retrieve the originals, identify sites, execute samples, verify the personal records or prove a cause.

The [methods](../methodology.md) explain the sampling choices, point to the public documentation and separate calculations from observations that rely on the underlying records.

## Reusing these tables

Ethereum TV’s original selection and arrangement of the data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) where applicable. When sharing them, credit Ethereum TV, refer to the case and edition, and describe any changes. The [checker](../analysis/verify.py) is distributed under the [MIT License](../analysis/LICENSE).
