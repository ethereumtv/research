[Ethereum TV Research](../../README.md) · [Timeline](timeline.md) · [Evidence register](supplement/README.md) · [Sources](SOURCES.md)

# We uncovered a trail from the Flashbots forum to iPhone exploit kits

**Research edition · 29 December 2026**. All times are UTC. Updated with the [29 December forum comparison](supplement/forum-update-29.md). The separate 61-scan sample ends on 28 December.

**[31 December update](supplement/operator-report-30.md)** · A Discourse administrator reported a malicious theme component returning after removal. We matched both script addresses in a screenshot of the edit to the first two addresses in our earlier records. Discourse staff explained why reviewing administrator API keys alone can miss an unauthorized app. The original counts are unchanged.

On 23 December we saved the names of the files referenced by four public pages of the Flashbots forum, where people discuss how Ethereum transactions reach the blockchain. We were signed out. A file called Flashcam appeared on all four, including the homepage.

Inside the file, one instruction checked which discussion you were reading before changing its title. A second instruction could ask an outside site for code on any of those pages. It skipped the discussion check. Reading the homepage could be enough to trigger a request.

We requested the outside file separately. The response told a browser to open a hidden page. The outside domain, `googoleapi[.]help`, appeared on [Report URI’s list](https://report-uri.com/threat-intel/ios-exploit-kit-routers) of sites linked to iPhone exploit kits. That gave us a reason to follow the request. We found no evidence that a visitor received an exploit or lost funds through these forums.

[How we recovered the file](supplement/themes.md) · [What the fingerprints show](supplement/tables/fingerprints.csv) · [Earlier work on the kits](SOURCES.md)

## Two device checks

1. **What kind of device does the browser report?** Intervals described a hidden page that could load tracking code on a computer or a phone. It requested an extra file, called a loader, only when the browser identified itself as an iPhone. A computer could therefore record the page and tracking files without ever requesting the loader.
2. **Which iOS version is it running?** In related attacks, a loader could check the software version to choose an exploit. We have no verified copy of that loader from Intervals. We cannot say which versions, if any, received an exploit there.

Intervals reported that the code it recovered targeted iPhones across browsers. [Three file fingerprints](supplement/browser-comparison.md) connected its partial record to five scans in the original sample and [one more](supplement/late-archive.md) in a later check. The match stops before any exploit.

[Our wallet comparison](supplement/tables/wallet-apps.csv) distinguishes apps named in separate research from apps for which we saw search instructions in the notes. That evidence describes what related code looked for elsewhere. It cannot tell us whether anyone’s wallet was accessed through a forum.

## The ten forums

On the evening of 28 December six forums served files matching the previous day’s copies. At midday on 29 December, five no longer listed the old filenames. **Four of those five had changed files pointing to the same third address.** Looking for the old names would have found only GLPI.

| Forum | 28 December | 29 December |
| --- | --- | --- |
| SaddoBoxing | Second address | Third address |
| Failbetter Games | Second address | Third address |
| Victorious in Prayer | Second address | Third address |
| Viki | First address | Third address |
| GLPI | First address | Same file, first address |
| Roon | Second address | No homepage match |
| Intervals | No homepage match | No homepage match |
| Mudspike | No homepage match | No homepage match |
| Wiren Board | Connection refused | No homepage match |
| Flashbots | Timed out | Timed out |

First is the address in Flashcam. Second and third are different paths on the same outside domain. [Roon and Wiren Board](supplement/themes.md#two-histories-and-a-shared-compiled-portion) had previously switched from the first to the second. Wiren Board refused our connection on 28 December and returned pages with discussions the next day. We do not know why the connection failed. Flashbots timed out on both days.

All four changed files had different complete fingerprints. After excluding each file’s final source-map comment and the line break before it, all four shared the same 708 bytes. The file timestamps span two minutes and 29 seconds. They cannot establish exact edit times, common control or continued access.

[What changed and how we checked](supplement/forum-update-29.md) · [Seven file fingerprints](supplement/tables/file-fingerprints.csv) · [Compare one saved file offline](analysis/README.md#compare-one-saved-forum-file)

A missing reference describes the signed-out homepage we checked. It does not establish a full cleanup. We did not contact the third address and cannot say what it would have returned.

## What Intervals confirmed

An API key lets software act with the permissions of an account. Intervals attributed its incident to a [Discourse flaw](https://github.com/discourse/discourse/security/advisories/GHSA-6xwm-rw64-6mhg) that could give an eligible member a key with an administrator’s permissions. An administrator can change the theme, which controls what a browser loads when it opens a forum page.

The operator reported that the first key appeared on 26 December at 14:15:13. A second key with administrator permissions followed at 14:18:55. Someone used it to create a theme component at 14:24:32. The component went live two seconds later. The operator reported removing it on 28 December at 16:25:00. We have permission to cite the [timeline](supplement/tables/intervals-timeline.csv). We did not inspect the logs.

The [directory comparison](supplement/accounts.md) gives three public username spellings in aggregate. A name can recur across sites without identifying the person who made a change. We have not established the entry point for the other nine forums.

[Why the gaps between changes matter](methodology.md#what-two-71-second-gaps-can-tell-us) · [What other operators reported](supplement/disclosure.md) · [Which explanations remain open](supplement/README.md#three-explanations-we-tested)

## Beyond the forums

We compared [61 historical scans on 54 other hostnames](supplement/scans.md). A scan of Vietnam’s National Border Committee portal recorded a different opening file alongside three files that also appeared together in 13 scans of 12 other hostnames. The portal’s hidden page differed from the one reported by Intervals. These observations cannot establish government targeting, a breach at every site or a single attacker.

Three of the five domain names in the Intervals cache comparison also showed a second hidden page in separate scans. Only one had both on the same hostname. The other two involved different hostnames under the same name. [How we grouped them](supplement/scans.md#a-second-page-in-three-of-the-five-groups) · [Registration dates and older archives](supplement/scans.md#what-the-registration-dates-add)

A [separate follow-up](supplement/late-archive.md) identified two further hostnames after the cutoff, bringing the minimum to **56 other hostnames**. One had a sixth match to all three fingerprints reported by Intervals. The 54-name table and the registration analysis still describe the original sample.

## Reader guidance

- On an iPhone, go to **Settings → General → Software Update** and [install the latest available update](https://support.apple.com/en-us/118575). An update cannot tell you what happened during an earlier visit.
- If you visited Intervals between 14:24 UTC on 26 December and 16:25 UTC on 28 December, including while signed out, [read the operator’s warning](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554).
- If you see unfamiliar wallet activity, use the [official wallet guidance](SOURCES.md) for your app. Keep recovery words and private keys to yourself. Nobody needs them to check this research.
- Forum operators can [review the advisory](https://github.com/discourse/discourse/security/advisories/GHSA-6xwm-rw64-6mhg), [check current releases](https://releases.discourse.org/) and [compare their own records privately](supplement/disclosure.md#what-would-change-the-findings). Avoid posting logs or personal information publicly.

[Evidence register](supplement/README.md) · [Methods](methodology.md) · [Run the verifier](analysis/README.md) · [Redactions](../../REDACTIONS.md) · [Edition history](CHANGELOG.md)
