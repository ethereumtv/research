[Case](../README.md) · [Original 61 reports](scans.md) · [Three fingerprints](browser-comparison.md) · [New grouped counts](tables/late-archive.csv)

# A sixth scan matched all three files reported by Intervals

We found the same hidden page and two scripts together in another archived scan. A second scan matched both scripts with a different page. Each came from a different hostname outside the original 54 and the forums we checked.

That gives us **at least 56 other final hostnames** associated with the domain, including **six distinct hostnames with all three Intervals fingerprints**. These are counts of names and file matches. We do not know how many people, if any, received an exploit.

## What changed after the cutoff

The first sample covered 61 public reports on 54 hostnames through 18:32:46 UTC on 28 December 2026. A separate index check yielded six further records associated with the domain through 12:56 UTC on 29 December. We could not verify the exact request paths from the index. We tried a different question. Which of the previously recorded files were in each report?

| UTC in December | Reports | What the index matched | Added hostnames |
| --- | ---: | --- | ---: |
| 28, after the cutoff | 1 | Second opening file, both later scripts and the page reported by Intervals | 1 |
| 28, after the cutoff | 1 | Second opening file, both later scripts and the other page | 1 |
| 29, through the cutoff | 4 | None of the six fingerprints in this comparison | 0 |

We left the four reports unresolved. A missing match can reflect a different file or an incomplete capture. We do not use those records to increase the hostname count or to infer that a site was safe.

## How we checked

The [public scan index](https://urlscan.io/docs/search/) lets researchers look up response fingerprints from existing scans. We checked two opening files, two hidden pages and two later scripts. We matched reports by the same record identifier across results and checked the recorded time. The two added reports were absent from the earlier sample.

A second query for the two script fingerprints together reproduced all 19 earlier reports containing the pair and the two later ones. That earlier set of 19 includes the government portal as well as the 18 second-opening-file matches. We confirmed the two additional final hostnames had different registered names, separate from the earlier names and the forums checked. Both additional reports predate the four 29 December file timestamps. We submitted no sites for scanning.

## Limits

The [new table](tables/late-archive.csv) preserves the overlap counts. We withheld the two new names, individual scan identifiers and request paths. We retained only aggregate results for the comparison of the two names. Readers can check the arithmetic from the table. They cannot independently repeat the hostname comparison from the published data. The [original 54-name table](tables/observed-page-hosts.csv), registration analysis and 61-scan denominators remain unchanged.

Neither matching record establishes that the [third address](forum-update-29.md) was requested, that the files ran, or that a forum visitor received an exploit. The additional record corroborates the files reported by Intervals. It does not show how anyone entered another forum.
