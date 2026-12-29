[Evidence register](../README.md) · [Original 16 tables](../../evidence/README.md) · [Checker](../../analysis/README.md)

# Dictionary for the 27 companion tables

All CSVs have a header, comma separators and UTF-8 compatible text. Read label columns as text. Dates use UTC. File lengths are bytes, counts are integers and timing gaps are seconds. A missing measurement is marked `unknown` or `na`. A zero is a recorded count under that comparison. It cannot certify absence at other times.

## The 29 December comparisons

| Table | What a row represents |
| --- | --- |
| [late-archive](late-archive.csv) | One UTC day and pattern of matches in six additional records. Each file column counts reports matching that fingerprint. A zero in the final column means no additional hostname was counted under this rule. The original 54 names and these extra observations have separate cutoffs. |
| [forum-status](forum-status.csv) | One of ten forums on two dates. A missing reference means no match on the signed-out homepage checked. A timeout is a separate outcome. |
| [file-fingerprints](file-fingerprints.csv) | One of seven uncompressed responses on 29 December. Viki has two. The first digest and length cover the full file. The second pair exclude the source-map comment and the line feed immediately before it. The UTC date is the file’s reported HTTP modification time. The two other files are included for comparison. |
| [address-comparison](address-comparison.csv) | One distinct outside address and a corresponding compiled portion found on the nine later forums. Address digests cover the decoded address alone. Code digests cover the compiled bytes before the trailing note. Flashcam has a separate format. |
| [registration-windows](registration-windows.csv) | One period of 2026 registration dates, split at 1 October. Each hour includes minute 00 through minute 59 UTC. The last column counts names registered in the selected hour that also had an archive record before 2026. Registration time determines the hour, 18:00 in the first period and 12:00 in the second. Only the 38 names registered in 2026 enter this table. |

## What Intervals reported

[intervals-timeline.csv](intervals-timeline.csv) lists five events in order. The operator reported each `event` and its `utc` time to the second. `seconds_from_first_key` measures elapsed time from the creation of the first unauthorized user API key. Only the last two events appear in the [public warning](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554). We give the start and end as `public_notice_minute_utc` with no seconds and use `na` for events it did not date. A missing value does not mean midnight or zero. The last two elapsed values differ by 180,026 seconds. No key material or account IDs appear here.

## Files and archives

| Table | Unit and definitions |
| --- | --- |
| [archive-pairs](archive-pairs.csv) | One comparison per additional forum. Earlier page type and archive date are shown. The endpoint is a crawler homepage on 27 December. The order flag concerns the selected list after removing additions. Response bytes belong to the added script. First and second indicate two distinct addresses on one outside domain. |
| [earlier-versions](earlier-versions.csv) | One comparison of an earlier file with a later one. The two Wiren Board rows share a single earlier observation. One uses the later main hostname and the other the same alternate hostname. The earlier archive or scan and the later cache record supply precise timestamps. Our later observation is shown only by UTC date. The last column subtracts the two calendar dates. It does not measure elapsed 24-hour periods. First means first address in this comparison. |
| [source-comparison](source-comparison.csv) | One mapped input form. `maps` counts occurrences. The first two forms produced the same compiled portion. `lf` denotes the separating line feed. Residual and shared-run sizes come from the separate text comparison described in [themes](../themes.md). |
| [fingerprints](fingerprints.csv) | SHA-256 values for selected content. `flashcam` is the full recovered add-on. `compiled` ends before the separating line feed. `prefix` retains that one byte. `second_source` describes the text in seven maps. None of these rows describes the separate 418-byte response. |
| [timing-gaps](timing-gaps.csv) | One comparison hostname per row. The [timing method](../themes.md#recount-the-intervals) uses the newest dated theme file. The day group distinguishes 15 December from the remaining days. Each run starts at zero seconds, with rows in time order. Repeated seconds represent different hosts. Run numbers carry no chronological or site information. |

## Versions and advertising

| Table | Unit and definitions |
| --- | --- |
| [version-coverage](version-coverage.csv) | Successive, overlapping samples of destination hostnames. `initial` is the first survey, `combined` includes the second, `rechecked` adds recovered observations on the same roster, and `with_lead` includes GLPI. `complete` requires all listed scripts readable on one pass below the read limit. |
| [labels](labels.csv) | One displayed version label. The first three rows make up the October group including GLPI. The fourth is a single adjacent label, a subset of the other group. Distinct revision counts apply only within a row. |
| [membership-bands](membership-bands.csv) | Four bands of rounded membership counts on direct, nonredirected destinations with readable scripts and available counts. The two samples overlap. They exclude the separate lead. |
| [ad-settings](ad-settings.csv) | Each group consists of distinct destinations with all 123 public settings. `changed` and `other_matches` partition the nine. The 73 family controls and 321 mixed controls overlap. `switch_only` means the enabled switch was the only visible departure from defaults. The other enabled columns distinguish any populated provider field. The off column is a subset of the disabled group. |
| [ad-windows](ad-windows.csv) | One forum with a newly appearing stylesheet. Dates bracket the last observation of neither addition and first evidence for both. Direct setting observations are separate. A missing older setting stays unknown. No row orders the two changes. |

## Accounts

| Table | Unit and definitions |
| --- | --- |
| [directory-spellings](directory-spellings.csv) | Counts of exact spellings among nine additional directories. No site or member identifiers. One directory had no match. The Flashbots lookup was unavailable. The [comparison by group](../accounts.md) includes the five precautionary contacts separately. |
| [directory-coverage](directory-coverage.csv) | Unique labelled destinations by version family. Add the original and extension rows to reproduce the combined rows. Status 200 does not guarantee a complete or successfully parsed directory. |
| [directory-controls](directory-controls.csv) | Comparison within one family with successful lookup and complete script coverage. `both` counts the name and script together. The second row tests just the exact stem. The third uses all three forms in the upper half by member count. |
| [activity-controls](activity-controls.csv) | Two overlapping saved samples deduplicated within each forum, 459 accounts in all. All conditions must hold in the same row. The first three rules narrow the criteria successively. The fourth removes the date criterion from the third. Only seven previously identified matches appear in these samples. |
| [flashbots-index](flashbots-index.csv) | Index entries in each archive collection. Profile and avatar counts refer to paths. `name_in_path` searches for the common spelling in a path. No directory result is available. These collections can overlap. |

## Public scans, wallets and outreach

| Table | Unit and definitions |
| --- | --- |
| [observed-page-hosts](observed-page-hosts.csv) | One bracketed final page hostname per row. First and last days are in December 2026 UTC. Counts are reports containing each response fingerprint. The opening columns concern the first and second addresses. Document 1 and document 2 distinguish two hidden pages. The last column requires both later scripts within a report. Columns can overlap. Sum only scan_count for the overall 61. |
| [later-scans](later-scans.csv) | Earlier comparison through 11:52 UTC on 28 December. A profile of one or more hostnames on a given day. Multiply each per-host count by `hosts` before summing. The two page columns identify distinct body fingerprints. Only a repeated hostname has a gap, rounded to the nearest second. The two dates covered different hosts. |
| [other-routes](other-routes.csv) | The first four rows partition 56 other reports by the route to a single HTML document. Group counts can overlap across routes. The final row comes from a separate comparison. Do not combine the two samples. |
| [companion-controls](companion-controls.csv) | Each selection creates all unordered pairs of site groups. The threshold is two identical fingerprints of resources on the main host, excluding the principal page. Companion agreement requires the same companion body and measurement triple. The body minimum refers to available same-host resources. Cluster exclusions test how a few groups drive the result. The rows overlap. |
| [wallet-apps](wallet-apps.csv) | One app per row, separating appearance on a six-app list from search behavior described in the review notes. `not_observed` means the review did not identify equivalent instructions. `separate_routine` marks a feature outside the list. No evidence of use against these readers follows. |
| [outreach](outreach.csv) | One row per contact group. The first date is the original attempt. Alternate-address attempts include retries on subsequent days. Counts omit routine follow-ups to the same address, the platform vendor and response services. The [disclosure record](../disclosure.md) explains receipt and authentication limits. |

The grouped rows are a disclosure choice. The [public checker](../../analysis/verify.py) can compare their internal relationships. It cannot recreate omitted identifiers, validate our evidence collection independently or tell whether someone used a particular account.
