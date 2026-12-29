[Case overview](../README.md) · [Ten forums](tables/forum-status.csv) · [Seven files](tables/file-fingerprints.csv) · [Three addresses](tables/address-comparison.csv)

# What changed on 29 December

Five of the six forums that still served the code on the evening of 28 December no longer listed the old filenames the next day. That looked encouraging. Then we compared the files.

**Four had switched to a third address on the same outside domain.** GLPI served the same 770 bytes. On Roon, we no longer found the earlier reference. Across all ten forums, five still served related code, four public homepages showed no match and one connection timed out. These are observations from around midday UTC on 29 December 2026.

## Four new files, one set of instructions

| Forum | 28 Dec | 29 Dec | Response bytes, before and after | File time on 29 Dec, UTC |
| --- | --- | --- | --- | --- |
| SaddoBoxing | Second | Third | 800 → 802 | 07:06:37 |
| Failbetter Games | Second | Third | 808 → 810 | 07:07:55 |
| Victorious in Prayer | Second | Third | 807 → 809 | 07:08:34 |
| Viki | First | Third | 768 → 801 | 07:09:06 |

First, second and third describe the order in which we identified distinct addresses in forum files. Each pointed to a different path on `googoleapi[.]help`. We did not request the third address. We cannot say what it would have returned or when it was first used.

The four full responses have four different fingerprints. Each includes a site-specific source-map comment, a note for developer tools. Omitting that note and the preceding line break leaves identical code in all four. That gives six possible pairs from the same four files. **None of the six pairs match as complete files. All six match when we compare the code.**

The shared 708 bytes have SHA-256 `b1107521e23305abb594b9b63ef2fb57f5a01071db22c10177a25a595dc51137`. This hash describes the forum code before the comment. It does not identify a file received from the outside domain.

Three forums previously shared a 706-byte version. In a separate comparison, we excluded the embedded address from one copy of each version. The remaining bytes matched. Each complete response grew by two bytes on those three forums. Viki had used a different, 675-byte version. Its response grew by 33 bytes. In all four cases, the change in total size equals the change in the length of the code. That does not establish that the text of the comment stayed the same.

The [modification times](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.8.2) are 78, 39 and 32 seconds apart, a span of 149 seconds. These are times reported by the servers for the files. A theme edit may have happened earlier. The pattern cannot identify an editor, confirm continued access or distinguish a direct edit from a deployment or rebuild.

## What an operator can check

Compare copies already under your control with a known good backup. Preserve the originals, including their timestamps, before changing anything. A changed filename alone says little. Comparing only the two earlier code fingerprints would also have missed all four changes. The new fingerprint was derived from these observations. The six pairs are a retrospective comparison, not six independent tests of detection accuracy.

Our [offline comparison tool](../analysis/README.md#compare-one-saved-forum-file) accepts one saved, uncompressed forum response. It checks known fingerprints without contacting any site or running the file. The two other files we compared on 29 December, from Roon and Viki, matched separate files already present on 28 December. Neither matched a known code block. A negative result cannot establish that a site is safe.

If you find a match, preserve relevant web requests, staff actions, theme versions and key authorization records. Check what changed, who authorized it and whether a deployment or rebuild explains the timing. Look at web logs even when the staff log is empty. [One precautionary recipient](disclosure.md) found evidence of an apparent attempt only on a second review.

## The other six forums

- **GLPI.** The entire file matched the one on 28 December. It pointed to the first address.
- **Roon.** On 28 December post 19 in Roon Community’s discussion “URL:Phishing link?” reported that the link had been removed and the investigation was continuing. The next day the earlier reference was absent from our homepage sample. The remaining theme file matched a separate 400-byte file saved the day before.
- **Intervals and Mudspike.** Neither homepage listed the previous file on either day. [Intervals’ warning](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554) describes its own response.
- **Wiren Board.** The 28 December connection was refused before any HTTP response. Two reads on 29 December returned HTTP 200, the forum title and links to discussions. We saw no earlier reference. We have no evidence the operator shut down the forum.
- **Flashbots.** Both checks timed out. [Flashbots’ status page](https://status.flashbots.net/) covered Protect and did not list the forum. We could not verify the forum’s status or the cause of the timeouts.

## What we could verify independently

The original 28 December comparison remains in the first edition. We checked signed-out homepages and read first-party files as text. We did not use accounts, run the scripts or test vulnerabilities. A different theme, page, device or cache may show different content.

We found no independent match for the four complete file hashes in the [public scan index](https://urlscan.io/docs/search/) through 12:56 UTC. The index showed six additional reports associated with the domain after the earlier cutoff. We could not verify the paths in those reports and excluded them from the [61-scan sample](scans.md). A [separate search by response fingerprint](late-archive.md) subsequently matched files in two of those reports. It does not identify a request to the third address. We requested no new scans. Neither the file changes nor the repeated domain establish that an exploit reached a reader.
