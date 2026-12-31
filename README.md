![Ethereum TV Research](assets/ethereum-tv-research.png)

# We uncovered a trail from the Flashbots forum to iPhone exploit kits

**29 December 2026** · [Read the investigation](investigations/2026-12-flashbots/README.md) · [See the ten forums](investigations/2026-12-flashbots/README.md#the-ten-forums) · [Check the evidence](investigations/2026-12-flashbots/supplement/README.md)

A reader could open the Flashbots forum without signing in. Four pages, including the homepage, referred to the same file. It contained an instruction to fetch code from a domain that [Report URI](https://report-uri.com/threat-intel/ios-exploit-kit-routers) had linked to iPhone exploit kits. We found related code on nine more forums.

One operator, [Intervals.icu](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554), confirmed an incident. Its team traced the change to a key with administrator permissions. Three file fingerprints the team reported also appeared together in [five archived scan records](investigations/2026-12-flashbots/supplement/browser-comparison.md) from five other hostnames. We found no evidence that a visitor received an exploit or lost funds through any of the ten forums.

**[31 December follow-up](investigations/2026-12-flashbots/supplement/operator-report-30.md)** · A forum administrator reported that a malicious theme component came back after removal. Two script addresses in a screenshot of the edit matched our earlier records in the same order. We have kept this report separate from the ten forums we checked.

**[29 December update](investigations/2026-12-flashbots/supplement/forum-update-29.md)** · Four forums had changed files pointing to the same third address. A fifth served the previous file. Four public homepages showed no matching reference and one connection timed out. [Compare one saved file offline](investigations/2026-12-flashbots/analysis/README.md#compare-one-saved-forum-file).

**[Archive follow-up](investigations/2026-12-flashbots/supplement/late-archive.md)** · Two later scans add two distinct hostnames to the original 54. One also matches all three files reported by Intervals, bringing the comparison to six scans on six hostnames.

**Visited on an iPhone?** [Start with the guidance for readers](investigations/2026-12-flashbots/README.md#reader-guidance). You can review this evidence without visiting an affected site, running captured code or connecting a wallet.

## Explore the investigation

| Question | Evidence |
| --- | --- |
| What happened, and when? | [Timeline](investigations/2026-12-flashbots/timeline.md) and [the five events at Intervals](investigations/2026-12-flashbots/supplement/tables/intervals-timeline.csv) |
| Could the code reach someone reading another discussion? | [The Flashbots file](investigations/2026-12-flashbots/supplement/themes.md#the-file-that-started-the-investigation) and [the two device checks](investigations/2026-12-flashbots/README.md#two-device-checks) |
| Did the same thing happen on all ten forums? | [Roon and Wiren Board](investigations/2026-12-flashbots/supplement/themes.md#two-histories-and-a-shared-compiled-portion), [account comparison](investigations/2026-12-flashbots/supplement/accounts.md) and [alternative explanations](investigations/2026-12-flashbots/supplement/README.md#three-explanations-we-tested) |
| How far did the trail extend? | [61 historical scans on 54 other hostnames](investigations/2026-12-flashbots/supplement/scans.md), including a government portal |
| What can I verify myself? | [16 evidence tables](investigations/2026-12-flashbots/evidence/README.md), [27 companion tables](investigations/2026-12-flashbots/supplement/tables/README.md) and [the methods](investigations/2026-12-flashbots/methodology.md) |
| Who reported what? | [Earlier research](investigations/2026-12-flashbots/SOURCES.md), [outreach and responses](investigations/2026-12-flashbots/supplement/disclosure.md) and [edition history](investigations/2026-12-flashbots/CHANGELOG.md) |

## Verify the files offline

Use a fresh copy of the complete repository. From its top directory, run this command with Python 3.9 or later.

```sh
python3 -IB investigations/2026-12-flashbots/analysis/verify.py
```

The [checker](investigations/2026-12-flashbots/analysis/README.md) uses the Python standard library. It checks the files against two SHA-256 manifests and recalculates the published counts. It cannot authenticate withheld records. See [what we left out](REDACTIONS.md) and [how we report](METHODOLOGY.md).

Cite **Ethereum TV Research**, the case title and the tag `flashbots-2026-12-31`. [Reporting and data licence](LICENSE) · [Software licence](investigations/2026-12-flashbots/analysis/LICENSE) · [Corrections and sensitive reports](SECURITY.md)
