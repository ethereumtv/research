[Case overview](README.md) · [Evidence guide](evidence/README.md)

# How we tested the Flashbots evidence

How did we connect the other forums to Flashbots? What could the forum file do? Can the archives tell us when the outside instruction appeared? Do differences between scans show that visitors received different treatment?

This is a retrospective comparison. We had already seen the results when choosing some of the checks, including the time split below. We use counts and sensitivity checks to show how the answers depend on those choices.

## The 29 December update

For the [two-day comparison](supplement/forum-update-29.md), we started from the same ten names. We compared the earlier evening sample with the following midday sample in UTC. We recorded connection failures separately. For public homepages that responded, we checked the earlier filename and compared the first-party theme files referenced by those pages. We treated responses as bytes. We did not execute them, follow the third outside address, use a member account or test a vulnerability.

We compared full SHA-256 values first. For the compiled portion, we removed the trailing source-map comment and its preceding line feed. The earlier and later byte counts in the [file comparison](supplement/tables/file-fingerprints.csv) can be checked against the earlier [archive pairs](supplement/tables/archive-pairs.csv). The unchanged 28 December files matched the corresponding 27 December records. The address-only difference comes from a separate comparison of two saved versions. The redacted tables cannot reconstruct that comparison.

For the [scan groups](supplement/scans.md#a-second-page-in-three-of-the-five-groups), we removed the portal and grouped the remaining .com and .net hostnames under each registered name. We used the distinct mobile and www labels to distinguish an observation on the same hostname from one elsewhere under the same name. Our [registration calculation](supplement/scans.md#what-the-registration-dates-add) compares 2026 registration records with pre-2026 archive dates, counting one record per name. The public checker tests the arithmetic of the grouped date table. It cannot authenticate the registration records.

## What Intervals confirmed

On 10 November Discourse published [a user API key advisory](https://github.com/discourse/discourse/security/advisories/GHSA-6xwm-rw64-6mhg). The advisory covers signed-in members allowed to create user API keys. On open-registration forums, the default includes members at Trust Level 0. Eligibility depends on the settings in effect at the time. The advisory explains the flaw. It names none of the forums in this investigation.

A [user API key](https://meta.discourse.org/t/user-api-keys-specification/48536) allows an app to act on a member’s behalf within the permissions granted to it. On affected versions a member with permission to create keys could obtain one tied to another account. If it carried an administrator’s authority to edit the theme, the key holder could change the theme on the administrator’s behalf. The member’s own role could stay the same. For that reason a public directory cannot rule this route in or out. The profile spellings we published are research clues. The public directories do not identify a key, an editor or a common account holder.

The [public Intervals warning](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554) gives an exposure window from 26 December at 14:24 UTC to 28 December at 16:25 UTC. It reports an unpatched Discourse flaw and administrator access. It does not identify a specific advisory or a user. On 29 December, Intervals reported recovering part of the code. According to the team, it targeted iPhones across browsers and gathered browser details across device types. The team could not identify which versions of iOS were vulnerable. The team found no evidence of access to training app accounts or training data, attacks on visitors’ phones or data loss. It did not rule them out.

Separately, Intervals attributed the incident to the advisory above. The Intervals team confirmed to Ethereum TV that the five Intervals event times in our [timeline](timeline.md) came from the forum logs and agreed we could cite them. The team sent the timeline as an AI-assisted summary and then confirmed its source. We did not examine the logs. We have withheld the correspondence and the link between the forum and the username.

Intervals linked the flagged account to the creation of both keys. The second key followed the first by 222 seconds and carried administrator permissions. Someone used it to create the theme component 337 seconds later. The forum began using that component two seconds after creation. Intervals did not separately identify the key used to attach it. The operator reported removing the component after 180,026 seconds, revoking both keys, suspending the account and updating Discourse. The removal time does not date each of those other actions.

We had included 14:24:32 UTC in our alert. Intervals says that second came from its own logs and marks creation of the component. The account of those logs gives the timestamp a meaning we could not infer from a public file alone. The second key existed 195 seconds before the earliest of the three file timestamps below. We cannot infer how the other forums changed from this sequence.

A separate [browser comparison](supplement/browser-comparison.md) found all three file hashes reported by the operator together in five third-party scans. This addresses which files matched. It cannot identify what executed on a phone.

### What two 71-second gaps can tell us

The source maps for Failbetter Games, SaddoBoxing and Intervals contained identical 541-byte inputs. The first 706 compiled bytes also matched. Their full responses differed because of a site-specific note. The three files reported 14:22:10, 14:23:21 and 14:24:32 UTC on 26 December. The script and its source map on each forum share [one timestamp source](https://github.com/discourse/discourse/blob/94d7d5fcceb8a998e6c5292ba3ab0fe317ac74dc/app/controllers/theme_javascripts_controller.rb#L69-L80). We counted three observations. The same code can be processed when a theme is [saved](https://github.com/discourse/discourse/blob/94d7d5fcceb8a998e6c5292ba3ab0fe317ac74dc/app/models/theme.rb#L146-L179) or [read later](https://github.com/discourse/discourse/blob/94d7d5fcceb8a998e6c5292ba3ab0fe317ac74dc/app/models/theme.rb#L603-L617).

We selected 795 comparison hosts whose newest dated theme file fell in the 30 days ending 26 December. Among 6,112 three-host combinations spanning at most 142 seconds, 69 had equal positive gaps. One combination also had two 71-second gaps. We had to pick the first, seventh and thirteenth observations in a burst on 15 December to see it. There were no intervening observations in the three-forum sequence on 26 December within our comparison set. The intervals overlap, and we picked the question after seeing the pattern. Those counts cannot give the odds that the changes were automated. The other four matching files also carried 26 December cache dates. None fell exactly on the repeating 71-second schedule implied by the three afternoon times.

### Comparing the later pages

Earlier Internet Archive homepages from 19 December at Intervals and 21 December at Failbetter Games lacked the later reference. We also checked archived pages dated 24 December. On each forum the archived pages and the 27 December pages reported the same software revision and listed the same stylesheets in the same order. The pages preserved by crawlers can omit some scripts. We saw the kind of script at issue on the later crawler pages, which makes the comparison useful. It still cannot date an edit, exclude a different theme selection or establish what every browser saw.

For the 18:00–18:59 UTC check on 28 December we compared retained homepage responses, software labels and full script files with 27 December. The saved summary’s byte count and hash differed from its accompanying file list. We based this comparison on the original pages and response bodies. The six matches were identical byte for byte. Intervals and Mudspike reported newer software and dropped the old reference. Flashbots and Wiren Board yielded no usable page. We cannot tell whether a complete cleanup occurred from one page.

## Registration and the wider scan sample

The public registry’s registration event for `googoleapi[.]help` reads 13 December 2026 at 12:04:29 UTC. The snapshot we used lists Dynadot and two Cloudflare nameservers. The expiry date is 13 December 2027. Those fields establish a chronology. They cannot identify the registrant, a payer, a hosting arrangement or the first malicious use. Our first retained Flashbots observation was ten calendar days later. The Roon archive already contained the earlier script on 24 December.

[Report URI’s research](https://report-uri.com/threat-intel/ios-exploit-kit-routers) is dated 18 December. Its attached list changes. We verified the domain in the list we read on 28 December. That does not date its addition. The list includes lookalikes such as `claudflares[.]com`, `applecache[.]top` and `binance-2026[.]com`. Eleven of 24 selected names had results in a separate historical search. The selection was informal. An index hit says nothing by itself about whether a host was online that day or who controlled it. We have no evidence implicating the brands these names resemble.

Report URI’s nearly 10,000 pages come from its own investigation of a routing path. A name that resolves in DNS can return an internet address even when a server fails to respond. That is why we distinguish resolution from script delivery. Our forum investigation adds evidence about the themes and one operator’s account of key use. We make no claim of priority or attribution to one group.

### How to read the 54 names

We checked [urlscan’s public index](https://urlscan.io/docs/search/) through 18:32:46 UTC on 28 December, matching the retained set of 55 page hostnames exactly. We used the final page field after any redirects. The historical index returned 64 reports. The 62 matching the saved names cover 20–28 December. One report’s final host was a Wiren Board alias. That report recorded a failed outside request and belongs to the forum evidence. Removing it leaves 61 reports on 54 other hostnames. We did not add other results outside that saved set. Twenty-three of the 61 have a different submitted hostname or no exact match to it. Removing just the initial www or mobile prefix for comparison reduces 54 to 49 strings. Neither count measures unique operators.

We joined the report identifiers in the domain results with the identifiers from separate SHA-256 searches. Each report counts once. The first opening file occurred in 41 reports on 36 hostnames and the second in 18 reports on 16. The groups do not overlap here. The first 41 are the same reports in the earlier two-service comparison. The other three in that set of 44 came from URLQuery and listed the fingerprint separately. They do not extend the 61.

Eleven of the 54 hostnames first appear on 28 December within this selection. That day has 12 reports. Eleven reports on ten hostnames matched the second opening file. Four of those reports came after our morning review. Seven earlier reports on six hostnames matched that file on 26 December. All 18 also contain both later script fingerprints. Five match one hidden page and 13 match the other. The index records that files appeared in the same scan. It cannot say which request caused another or which code ran.

### Why the Vietnam result matters

The [Vietnam News Agency](https://en.vietnamplus.vn/website-on-territorial-borders-opens-post14944.vnp) identifies `biengioilanhtho[.]gov[.]vn` as the address launched by the National Border Committee under the Ministry of Foreign Affairs. One scan on 27 December at 03:33:09 UTC recorded four outside responses. The opening script had a different fingerprint. The document and two further scripts match 13 reports on 12 other hostnames in the second group. A report that matched the first opener on 25 December also matched the document. These are matches across separately recorded responses. The portal’s report is distinct from the Wiren Board report, whose outside request failed.

The remaining name, `www[.]mm-authorizedtours[.]com`, matched the domain but none of those six file fingerprints. We have no evidence of intentional government targeting, a compromise at each listed organization or successful infection. A hostname can change owners, redirect to other content or display third-party material. The [hostname table](supplement/tables/observed-page-hosts.csv) lists the historical names with broken dots so readers can compare their own records without visiting.

## The Flashbots observation

We checked the 1,465 recovered bytes against the SHA-256 recorded during our 23 December investigation. The match checks recovery from that log. The four signed-out pages linked to the file by name. They do not give us four independent captures of its contents.

We read the instructions to see whether the outside request depended on the check for a particular topic. It did not. A browser might still block a request, receive a different response or never run the file. The public tables cannot replay a visitor’s session.

## How the other forums connect

On 27 December we examined signed-out public pages drawn from a forum directory, lists of cryptocurrency forums and previously indexed pages that loaded Discourse theme scripts. A first pass recognized 2,356 of 2,829 input hostnames. A second recognized 178 of 440. The combined total of 2,534 input hostnames reduced to 2,522 final hostnames after redirects. Several hostnames can still represent the same forum. The [survey totals](evidence/forum-survey.csv) count two additional positive hostnames as aliases of a forum already observed.

The checker looked for a Discourse generator tag and a particular form of theme asset address. Of the recognized rows, 1,199 yielded no matching asset address. Of 8,611 asset requests, 8,600 returned HTTP 200, eight returned 403 and three had no recorded status. One reached the read limit. Of 981 follow-up requests for recently changed files, 978 returned 200. Neither the sample nor the method supports an estimate of the percentage of all Discourse installations affected.

We matched each of the eight script tags to a theme ID, an entry in the page’s active theme list and a source map describing code in the Head field. The first-pass response fingerprints agreed with the separately saved files and the subsequent recheck. Seven files had the same 707 bytes before the final source-map comment. The other had 676. Both forms have a check to avoid running twice. The code names two distinct full addresses on the domain identified by [Report URI](https://report-uri.com/threat-intel/ios-exploit-kit-routers). A page reference, a successful network response and the execution of code on a device are different observations.

### A ninth forum outside the surveys

A source map helps developers connect the code a browser receives to the text used to produce it. In a Viki map saved on 27 December, the embedded source text included a comment naming GLPI, a site outside both surveys. The script delivered to the browser ended with a comment naming its own site instead. The older comment alone did not establish that the other forum had served the file.

In a [separate follow-up](evidence/forum-followup.csv), two captures on 27 December returned a file from that ninth forum. Its signed-out homepage referenced the asset. The full response matched all 770 bytes of the earlier embedded text, including the comment and final line break. The 676 bytes preceding that comment matched the first forum’s code. These observations support reuse, but cannot distinguish direct copying from a shared source. The file reported a modification time of 24 December at 07:28 UTC. That is a cache timestamp.

The follow-up also revisited the 1,199 earlier inputs with no recognized theme asset. We recognized 1,198 Discourse pages and found theme scripts on 607. Two broad detector flags failed the destination check. We received at least one HTTP 200 theme response for 605 of the 607. A repeat check of the 591 recognized pages without a script address still found none. One of the 1,199 did not return a recognizable Discourse page. These repeat visits add no new inputs to the original sample. The separately chosen ninth forum is excluded from all original survey denominators.

Across the original two passes and the recheck, 1,939 of the 2,534 original input hostnames yielded at least one HTTP 200 theme script response. The remaining 595 did not. Of 12,637 requests, 12,615 returned 200. Twenty-eight responses reached the 600,000-byte read limit, so we cannot assume that we saw every byte. For 1,904 input hostnames every recognized theme script returned 200 below that limit. None of these counts measures people or unique installations.

### How we traced two changes of address

In the [file comparison](evidence/forum-code.csv), two of the nine additional forums pointed to the address in the Flashbots file on 27 December. Seven used the second address. We found evidence that two of those seven had used the first address earlier. We count each forum once, even when we have more than one capture or hostname for it.

**Roon.** On 24 December at 14:08:36 and 14:08:48 UTC, two archived category pages named an earlier theme file. The Internet Archive preserved the 770-byte response at 14:08:48. We could read the first address in that file. Our saved response on 27 December was 801 bytes and named the second address. The earlier and later files appeared under the same theme ID on Roon.

**Wiren Board.** The scan on 26 December recorded the earlier theme file at 07:37:31 UTC. The scanner recorded a file size, an asset name and a SHA-256 fingerprint, plus a failed request to the exact address present in Flashcam. The scanner did not identify which script made that request. We did not recover its stored body.

[Discourse appends a source-map comment](https://github.com/discourse/discourse/blob/4abc00f560c86c222747b1cd40148755d9852f8a/app/controllers/theme_javascripts_controller.rb#L18-L34) containing an asset identifier and a site name. All nine captured files fit this format. Using the 676-byte portion from the first group and the comment implied by the earlier scan gave the recorded size of 770 bytes and an exact SHA-256 match. The 707-byte comparison gave 801 bytes and a different digest. Two calculations agreed using the same evidence. The reconstructed Wiren Board file and the recovered Roon file shared the same 676 bytes before their site-specific comments. Their full fingerprints differed. The historical comparison relies on the accuracy of the scanner’s fingerprint. We are withholding the site-specific values.

On 27 December we saved the 801-byte version on Wiren Board’s main hostname and on the hostname in the earlier scan. Both named the second address. In the comparison on the same hostname, 66 of 67 script paths kept their positions. The later file occupied the remaining position. We could infer the earlier theme association from its position and filename. We could read the association directly for Roon.

In a follow-up that evening, the files on both forums still matched the ones we saved earlier on 27 December. The observations establish a sequence. They do not identify the editor, the exact time of either change, a common cause or what ran on a reader’s device.

### What the software versions tell us

The eight survey matches reported three version labels in the 2026.10.0 family and seven distinct revisions. The separately identified forum had an eighth revision in the same family. In the first pass we found eight matches among 81 rows classified as earlier 2026.10.0 builds. We found none among 1,737 rows classified as patched across multiple releases. Of those 1,737, 998 yielded no recognized theme asset and just nine reported 2026.10.1 or 2026.10.2. The second pass added 14 earlier-build rows after excluding two known aliases. One other first-pass row in this family was unclassified.

These labels reflect public version data and available revision comparisons. We could not verify installed patches or private backports. Two of the eight survey matches reported a release-branch revision that diverged from the mainline comparison. Discourse’s [November maintenance release](https://releases.discourse.org/changelog/v2026.10.1/) included 38 security fixes. Choosing one of them as the entry point would require evidence that these observations cannot supply.

The times in four theme names are an interpretation of ten-digit suffixes as Unix seconds. One suffix preceded a file timestamp by three seconds. Another preceded the historical file timestamp in the 26 December scan by six seconds. The names are editable. A member’s recollection of weeks of antivirus warnings cannot date the first insertion either.

## How we documented outreach

Our [timeline](timeline.md) uses UTC. Our sent mail records show when we wrote to Flashbots on 23 and 26 December, to Discourse and 13 forum teams on the 27th and to the organization behind the last forum and the domain registrar on the 28th. The 24 December contact with SEAL 911 comes from our reporting notes. The [case overview](README.md#the-ten-forums) names the ten forums. We withhold private correspondence, direct links to the affected pages and identifying details beyond the three username spellings already visible in public directories.

At 21:44 UTC on 27 December, a Mudspike administrator posted that the team had disabled a component at about 21:21. A follow-up at 22:04 said the original change was still under investigation. Both posts preceded our email to that team. We have no basis to credit our message for the removal.

We compared the evening check on 27 December with the earlier captures for each of the nine forums. Eight still served files with the same byte counts and SHA-256 fingerprints. The remaining homepage no longer listed the file. This check covered signed-out pages and the scripts they referenced. It cannot establish that every page was clear, that a direct file address had stopped working or that any visitor received an exploit. The same check returned no usable Flashbots page.

Two saved sets of public directory results from 27 December agreed on all eight matches among the nine additional forums. Six listed `adsddsd`, one listed `adsddsd009` and one listed `adsddsd009_47`. We found no match in the ninth directory. We had no comparable directory response for Flashbots. Of five additional communities that we emailed as a precaution, four listed `adsddsd` and one listed a variant. We found no matching script in the material checked on their homepages. We counted none of those five as a code match. The directories do not establish that one person ran the accounts or that any account changed a theme.

Across those two groups we counted ten exact matches for the username, six among the nine additional forums with related code and four among the five precautionary contacts. Three directories had variants. We counted each forum once. The two sets of ten overlap at six forums. We do not have registration times for all the accounts. We cannot infer a common signup day, a sequence of visits by one person or who controlled any two accounts.

One precautionary recipient initially reviewed the account, staff actions for 23–28 December, themes, API keys and webhooks. It found no suspicious staff activity or theme changes. The operator later corrected the scope of its statement about active keys. It had no active administrator API keys. Regular user API keys existed.

After we asked about earlier requests, the same operator checked its web server logs. It reported an apparent attempt to use the user API key flaw on 26 December. The forum was running an affected version and has since been updated. The operator saw a device request, then no recorded authorization or key retrieval by that client. A request can leave a trace even when the forum never issues a key.

The operator found no user key created on or after 26 December, no indication of a deleted key and no unexpected new staff sessions among those still present. Its web logs went back to 21 December. The team could not establish why the requests stopped. Our source is the operator’s written account. We have not seen the underlying logs. These observations do not establish who controlled the account, who made the requests or whether the same person acted elsewhere.

We counted each organization once, including Flashbots. Of the nine other organizations with a matching script, we emailed eight on 27 December and asked Discourse to alert the ninth privately. On 28 December we wrote to that organization at a public address and requested a handoff to its forum administrator. Two of the five precautionary emails bounced and we sent both again to alternative contacts. Automated replies from three support systems do not confirm human review.

The first GLPI email appears in Sent on 27 December. We also found a delivery failure reporting an unknown mailbox. Our mail provider flagged the return’s authentication. Its recipient, original message identifier, subject and timing match the sent message. We treat that delivery attempt as failed. Three saved copies of the forum’s contact information agreed on another address. We verified the resend in Sent on 28 December. That establishes an attempt. We cannot confirm that the administrator received the message.

On 28 December, Discourse said it did not host the 14 sites in our request. We compared the list with our records. Nine had matching code. We flagged the other five because of a similar username and found no matching script on their homepages. The list excluded Flashbots. Discourse said it could not contact the owners and would alert its security team about its own hosting service. We have no confirmation of that internal review or what it found. The response establishes neither a cause nor a fix.

The saved registration record identified the registrar. Its reply said it required a web form, so we used that form to report the external domain. We also sent Google Safe Browsing a separate report for each script URL. All three forms confirmed submission. The registrar also sent an automated receipt with a case number. We have no confirmation of a block or takedown. We did not submit the forums as malicious sites.

On 28 December, the public .help registration record showed `clientTransferProhibited` and `serverTransferProhibited`. We saw neither `clientHold` nor `serverHold`. [ICANN explains](https://www.icann.org/resources/pages/epp-status-codes-2014-06-16-en) that transfer locks restrict a change of registrar. They do not suspend a domain. That day [Google’s public status tool](https://transparencyreport.google.com/safe-browsing/search?hl=en) showed no unsafe content for the domain. The two submitted script URLs were more specific. These observations cannot establish whether a browser blocked a particular request, whether a report was acted on or whether a forum was safe to visit.

The 16 tables cover the original technical comparisons. The offline checker verifies the package and reproduces the table calculations. It cannot verify withheld messages, member records, the later operator notice or submission confirmations. The later scans and outreach checks below are separate observations. The historical count in the file comparison includes the recovered Roon response and the Wiren Board fingerprint.

## Which version of the frame appeared?

The original 44 reports below compare two exact fingerprints. A new [breakdown by frame version](evidence/frame-versions.csv) answers a different question. A 743-byte page archived on 20 December referred to the suspected version-selection file. That page matched two reports. Omitting only an analytics line left 376 bytes that matched ten more. All twelve also recorded the suspected selection file’s fingerprint. None of those twelve matched the particular page fingerprint used in the original comparison. This result explains why an exact-match count of zero cannot rule out the two resources appearing together in other forms.

The 40 reports with paired opening and frame responses include the original 38 with detailed cache data and two more. In 38 the first page was at the site root. The other two were visits to one unrelated hostname on 25 December. The opening requests sent only the origin in the Referer header. Both frame requests sent the full path, consistent with the [referrer policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy#unsafe-url) specified by the opening code. Neither example tested a query string. We have no equivalent request trace for a forum visitor.

Separately, seven scans of six hostnames across four domain groups on 26 December matched the second address. The response fingerprints fit the archived frame-opening code with the placement identifier changed. All seven recorded the frame and two related scripts. None recorded a request for the known selection file at that address. We did not establish the behavior of the two scripts from filenames. Seven scans do not represent seven new forum incidents or seven people.

### The morning comparison through 11:52 UTC on 28 December

We checked [urlscan’s public index](https://urlscan.io/docs/search/) for existing reports after our evening forum check on 27 December. We compared the index results with a second search by the earlier file’s SHA-256 fingerprint, then read the public request records. We did not order new scans or visit the forums or the outside domain for this follow-up. At 11:52 UTC the index comparison identified seven additional reports matching the opening script associated with the second address.

All seven tasks began between 00:45 and 11:27 UTC on 28 December. We use the task time rounded down to the minute. The six distinct final hostnames did not overlap the six in the earlier seven reports. Counting both dates gives 14 reports across 12 hostnames. We count each hostname once per date, including the hostname that appeared twice on 28 December. A hostname can be one of several serving the same site.

Each of the seven reports showed a successful response matching the 418-byte opening script, a hidden document matching one of the two previously recorded versions and the same two following script fingerprints. Four matched one document version and three the other. Across both days the same versions appeared ten and four times respectively. The fingerprints establish a content match. The exact request URL for each match, the purpose of the two scripts and delivery of an exploit remain unverified. These records concern other websites. They are separate from the 44 reports about the address in Flashcam. The search turned up no newer result with one of the ten forums as the final site. A gap in coverage cannot verify a cleanup.

Two scans of the same final hostname started at 01:06:43 and 01:09:19 UTC on 28 December, approximately 156 seconds apart. Their opening and following script fingerprints matched but their hidden document fingerprints differed. The earlier report included an analytics request that did not appear in the later report. Differences in the path, browser, network or timing could matter. These observations cannot establish that the site deliberately selected a visitor or that the two visits followed an identical route.

The underlying site and scan identifiers, unredacted files, comment text and visitor paths are withheld. The public tables support arithmetic checks. They cannot independently establish provenance or reproduce these private file comparisons.

## What the wallet risk means

The wallet list and the distinction between listed apps and search instructions come from our original review notes on later code for iOS 18. The preserved Flashcam file and the 418-byte script do not contain the wallet list. We have no record showing a forum visitor received that later code. The sixteen CSV files cannot verify those observations.

Six apps were listed. The notes describe searches for recovery phrases or passwords in MetaMask, imToken, TronLink and TokenPocket. They record no comparable search for Trust Wallet or Coinbase Wallet. A search routine for Tonkeeper was present even though the app was absent from the list. We cannot infer successful access to any wallet from those instructions.

[Kaspersky’s December report](https://www.kaspersky.com/about/press-releases/kaspersky-uncovers-iphone-attacks-using-coruna-and-darksword-to-steal-cryptocurrency-and-hijack-instagram-and-telegram-accounts) describes attacks using Coruna and DarkSword against wallet apps including MetaMask and Trust Wallet. Its [third-quarter report](https://securelist.com/malware-report-q3-2026-mobile-statistics/121844/) describes wallet recovery phrases targeted in an August campaign involving DarkSword. These reports document attacks elsewhere. They do not identify a Flashbots victim.

[Trust Wallet’s explanation of recovery phrases](https://trustwallet.com/blog/security/private-key-vs-recovery-phrase) and [its description of multi-chain wallets](https://trustwallet.com/blog/academy/multi-chain-support-explained-why-trust-wallet-is-more-than-just-ethereum) explain how one phrase can give access to accounts on more than one network. Ether and bitcoin are examples of what a thief could move if that phrase were enough to control those accounts. The evidence does not establish that either asset or any particular wallet app was targeted through the forum.

## How we tested the December change

**Browser records.** We compared four HTTP Archive [page records](https://httparchive.org/docs/reference/tables/pages) with their [request inventories](https://httparchive.org/docs/reference/tables/requests). The browser dates were 10 and 12 December, with desktop and mobile observations on each date. We counted distinct theme script names without extensions or query strings. The four lists agreed, including their list digests. A separate inventory on 23 December used different collection software.

The [filename comparison](evidence/filenames.csv) gives 15 shared names, one earlier name that dropped out and three names present only in the later inventory. The inventory cannot recover the earlier file contents.

![Each earlier HTTP Archive run recorded 16 theme script names. The 23 December inventory had 18. The two sets shared 15 names and came from different tools.](graphics/03-comparison.png)

The three later-only names correspond to Flashcam, The MEV Letter Explorer and the Agentic MEV Day reader. The earlier name that dropped out appears to belong to Explorer. Different collection methods could affect which names appear.

**Crawler records.** We selected successful HTML captures from 12 to 20 December in the saved Internet Archive index. We grouped pages by the versions of three add-on stylesheets. Three main-theme stylesheets kept the same saved contents across the comparison. The [add-on stylesheets](evidence/stylesheets.csv) changed. Their later modification times span 115 seconds.

| Group | Captures with five blocks | Excluding the matched page type |
| --- | ---: | ---: |
| Older stylesheets | 35 of 35 | 20 of 20 |
| Newer stylesheets | 0 of 29 | 0 of 17 |

The [64 captures](evidence/page-groups.csv) cover 60 distinct addresses. We compared full addresses before removing identifying details. Three addresses occur in both groups. Each went from five inline blocks to zero. All three belong to one page type. Each appears once in each group. A fourth address appears twice in the newer group only. We omit the page type, individual capture dates and full page sizes to limit identification.

**Size check.** On a separate archived page, we measured [five elements](evidence/inline-blocks.csv) in decoded HTML. We counted 5,601 bytes of code, 480 bytes of tags and five line feeds. Their sum is 6,086 bytes.

Two [same-address pairs](evidence/matched-pages.csv) had one candidate on each side and both shrank by 6,086 bytes. The third address was also an exact match in the index. In the separate table of decoded sizes, two earlier records have the same timestamp and page type. We could not assign a unique earlier size to that address. The two possible losses are 6,086 and 6,113 bytes. We excluded that pair from the exact-match claim.

![Two pages each shrank by 6,086 bytes. On another archived page five inline blocks occupied 5,601 bytes of code, 480 bytes of tags and five line breaks. The sizes cannot tell us where the code went.](graphics/05-blocks.png)

As a check, we paired the 15 earlier captures of this page type with the 12 later ones. Excluding the three same-address pairs left 177 comparisons between different addresses. Using archive order to assign sizes, four also gave a 6,086-byte difference. The count changes under the alternative assignment, and the pairs reuse observations. The grouped tables let readers check the denominator only. A matching length cannot prove identical contents or identify where the five blocks went.

## Why the dates cannot establish an edit window

We kept the forum component’s metadata separate from the outside script’s metadata. In the [Discourse source](https://github.com/discourse/discourse) we reviewed, the theme JavaScript controller reads an update time from a cached record. The relevant files are `app/controllers/theme_javascripts_controller.rb` and `app/models/javascript_cache.rb`. The public source can change over time. If the forum followed that code, 19 December at 16:58:39 UTC is a useful lead for the captured build. The record cannot show whether a particular line was already present in an earlier build.

The [17 archive entries](evidence/archive-entries.csv) for the outside identifier comprise 14 script responses with saved headers, two [revisit records](https://iipc.github.io/warc-specifications/specifications/warc-format/warc-1.1/#revisit) and one separate HTML response. The revisits point back to earlier material. They add no new measurement of script length here. The HTML belongs to another resource.

Of the 14 script responses, six explicitly state a length of 418 bytes. All six share an archive digest and belong to the same archive collection family. Eight omit the length. In a follow-up, the uncompressed 418-byte opening file preserved on 20 December matched the SHA-256 recorded for the outside script. The digest of a compressed archive record and the digest of its decoded contents are different measurements.

One 418-byte response captured on 20 December reports 15 December as its modification date. A response captured on 23 December shares its archive digest and length but reports 22 December. Two captures on 24 December report the older date with a different archive digest and no stated length. Under [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.8.2), a modification time describes the selected representation. It gives no reliable creation date for an address or for a line referring to that address.

## Did different visitors receive different content?

### Why a laptop and an iPhone could show the same discussion

**Is the browser on an iPhone?** Intervals described a page that could load a tracker on any device. Only a browser identifying itself as an iPhone would request the loader. That explains how a laptop could record the page and tracker without the extra file. The site could send the same page to both devices.

**Which version of iOS is it running?** [Report URI](https://report-uri.com/threat-intel/ios-exploit-kit-routers) describes related loaders that used the version to choose an exploit. The first page would have no need to do that itself. We haven’t recovered the loader from Intervals. We can’t confirm whether it checked the version, which versions were at risk or whether an exploit reached a visitor.

**The two sets of scans answer different questions.** The seven scans from 26 December covered six other hostnames and matched the opening script at the second address, the one Intervals used. They recorded a file named as a tracker and no request for the suspected loader. The filename alone can’t establish what the file did. The twelve matches for the loader fingerprint came from earlier scans associated with the first address. Those earlier scans show that other versions of the page could behave differently. A missing request alone can’t identify a visitor’s device.

### Start with reports, then count domains

We selected 44 distinct reports containing the outside script’s fingerprint. They cover 37 other primary domains. Forty-one reports tie the fingerprint to a response on 34 domains. Three reports list it separately on three more domains. This is a sample selected for a match. It cannot estimate how widespread the script was.

We compared two exact fingerprints. One identifies a specific version of the hidden page in our notes. Other versions are excluded from this column. The other identifies the file we interpreted as selecting an exploit by iOS version. Here a match means the report contains that fingerprint. A missing fingerprint does not establish that the request never happened.

| Test | Original page fingerprint | Selector | Both exact matches |
| --- | ---: | ---: | ---: |
| All 44 reports | 18 | 12 | 0 |
| 41 response-linked reports | 17 | 12 | 0 |
| Domains with a match anywhere, out of 37 | 16 | 10 | 0 |
| One report per domain, across all 128 selections | 15–16 | 10 | 0 |

The “Both” column counts both matches in one report for the report rows, and anywhere on the same domain for the domain row. No domain has both matches, even across separate reports. Seven domains occur twice and 30 occur once. The [checker](analysis/verify.py) reconstructs the [grouped profiles](evidence/domain-profiles.csv) and enumerates all 128 ways to keep one report per domain. Exactly 64 selections retain 15 hidden-page matches and 64 retain 16. The range describes the effect of selection. It is not a confidence interval.

### Compare repeat visits

The [38 detailed reports](evidence/scan-periods.csv) are already in the 44. They cover 35 hostnames on 33 domains. [Five domains occur twice](evidence/repeat-pairs.csv). Only three pairs use the same hostname, and all three changed scanner country.

In one of the three, the hidden-page fingerprint changed and so did the presence of a request for an analytics beacon. Neither scan in that pair recorded a selector request. No pair changed the tracker fingerprint, the control fingerprint, recorded selector-request status or recorded HTTP 200 status for a separate collection request.

The two further reports with location data repeat a domain, with different page fingerprints and different beacon observations. The follow-up confirmed a hostname match for that pair but did not recover equivalent cache data. The seventh repeated domain lacks a page fingerprint in one report. This leaves no same-host, same-country experiment.

### Test an ordinary analytics explanation

[Cloudflare documents an option](https://developers.cloudflare.com/web-analytics/get-started/) to exclude the European Economic Area, the UK and Switzerland from its web analytics. We grouped scans by reported scanner country. We did not observe the server’s location decision or settings.

| Sample | Beacon inside that group | Beacon outside |
| --- | ---: | ---: |
| 38 detailed reports | 0 of 27 | 11 of 11 |
| Two additional reports | 0 of 1 | 1 of 1 |
| Combined | 0 of 28 | 12 of 12 |
| Excluding the two largest country groups | 0 of 19 | 7 of 7 |

Only three countries account for the 12 outside observations. This [pattern](evidence/analytics.csv) is consistent with ordinary analytics behavior. A report-level beacon does not identify which page requested it. We cannot assign every byte difference to that request.

### Check time and caching

We chose 10:00 UTC on 22 December after seeing a gap of about four and a half hours between the last exact selector and first reference-page scan tasks. The 38 detailed reports use a consistent task clock. The three URLQuery reports instead record a first script request. We excluded them from this time comparison.

All 12 [earlier detailed reports](evidence/scan-periods.csv) on ten domains recorded a selector request. None of the 26 later reports on 23 different domains did. Dropping 22 December gives 10 of 10 before and 0 of 11 after. No detailed domain spans both periods. Changes over time and the mix of sites remain inseparable.

The [control file](evidence/file-controls.csv) had the same fingerprint in all 38 reports. In these 38 reports the hidden page had four fingerprints and all 38 responses were marked `DYNAMIC`. A separate tracker had two fingerprints and all 38 responses were [cache hits](https://developers.cloudflare.com/cache/concepts/cache-responses/). This weakens a simple cached-page explanation for the hidden page and makes caching plausible for the tracker.

Tracker A coincided with a recorded collection response of HTTP 200 in 21 of 23 reports. Tracker B coincided with none in 15. In the later period the split was 10 of 11 against 0 of 15. Yet no later [network location group](evidence/cache-groups.csv) contained both trackers. Removing the two groups with tracker B leaves only tracker A. A [network suffix](https://developers.cloudflare.com/fundamentals/reference/http-headers/#cf-ray) is a rough location measure. These data cannot isolate a tracker effect or tell us what a request contained.

**Bottom line.** Two scans of one host recorded different page fingerprints. Ordinary analytics, changes over time, different sites and different network locations remain plausible explanations. We have no basis to say which visitors, if any, received an exploit.

[Evidence guide](evidence/README.md) · [Edition history](CHANGELOG.md)
