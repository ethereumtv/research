[Evidence register](README.md) · [Original methods](../methodology.md) · [Table definitions](tables/README.md)

# What a public scan can corroborate

A scan records one visit by a scanner. The scanner can load a file that a later visitor never sees. A fingerprint can tell us that two recorded responses had the same bytes. It cannot tell us what ran on a particular phone.

A [follow-up on six later records](late-archive.md) brought the minimum to 56 other hostnames. We keep the original sample and all its denominators below.

## Beyond the ten forums

We checked the [54 historical page names](tables/observed-page-hosts.csv) through 18:32:46 UTC on 28 December. The 55 names in the retained selection contained one Wiren Board alias. Its scan did register a request to the domain. The request failed. We count that report only in the forum work. Removing it leaves 61 reports on 54 other hostnames. These are final page names after any redirects. The broken dots help prevent accidental navigation.

| Strongest match in this comparison | Reports | Hostnames |
| --- | --- | --- |
| First opening script | 41 | 36 |
| Second opening script | 18 | 16 |
| One document and two later scripts without either opening match | 1 | 1 |
| Domain in the index without any of the six file matches | 1 | 1 |

The first 41 records are the urlscan part of the original 44. URLQuery supplied the other three. All 14 records in the morning comparison below fall within the 18 second-script matches. Four more records extend the last observation to 18:20 UTC on 28 December. Across the 18, five matched document 1 and 13 matched document 2. Each of the 18 included both later scripts.

The [browser comparison](browser-comparison.md) explains why the five document 1 reports matter and how to count them in the public table.

## The portal comparison

A 27 December scan of the [National Border Committee’s portal](../SOURCES.md) recorded four outside responses. Its opening file differed. Document 2 and two later scripts also appeared together in 13 second-script reports on 12 other hostnames. Six of these reports came from 26 December and seven from 28 December. In addition, a 25 December report matched document 2 and the first opening script. We identified reports using the same record identifiers across independently indexed file fingerprints. We counted a repeat listing of the same report only once.

The report connects files recorded by a scanner. The page itself could have loaded third-party material. The report does not establish a breach of the government, a deliberate target, a single operator, code execution or what any person received. The [method](../methodology.md#how-to-read-the-54-names) explains the date limits, grouping and selection.

## Morning comparison on twelve hostnames

We matched seven public records from 26 December with seven more from 28 December. This earlier comparison stopped at 11:52 UTC on 28 December. It used an existing public index. We submitted no scan. None of the 14 records was a visit to any of the ten forums. Each date covered six hostnames, with no hostname shared between dates.

| UTC date | Reports | Hostnames | First hidden-page version | Second hidden-page version | Both later file matches |
| --- | ---: | ---: | ---: | ---: | ---: |
| 26 December | 7 | 6 | 1 | 6 | 7 |
| 28 December | 7 | 6 | 3 | 4 | 7 |
| Combined | 14 | 12 | 4 | 10 | 14 |

Each report contained the same opening-script fingerprint for the **second address** and one of the two hidden-page fingerprints. The two later file matches mean both fingerprints appeared in the report. The index by itself cannot establish which request initiated another, the order in which the browser executed code or whether execution succeeded.

The [grouped table](tables/later-scans.csv) preserves repeat observations without publishing report IDs. Two 28 December tasks on the same hostname began about 156 seconds apart. The first matched one hidden page and the second matched the other. The gap is between task start times. It gives no cause for the difference.

The registrar acknowledged our report before the seven later tasks, which ran from 00:45 to 11:27 UTC. Later that day the registry showed transfer restrictions with no hold and Google’s public domain check displayed no warning. At 11:52 our index review found no later result with a forum from the ten as its final site. None of these checks established that either script address was blocked, that a forum was clean or that any reader was harmed.

## Why one common file can mislead

A separate review looked at 56 reports selected for the same 376-byte HTML document. Five reports from four groups showed a chat widget followed by an intermediate script. Three reports from one other group showed a login page leading to the document. Two scans opened the document directly. The remaining 46 had another or unresolved route. A different sample supplied ten examples from eight groups where the first forum-linked opening script preceded that document.

These [routes](tables/other-routes.csv) help explain why a shared destination is weak evidence of one initial compromise. The earlier research by [Matt Kirkland at Ohey](../SOURCES.md) identified the widget and login-page examples. We did not find evidence that either explained how the forum themes changed.

## Checking a common-supplier explanation

We compared other resources loaded from the same host as each visited page, excluding the main document and resources from unrelated hosts. A companion here means a separate file seen alongside the outside script. We asked whether groups that shared other files also shared that companion.

We took the earliest report with a first companion response for each of 30 site groups. Comparing each group with every other group once yielded 435 pairs. Of 14 pairs sharing two or more resource fingerprints, ten also shared a companion response and the same three measurement addresses. Among the other 421 pairs, 99 did. After removing two concentrated clusters, the comparison became one of five versus 62 of 248. Pairs reuse the same groups. Common libraries and repeated site layouts can also explain shared files.

In two matched-page comparisons a companion download succeeded in one report and failed in the other, while the four compared outside files matched within each pair. The companion was not necessary for the scanner to obtain the opening response in those examples. The [sensitivity analysis](tables/companion-controls.csv) leaves the supplier question unresolved.

## Keep the samples separate

**The two sets of scans answer different questions.** The seven scans from 26 December covered six other hostnames and matched the opening script at the second address, the one Intervals used. They recorded a file named as a tracker and no request for the suspected loader. The filename alone can’t establish what the file did. The twelve matches for the loader fingerprint came from earlier scans associated with the first address. Those earlier scans show that other versions of the page could behave differently. A missing request alone can’t identify a visitor’s device.

See the [two device questions](../methodology.md#why-a-laptop-and-an-iphone-could-show-the-same-discussion) for what the missing file would mean.

- The [44 reports](../evidence/domain-profiles.csv) were selected through the **first address’s** opening fingerprint and covered 37 domains. Forty-one linked that fingerprint to a response. Three listed it separately.
- The [38 detailed reports](../evidence/scan-periods.csv) are within those 44. Twelve earlier reports recorded a request for the file interpreted as selecting an attack by iOS version. None of the 26 later ones did. The time split was chosen retrospectively, and the domains differed across periods.
- The [analytics check](../evidence/analytics.csv) adds two records with location information for a total of 40. An ordinary analytics setting is one possible explanation for the change in beacon observations.
- The 14 second-address reports above and the 56-document comparison have their own inclusion rules. The totals do not give a count of infections, campaigns or distinct victims.

The [original table of frame versions](../evidence/frame-versions.csv) demonstrates why a single exact fingerprint can miss a related version. A missing match cannot establish that an entire service shut down.

## A second page in three of the five groups

We revisited the [five matches to the Intervals cache](browser-comparison.md) with a different question. Would looking for that one hidden page miss records that shared the same two later scripts?

We took the 18 reports that matched the second opening file. All 18 contained the two later scripts. The 16 final hostnames represented 13 registered domain names when we combined mobile and www names under the same .com or .net name.

| Hidden pages seen in the group | Domain names |
| --- | ---: |
| Only the page reported by Intervals | 2 |
| Only the other page | 8 |
| Both pages in separate reports | 3 |

Five groups had at least one match to the Intervals page. **Three of those five also had a report with a different page.** In one case the same hostname showed both pages in two scans about 156 seconds apart. In the other two, one version appeared on the mobile hostname and the other on the www hostname on the same UTC day.

Only four groups had more than one report. We cannot infer how often pages changed or whether the choice depended on device, timing, hostname or another factor. A mobile hostname does not identify the device used by a scanner. The comparisons are a reason to preserve multiple copies. A search for the Intervals page alone would miss 13 of these 18 reports even though all 18 shared the two later scripts.

## What the registration dates add

The 54 [page hostnames](tables/observed-page-hosts.csv) include a Vietnamese government portal. The remaining 53 represent 48 registered domains. We grouped only the .com and .net names in this sample. Of those 48, 38 had a registration date in 2026. We compared those dates with the [reported change to the daily release of expired names](https://domainnamewire.com/2026/09/09/verisign-changes-drop-time-for-com-and-net-domains/) and older Internet Archive records.

| Registration period | Names | First release hour, UTC | Registered in that hour | Of those, archived before 2026 |
| --- | ---: | --- | ---: | ---: |
| January through September | 18 | 18:00–18:59 | 13 | 12 |
| October through the review | 20 | 12:00–12:59 | 13 | 11 |

**At least 23 of the 26 names registered during the first release hour already had an archive record before 2026.** Seven of the other 12 also did. That gives 30 of 38 in all. No name in the first period fell in the noon hour and none in the second fell in the 18:00 hour. The [grouped table](tables/registration-windows.csv) gives the counts. A missing earlier capture does not show that a name was new.

The timing is consistent with reuse of expired names. A registration record and a prior capture do not prove an expiry, a change of owner or deliberate acquisition by an attacker. We chose the comparison after seeing the records. These results cannot tell us whether the businesses once associated with these names had any involvement. The registration comparison uses the original scan sample and adds no new websites.
