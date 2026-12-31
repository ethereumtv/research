[Case](../README.md) · [Table dictionary](tables/README.md) · [Verification](../analysis/README.md) · [Privacy](../../../REDACTIONS.md)

# Evidence register

On 29 December, [Intervals updated its warning](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554). The team recovered part of the code. It says the code targeted iPhones across browsers and gathered browser details on all device types. The team could not identify which versions of iOS were vulnerable. The report does not establish that an exploit reached a phone or that anyone lost funds.

The same hidden page could load a tracker on a laptop or an iPhone. Only if the browser identified itself as an iPhone would the page request an extra file, called a loader. In related attacks a loader could check the iOS version to choose an exploit. We haven’t recovered it from Intervals, so that second check remains unconfirmed there.

A visit, a request and a compromise are three different events. We could see what the saved pages referenced. We could compare several of the files they named. We have no record showing that a particular forum reader received an exploit.

This register connects each finding in the [case overview](../README.md) to its supporting evidence. The original 16 tables and the 27 companion tables measure overlapping slices of the case. Adding their row counts would count some observations several times.

## Follow a claim

| Finding | What we checked | Where the evidence ends |
| --- | --- | --- |
| Two script addresses in a public report match our earlier records in order | [31 December comparison](operator-report-30.md) and [address fingerprints](tables/address-comparison.csv) | The screenshot identifies the addresses. It cannot establish who made the edit, how the component returned or what reached a visitor. |
| Two additional hostnames and a sixth three-file match | [Separate archive check](late-archive.md) and [three groups of reports](tables/late-archive.csv) | Four other records remain unresolved. No new exploit or victim established |
| Five forums still served related code on 29 December | [Dated comparison](forum-update-29.md), [ten results](tables/forum-status.csv) and [seven files](tables/file-fingerprints.csv) | A homepage match or a missing reference cannot establish what ran on a phone or whether every page changed |
| Four different files had the same code | [Three address fingerprints](tables/address-comparison.csv) and [the six pair comparisons](forum-update-29.md#four-new-files-one-set-of-instructions) | The timestamps describe copies. We did not request the third address |
| Three groups had both hidden pages | [Group comparison](scans.md#a-second-page-in-three-of-the-five-groups) | Only one showed both on one hostname |
| 23 of 26 registrations in the first release hour had earlier archives | [Date groups](tables/registration-windows.csv) and [interpretation](scans.md#what-the-registration-dates-add) | No proof of ownership, motive or involvement by a former business |
| The Flashbots instruction could run beyond one discussion | [File recovery](themes.md#the-file-that-started-the-investigation), [fingerprints](tables/fingerprints.csv) and [four page references](../timeline.md) | One session. No record of a visitor executing it |
| Flashcam appeared to be managed locally | [Stylesheet order](themes.md#what-the-archive-tells-us-about-flashcam), [inventory correction](themes.md#an-error-in-our-first-check) and [date controls](themes.md#could-we-date-the-first-change) | A configuration inference. The missing browser file leaves the first edit undated |
| Eight survey matches became nine additional forums | [Two passes](../evidence/forum-survey.csv), [the separate GLPI lead](../evidence/forum-followup.csv) and [file comparisons](themes.md#what-connected-viki-and-glpi) | Reuse cannot establish which way a file travelled |
| All nine later pages gained an extra script | [Archive pairs](tables/archive-pairs.csv) and [ordered comparison](themes.md#what-changed-across-nine-pages) | We compared selected references. Other page content could change |
| Two forums showed an earlier version | [Roon and Wiren Board](themes.md#two-histories-and-a-shared-compiled-portion) and [times](tables/earlier-versions.csv) | One recovered response and one historical digest match. No administrator history |
| Five forums gained an advertising stylesheet | [Settings](tables/ad-settings.csv) and [observation windows](tables/ad-windows.csv) | We could not establish the order, actor or purpose of the changes |
| The version pattern survived a stricter comparison | [Sample definitions](comparisons.md), [labels](tables/labels.csv) and [member counts](tables/membership-bands.csv) | The public version does not identify a vulnerability or prove how targets were chosen |
| A username or a variant appeared in eight of nine directories | [Counts](tables/directory-spellings.csv), [controls](accounts.md) and [archive gaps](tables/flashbots-index.csv) | A spelling does not identify an editor. Flashbots membership is unknown |
| Two archived Flashbots pages each shrank by 6,086 bytes | [Inline sizes](../evidence/inline-blocks.csv), [same-page controls](../evidence/matched-pages.csv) and [method](../methodology.md) | Matching byte losses cannot locate missing code or date the first edit |
| A hidden document appeared on multiple paths | [Earlier comparisons](../evidence/frame-versions.csv), [independent routes](tables/other-routes.csv) and [controls](tables/companion-controls.csv) | A shared document alone cannot establish one installer or common initial access |
| Three files reported by Intervals matched five scans on five other hostnames | [File hashes and counts](browser-comparison.md) and [hostname table](tables/observed-page-hosts.csv) | The browser report and scan records have different sources. The match does not establish delivery of an exploit. |
| What else used the same files? | [54 final hostnames](tables/observed-page-hosts.csv) and [file comparison](scans.md) | 61 archived reports, including a Vietnamese government portal. A scan is not evidence that a phone was compromised. |
| Why do two scan totals appear? | [Morning cutoff](tables/later-scans.csv) and [larger sample](scans.md) | Four more reports on 28 December matched the second script after our first review. These sets overlap. |
| Four of six listed wallets had search instructions, with a seventh app handled separately | [App-by-app review](tables/wallet-apps.csv) and [earlier reporting](../SOURCES.md) | Separate code review. No personal wallet records or evidence of receipt by a forum visitor |
| Intervals reported 50 hours and 26 seconds with the component live | [Five event times](tables/intervals-timeline.csv), [disclosure](disclosure.md) and [methods](../methodology.md) | The public warning gives only minutes. The exact seconds come from the operator. We did not review the logs. |
| Ten forums listed the exact username. Six of those also had the script | [Comparison by group](accounts.md) and [outreach](disclosure.md) | One precautionary recipient found an apparent attempt in web logs. It found no new user key or suspicious theme change. The forum is outside the ten with code. |
| We tried to reach all ten organizations | [Disclosure log](disclosure.md), [counts](tables/outreach.csv) and [original chronology](../timeline.md) | A sent message does not establish human review, a fix or a block |

## Three explanations we tested

1. **One installer or a coordinated series of updates.** Seven source maps held the same 541 bytes. Two sites changed from the earlier version to the later one. Similar cache times make a common procedure plausible. An authenticated history tying the changes together would be much stronger evidence.
2. **A shared package or supplier.** Material already processed by one site appeared inside another site’s source map. An intermediary or imported package could explain that match. We have no package, approval or deployment record that identifies a supplier. The common advertising plugin could be off while the code was present.
3. **Different installers using one outside service.** Other sites reached the same hidden document along different paths. The Flashbots implementation differed from both groups of forum files. Sharing a destination does not establish shared access to the forums.

Intervals reported a [Discourse flaw](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554) publicly and identified a [specific advisory](disclosure.md) in correspondence. The second key carried administrator permissions. We have not established the same route at another forum.

[Previous reporting](../SOURCES.md) · [What operators can check privately](disclosure.md#what-would-change-the-findings) · [How to report a correction](../../../SECURITY.md)
