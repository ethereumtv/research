[Case overview](README.md) · [Methods](methodology.md)

# When did the outside request appear?

We can place the instruction in the recovered forum file on **23 December 2026**. Its response header points to a cached version on 19 December. The first source edit remains undated.

All dates below are in December 2026. Times are UTC. We give dates or wider windows for our forum visits and private outreach. HTTP Archive recorded its browser dates without a timezone, so we use the calendar dates as displayed.

| Date | Record | Limit |
| --- | --- | --- |
| 10 and 12 | Four HTTP Archive browser runs recorded the same [16 theme script names](evidence/filenames.csv). | A filename inventory cannot rule out an earlier instruction. |
| 12–20 | In [64 crawler captures](evidence/page-groups.csv), five inline blocks appear with the older stylesheets and disappear with the newer ones. | Browser and crawler pages expose different resources. |
| 13, 12:04:29 | Registry records show the outside domain’s registration through Dynadot. The record lists Cloudflare nameservers and expiry on 13 December 2027. | Registration precedes our first Flashbots observation by ten calendar days. It does not date the first use or identify who paid. |
| 13, 20:15:47–20:17:42 | [Three add-on stylesheets](evidence/stylesheets.csv) have modification times in a 115-second span. | These times apply to stylesheets. They do not date a JavaScript edit. |
| 15 | Thirteen later responses for the outside script report this modification date. | The earliest matching script response in the [saved archive index](evidence/archive-entries.csv) is from the 20th. |
| 18 | [Report URI](https://report-uri.com/threat-intel/ios-exploit-kit-routers) published its investigation of iPhone exploit kits. We found the domain in the updated list on 28 December. | The publication date cannot tell us when the team listed this domain. |
| 19, 16:58:39 | Last-modified time for the forum’s Flashcam file, recorded on the 23rd. | [Discourse’s controller](https://github.com/discourse/discourse) reads the update time for a cached asset. |
| 20–25 | Public scans covered [37 other domains](evidence/domain-profiles.csv). | No independent copy of the forum file emerged from these reports. |
| 22 | One outside script response captured on the 23rd reports the 22nd as its modification date. | Its archive digest and length match earlier responses. Two captures on the 24th report the older date with a different archive digest and no stated length. |
| 23 | Our log preserved the 1,465-byte file and four signed-out pages referencing its name. | One newsroom session supplies these observations. |
| 23 | All nine signed-out pages lacked add-on scripts on two later checks. | A change in the pages does not establish a permanent fix. |
| 23 | We emailed Flashbots after both checks. | We cannot credit our message for the earlier change. |
| 24 | Our notes record direct access to the file. [The Ether Times](https://github.com/timmrkz/the-ether-times/pull/585) reported three unsuccessful attempts to reach the forum. | Different requests can have different outcomes. |
| 24 | Our reporting notes record a private alert to [SEAL 911](https://securityalliance.org/our-work/seal-911). | The notes do not establish when Flashbots first learned of the issue. |
| 24, 14:08:48 | The Internet Archive preserved Roon’s 770-byte script. It pointed to the address in the Flashbots file. | This dates a saved copy. We do not know when someone first added the address. |
| 25, 07:11:25 and 07:33:58 | Two theme names contain numbers consistent with these times at Mudspike and Victorious in Prayer, respectively. | The saved files carry 26 December times. The numbers are editable. |
| 25, 17:00:37 and 17:32:35 | Two other names decode to these times at Wiren Board and Viki. The corresponding file times were six and three seconds later. | A close match cannot date the original edits or identify who made them. |
| 25 | Two scans of one unrelated site recorded a full page path in the hidden frame request. | Both observations concern one site outside the forum sample. |
| 26 | Eight outside locations timed out in the checks we reviewed. | These locations cannot establish worldwide availability or remediation. |
| 26, 07:37:31 | A Wiren Board scan recorded a 770-byte file. Our reconstruction using the first address matched the recorded size and fingerprint. | We could not recover the file itself. A separate request to the first address failed. The scan does not identify what made that request. |
| 26, 11:14–20:25 | Seven scans across four other domain groups recorded the second address and the frame. | They do not measure forum visitors. |
| 26 | Forum members reported antivirus alerts. One named the domain. | A recollection about earlier alerts does not date the insertion. |
| 26, 14:15:13 | Intervals says its logs show creation of the first unauthorized user API key. | This is the first key the team reported. We do not know the account’s registration time. |
| 26, 14:18:55 | A second key carried an administrator’s permissions, according to Intervals. | The second key already existed 195 seconds before the first of the three file times below. |
| 26, 14:22:10–14:24:32 | The files for Failbetter Games, SaddoBoxing and Intervals reported times 71 seconds apart. All three source maps contained the same 541 bytes. | These times come from compiled copies. We cannot date three edits or identify the editor from them. |
| 26, 14:24:32 | Intervals says someone used the second key to create a theme component. | This matches the last file time above. We had included it in our alert. The team confirmed that the timeline came from logs we have not seen. |
| 26, 14:24:34 | Intervals says the component went live, 561 seconds after the first key. | The operator did not separately identify the key used to attach the component. |
| 26 | We emailed Flashbots again. | Sending a follow-up does not establish that the issue was fixed. |
| 27, 03:33:09 | A scan of [Vietnam’s border portal](https://en.vietnamplus.vn/website-on-territorial-borders-opens-post14944.vnp) recorded four responses from the outside domain. A document and two scripts also matched 13 reports on 12 other hostnames. | The first script differed. The report does not establish a deliberate attack on the government or any infection. |
| 27 | We saved an 801-byte file naming the second address on Wiren Board’s main hostname. | The earlier scan covered a different hostname. We checked that one separately the same day. |
| 27 | Two surveys recognized 2,534 input hostnames. Eight distinct forums referenced related code. Repeat checks recorded the same eight files. | Redirects, aliases, blocked requests and different page layouts limit coverage. |
| 27 | We saved an 801-byte file on Roon that pointed to the second address. | We could compare the earlier and later files directly. The captures do not tell us who made the change or exactly when. |
| 27 | The Wiren Board hostname from the 26 December scan also served the later version. | This confirms the later address on the same hostname. We count Wiren Board once. |
| 27 | A follow-up identified theme scripts for 607 of the 1,199 original hostnames that lacked a recognized asset. No additional matching destination appeared in that group. | Coverage is still incomplete. |
| 27 | A separate lead from a source map yielded a ninth additional forum. Two checks returned the exact 770 bytes embedded in the map. | The file reported 24 December as its modification date. We cannot infer a copying direction or first edit. |
| 27, 21:44 | An administrator reported disabling a component at about 21:21 after finding unauthorized JavaScript. At 22:04 the administrator said the team was investigating how it got there. | The operator acted before our email. This notice covered a single forum. |
| 27, evening | One homepage no longer listed its file. The eight other forums, including Roon and Wiren Board, still served files matching the fingerprints we recorded earlier on 27 December. | We could not verify the state of Flashbots in this check. |
| 27 | We wrote to the team that had disabled the component and to Discourse. We asked Discourse to alert the operators privately, especially the one we could not reach directly. | On 28 December Discourse told us it could not contact those operators. |
| 27 | We sent precautionary emails to five more teams about a recurring username. Two addresses rejected the messages. We sent both again to alternative contacts. | We found no matching script on those five homepages. We count these five separately. |
| 27 | We emailed seven other teams whose forums had served related scripts. Three automated acknowledgments arrived. | We attempted to reach eight of the nine teams that evening. Automatic replies do not establish review or remediation. |
| 27 | The first GLPI message generated an unknown-mailbox notice. Its original message identifier, time, recipient and subject matched our sent copy. | Our mail provider flagged the return’s authentication. We treated this attempt as a failed delivery. |
| 28 | We wrote to Victorious in Prayer and asked the organization to forward the warning to its forum administrator. | We had now attempted direct contact with all ten organizations. We can’t confirm the handoff. |
| 28 | We emailed the registrar about the outside domain. Its reply directed us to a web form. | The registrar did not accept the report by email. |
| 28 | We submitted each external script URL separately to Google Safe Browsing. Google confirmed both submissions. | We have no confirmation of a block. |
| 28 | We submitted the domain report through the registrar’s web form. It confirmed the submission. | We have no confirmation of a takedown. |
| 28 | The registrar sent an automated acknowledgment with a case number and said it was investigating. | The message did not give a finding or confirm action against the domain. |
| 28, 00:45–11:27 | Seven public scans across six other hostnames matched the opening script from the second address. Each also recorded a familiar hidden page and two matching scripts. | The seven scans covered none of the ten forums. The matches do not establish that any visitor received an exploit. |
| 28, 01:06 and 01:09 | Two of the seven scans landed on the same hostname less than three minutes apart. The opening script matched, but the hidden page differed. | Both are in the seven above. We cannot tell why the pages differed. |
| 28 | Discourse said the 14 sites in our request were self-hosted and it could not contact the owners. It said it would alert its security team. | The list included the nine additional forums and five precautionary cases. It excluded Flashbots. No cause or fix was confirmed. |
| 28 | The registry showed [transfer restrictions](https://www.icann.org/resources/pages/epp-status-codes-2014-06-16-en) and no hold on the outside domain. | The record cannot show whether a particular request would succeed. |
| 28 | [Google’s public status page](https://transparencyreport.google.com/safe-browsing/search?hl=en) showed no warning for the domain. | The display did not establish the status of the two script URLs or the safety of any forum. |
| 28, 11:52 | We rechecked the index. The seven scans from 26 December and seven from 28 December covered 12 distinct hostnames in total. | No newer result we found had one of the ten forums as its final site. No conclusion about cleanup follows from a missing scan. |
| 28 | We resent the GLPI warning to the contact listed by the forum and verified the new message in Sent. | Receipt by a forum administrator remains unconfirmed. |
| 28, 12:25–18:20 | Four further public scans on four other hostnames matched the second opening file. The day’s total rose to 11 reports on ten hostnames. | The last scan was at 18:20 UTC. A recorded response gives no guarantee that a later visit would receive the same file. |
| 28, 16:25:00 | Intervals says the team removed the component 50 hours and 26 seconds after it went live. | We cannot infer who saw it, what code they received or when cached copies expired. |
| 28, 18:00–18:59 | Intervals and Mudspike showed newer software without the previous homepage reference. Failbetter Games, GLPI, Roon, SaddoBoxing, Victorious in Prayer and Viki served byte-for-byte copies of their 27 December files. | We had no usable response from Flashbots or Wiren Board. The check cannot establish a full cleanup or current safety. |
| 28, 18:32 | We used this cutoff for the wider comparison. After excluding a Wiren Board alias we counted 61 reports on 54 page hostnames, including 59 reports with a match for one of the two opening files. | These are overlapping samples. Do not add them to the earlier 44 reports. |
| 28, 20:10:25 | [Intervals published its warning](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554). It reports an unpatched Discourse flaw, administrator access, removal of the script, revocation of access, an update and forced forum sign-outs. | The warning gives minute precision. The specific advisory and the sequence to the second come from the operator’s separate account. |
| 28, first reply | One of the five precautionary recipients reported no suspicious staff actions or theme changes from 23 to 28 December. We asked about key requests, revoked keys, sessions and patch status. | The operator later clarified that its statement about having no active keys referred to administrator API keys. Ordinary user keys existed. |
| 28, follow-up | The same team checked its web server logs. It reported an apparent attempt to use the user API key flaw on 26 December while the forum was unpatched. The team has since updated the forum. | The operator found no new user key, unexpected theme change or evidence of success. It could not determine why the requests stopped. We did not review the raw logs. This forum remains outside the ten where we saw related code. |
| 29 | [Intervals updated its warning](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554). The team recovered part of the code. It says the code targeted iPhones across browsers and gathered browser details on all device types. | The team could not identify which versions of iOS were vulnerable. The report does not establish that an exploit reached a phone or that anyone lost funds. |
| 29, follow-up | Three file hashes reported by Intervals matched the [same set of files](supplement/browser-comparison.md) in five earlier scans of five other hostnames. | The operator described a browser cache. We did not examine the device. The scans show which files matched, without establishing that an exploit ran. |
| 28, after 18:32:46 | [Two later reports](supplement/late-archive.md) matched the second opening file and both later scripts. One included the page reported by Intervals. | We identified the overlap on 29 December. The original set of 61 reports remains unchanged. |
| 29, 07:06:37–07:09:06 | Four changed files [carry modification times 149 seconds apart](supplement/forum-update-29.md). | The headers give file times. We cannot identify an editor or exact theme edit time. |
| 29, midday | Five forums served related code. Four public homepages showed no match. The Flashbots connection timed out. | [Ten comparison records](supplement/tables/forum-status.csv). We did not contact the third address or verify a complete cleanup. |

## Why there is no firm start date

The dates on the 15th and 19th come from two separate servers and concern two different files. An address can be written into code before it serves anything. The timestamp of a later build can also outlive an earlier source change. A version history of the component and contemporaneous deployment records would help distinguish those possibilities.

[How we compared the archive entries](methodology.md) · [Check the tables](evidence/README.md)
