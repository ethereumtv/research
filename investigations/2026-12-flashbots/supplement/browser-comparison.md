[Case](../README.md) · [Scan comparison](scans.md) · [Hostnames and counts](tables/observed-page-hosts.csv)

# Three files matched in five scans from the original sample

A [follow-up](late-archive.md) found the same three files together in a sixth archived scan on another hostname. The five counted below belong to the original 61 reports.

Intervals reported the SHA-256 values of a hidden web page and two scripts stored by a browser during the incident. We already had all three fingerprints in archived public scans. We checked whether they occurred **together in the same scan**.

Five of the 61 reports on other hostnames contained all three. Each of the five came from a different hostname. One was recorded on 26 December and four on 28 December. The comparison links the files seen by the browser to the wider set of scans. It does not show that the same person placed code on each site.

## The archived fingerprints

SHA-256 gives a file a digital fingerprint. An exact match is strong evidence for the same bytes. These values identify shared web content. We are withholding the private cache, the visit time, device details and individual scan identifiers.

| Archived response | SHA-256 |
| --- | --- |
| Hidden page, `document_1` | `38c745d72114c19e94ebd00de4586f546b95ab91dd3e58f9cf8f15d0c01f4995` |
| First of the two later scripts | `921b41e706cc919cb1d1e4364dff956815b5871d7802af165be47978fd8b61e1` |
| Second of the two later scripts | `e7c7009f96cbac7e5d9d7b50689bee316595c82a5b5c2e0b42592c3c5ab664c1` |

The two scripts together correspond to `both_later_scripts` in the [public table](tables/observed-page-hosts.csv). These are separate from the scripts that first opened the hidden page.

## How to recount the five

1. In [observed-page-hosts.csv](tables/observed-page-hosts.csv), keep rows where `second_opener` and `both_later_scripts` each equal `scan_count`. This leaves 18 reports on 16 hostnames. Every report on each of these rows contains the two scripts.
2. Sum `document_1` in those rows. The total is five. Count rows with a positive `document_1`. The result is also five. The other 13 reports contained `document_2`.
3. Group the five by `first_day_dec_utc`. In this subset the first and last days are the same for each hostname, so the dates can be read directly.

Across the full table, six reports matched the page and 19 matched the pair of scripts. Five reports counted in both groups. The sixth page match came on 25 December with the first opening file and without a match for the pair of scripts. The [Vietnamese government portal](scans.md#the-portal-comparison) shared the two scripts but had the other page. Neither observation adds a sixth full match.

The [offline checker](../analysis/README.md) verifies the group counts and date breakdown. It cannot authenticate the original scans or the operator’s report. We did not examine the browser, and we have no verified Intervals loader. These matches do not establish which exploit, if any, a phone received or whether someone accessed a wallet.
