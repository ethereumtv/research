[Evidence register](README.md) · [Tables](tables/README.md) · [Archive and cache methods](../methodology.md)

# How two versions appeared on the same forums

The two addresses below describe the historical files through 28 December. The [29 December comparison](forum-update-29.md) records a third address on four forums.

## The file that started the investigation

The Flashbots homepage, Latest, About and a discussion referenced the same add-on filename in a signed-out session on 23 December. A first recovery attempt could not locate the saved file. On 26 December we found the text in a retained project record. Its 1,465 bytes matched the SHA-256 recorded during the original investigation. That gives us one recovered source.

The file changed a title only on a particular discussion. The separate instruction to fetch outside code did not depend on that test. When requested separately, the outside site returned 418 bytes with instructions for a hidden page. That response and the 1,465-byte add-on are different files. The [fingerprints](tables/fingerprints.csv) and [original evidence guide](../evidence/README.md) identify what we could compare.

We first observed the add-on references missing from a group of nine pages on 23 December, before our first email. A direct request for the file still succeeded the next day. A file can remain retrievable after a page stops referring to it.

## What the archive tells us about Flashcam

We asked whether an ordinary software update could explain the new instruction. Discourse leaves a clue in the order of the links that tell a browser how to style the page. In the [version we compared](https://github.com/discourse/discourse/blob/4abc00f560c86c222747b1cd40148755d9852f8a/lib/stylesheet/manager.rb#L322-L348), it put components linked to a remote source first. A [test of the ordering](https://github.com/discourse/discourse/blob/4abc00f560c86c222747b1cd40148755d9852f8a/spec/lib/stylesheet/manager_spec.rb#L171-L251) helped us interpret the archived lists.

On the December 2026 pages below, Flashcam came tenth among 12 stylesheets. Holding the other components fixed, we would expect fifth place if Discourse treated Flashcam as linked to a remote source. Eight older observations also fit local management. All 17 came from one forum, often repeating the same layout.

| Archived pages, UTC | Observations | What the archive preserved |
| --- | ---: | --- |
| 13 Dec at 13:28:41 and 23:02:23 | 2 | Three of four local stylesheet names changed. All eight names in the remote group stayed the same |
| 19 Dec at 05:41:40 and 05:41:41 | 2 | The later order, before the time reported for the JavaScript file |
| 19 Dec at 18:23:24 | 1 | The same order, 1 h 24 m 45 s after that time |
| 20 Dec from 17:07:27 to 18:08:32 | 4 | The same order again |

That weakens one explanation. The [built-in update task](https://github.com/discourse/discourse/blob/4abc00f560c86c222747b1cd40148755d9852f8a/lib/tasks/themes.rake#L286-L315) depends on a remote source. A manually copied change, an upload or a separate deployment system could still fit. A cached page could also conceal a temporary change. The order cannot tell us who edited the add-on.

### An error in our first check

We originally described an automatic warning. **The warning rule missed a letter and produced zero alerts.** A separate list of hostnames written out in the files recorded the outside host once among 18 theme files on 23 December.

| File in the inventory | Reported bytes | Names in the separate list |
| --- | ---: | --- |
| Flashcam | 1,465 | The app and the outside host |
| Likely MEV Letter Explorer | 1,257 | The Explorer app |
| Embedded reader | 2,927 | The reader app |
| A fourth component | 1,810 | A library host |
| Other 14 files | Various | None |

We reproduced both names from the recovered Flashcam file. We could not recover the 1,257-byte file to check its contents. The two apps’ 13 December stylesheets matched across 1,746 bytes after we accounted for differences in names, classes, topic numbers and labels. That suggests shared design work. It tells us little about the missing JavaScript. An address assembled while a page runs could escape this inventory.

### Could we date the first change?

On 13 December at 13:28:41 UTC, five scripts in the page matched a saved November copy byte for byte. None contained the outside hostname. At 23:02:23 a different crawler page lacked all five and showed the new Flashcam stylesheet. The browser could have received other code.

From the stylesheet time of 13 December at 20:17:42 to the reported JavaScript time of 19 December at 16:58:39, we counted 298 archive index entries, including 24 successful HTML responses. We recovered no intervening Flashcam script, source map or dated reference to the new filename. The gap leaves the first edit unresolved.

A useful check comes from two Internet Archive records for the **same outside address**. Both reported 418 bytes and the same archived content fingerprint.

| Archive capture, UTC | Time the server reported for the last change, UTC |
| --- | --- |
| 20 Dec 2026, 23:14:44 | 15 Dec 2026, 08:59:06 |
| 23 Dec 2026, 23:42:48 | 22 Dec 2026, 16:22:53 |

The first capture already contained the file before the second reported change date. We saw a similar discrepancy on the forum itself. An older Flashcam file was in the archive more than four days before a later response said it had changed. Neither clock establishes when somebody first added the outside request.

Two public test discussions dated to the evening of 23 December, after the page references had disappeared from our checks. An indexed listing included both alongside an earlier research discussion. We found no evidence connecting their authors to the edit. The listing and later failed requests could not establish whether the forum had restored a database backup.

These tables summarize saved observations. The underlying pages, detailed request records and collected files remain [withheld](../../../REDACTIONS.md). The offline checker verifies this document’s integrity. It cannot repeat the original collection.

## What changed across nine pages

The [nine pairs](tables/archive-pairs.csv) compare earlier archive captures with public crawler views saved on 27 December. Eight pairs use homepages on both sides. One compares a Mudspike topic with a homepage. We also checked full pages at Mudspike. Every pair reports the same software revision on its own two pages. Across the nine pairs there were eight distinct revisions.

The earlier pages had 272 stylesheet references and two theme script references between them. The later pages had 277 and 11. For each pair we removed the newly observed script and, where applicable, one advertising stylesheet from the later list. The remaining 274 references matched the earlier lists in order. The original comparison retained the tag, address, relationship, theme ID, type and media fields.

This is a narrow comparison. A separate analytics reference disappeared from one page. An existing reference could serve different bytes. A new script in an existing theme can also add a reference without anyone creating a new theme.

## What connected Viki and GLPI

A source map lets a developer relate a file to the source used to build it. Viki’s map contained 770 bytes of text ending in a comment that identified GLPI. Two later GLPI checks on 27 December returned those same 770 bytes. The browser-facing Viki file had its own ending.

Among 72 ordered cross-site comparisons, this was the only complete response equal to a different forum’s mapped input. The match includes the trailing comment. It supports reuse of processed material. An intermediary or shared package could have supplied the copy. The map cannot establish a request from Viki to GLPI or identify an installer.

| Text compared | First address | Second address |
| --- | ---: | ---: |
| Forums in the 27 December comparison | 2 | 7 |
| Original input recorded in later maps, bytes | 516 or 770 | 541 |
| Compiled portion before the separating line feed, bytes | 675 | 706 |
| Same portion including the line feed, bytes | 676 | 707 |

Both first-address inputs led to the same compiled portion. For the other seven forums, the 541-byte input matched exactly across the maps. The final comments differed by site. The [source table](tables/source-comparison.csv) also reports a separate text comparison after removing address material, formatting and the closing comments. The two forms shared a 213-byte run. The longest run shared with Flashcam under this comparison was 33 bytes. This is a similarity check and cannot establish authorship.

## Two histories and a shared compiled portion

The [corrected table](../evidence/forum-code.csv) counts the forums once each. **Two of the seven forums pointing to the second address on 27 December have evidence of the first address at an earlier time.** We recovered an archived copy for Roon and matched a reconstruction to a recorded fingerprint for Wiren Board.

| Evidence, UTC in December 2026 | Roon | Wiren Board |
| --- | --- | --- |
| Earlier observation | 24 Dec 14:08:48, archived 770-byte response | 26 Dec 07:37:31, report with size and digest |
| Link to the earlier theme | Directly marked on archived pages | Inferred from the position and filename |
| Cache time reported for the later file | 26 Dec 11:51:04 | 26 Dec 08:38:28 |
| Later response observed | 27 Dec | 27 Dec, both hostnames |
| Calendar days between earlier and later observations, UTC | 3 | 1 |

**Roon.** An archived profile at 08:52:38 on 24 December lacked the additional reference. Two category views at 14:08:36 and 14:08:48 named the earlier file. The 5 h 15 m 58 s gap compares different page types. It cannot date a sitewide insertion. Older captures of the same categories also lacked the extra reference. A later copy of the profile could display it. We have no reliable time for the first edit.

**Wiren Board.** We could not recover the earlier response body from the scanner. Combining the observed first prefix with the historical ending implied by the report reproduced both its 770-byte size and recorded digest. The later prefix gave a different digest and 801 bytes. A separate outside request failed. The report did not identify its initiator. On the same alternate hostname, 66 of 67 script paths kept their positions and the later file appeared in the remaining position. We saved that response on 27 December.

The recovered Roon file and the reconstruction for Wiren Board shared a 675-byte compiled portion. Their closing comments differed. The later Roon and Wiren Board maps were identical. Their 801-byte responses differed only in the site-specific closing comment. Both earlier maps were missing. The older source forms inferred from filenames remain an interpretation. Both later pages linked the file to local theme number 19. Two databases can assign the same number independently.

The two reported later cache times are 3 h 12 m 36 s apart. A [cache timestamp](../methodology.md) cannot establish who acted, when the change first reached readers or whether someone logged in twice. The [time table](tables/earlier-versions.csv) preserves both hostname comparisons for Wiren Board without counting it twice.

## Could a shared update explain the timing?

Seven forums pointing to the second address showed their newest dated theme script on 26 December. Of 74 other hosts in that release family with saved theme responses, 73 had a usable file date. Only one of those 73 had its newest dated script on 26 December. This group was selected for dates, independently of the advertising comparison. Only one comparison forum shared an exact reported revision with any of the seven. A narrower common deployment is still possible.

Three cache times fell within 38 seconds. Three others were spaced 71 seconds apart. We chose the intervals after seeing the pattern. Groups of three on other sites also fell within 38 seconds on three dates in a 30-day comparison. A short gap alone is weak evidence of a shared operator.

## Two gaps of 71 seconds

The code recovered from three source maps matched down to the last of 541 bytes. The files on Failbetter Games, SaddoBoxing and Intervals reported 14:22:10, 14:23:21 and 14:24:32 UTC on 26 December. The [script and source map](https://github.com/discourse/discourse/blob/94d7d5fcceb8a998e6c5292ba3ab0fe317ac74dc/app/controllers/theme_javascripts_controller.rb#L18-L43) read the same underlying timestamp. They give us one clock per file pair. Our first survey checked the three sites the following day. Its timing cannot explain the earlier spacing.

We selected 795 comparison hosts whose newest dated file fell in the 30 days ending 26 December. Of the 6,112 combinations of three hosts spanning at most 142 seconds, 69 had equal positive gaps. One day, 15 December, accounted for 5,982 combinations and 66 of the 69 equal pairs. To find the only other 71-second pattern we had to choose entries 1, 7 and 13 from a group of 13. The groups overlap. These counts describe the saved sample and cannot measure the likelihood of an automated change.

The [timeline Intervals supplied from its logs](tables/intervals-timeline.csv) places creation of the component at the last of these times. Activation followed two seconds later. The key used for creation existed 195 seconds before the Failbetter Games file time. We cannot use the 71-second gaps to date key creation or to establish what the other file times mean. We did not review the server logs.

### Recount the intervals

The [relative times](tables/timing-gaps.csv) let readers repeat that comparison without publishing the comparison hostnames or their absolute timestamps. A distinctive sequence might still be recognizable to someone with independent records. We started with 1,916 other hosts with a dated theme response. A forum may use more than one hostname. We kept each host’s newest dated file if it fell between 27 November and 26 December inclusive, in UTC. The three hosts under investigation are excluded from those 795 rows.

We sorted the times and started a new run whenever the gap exceeded 142 seconds. No qualifying group of three can cross that break. We then set the first time in each run to zero and rearranged whole runs by day group and relative times. We retained only the distinction between 15 December and the other days. No run crossed midnight in these data. Two rows can show the same second because they came from different hosts.

Within each run choose every three rows in order. Count them if the third time is at most 142 seconds after the first. Count equal gaps only when both differences are positive. Of the 79 triples that spanned exactly 142 seconds, just one had two equal 71-second gaps. Look at **run 35, positions 19, 25 and 31**. Their values are 73, 144 and 215. The full run has 32 rows. Subtracting 73 from positions 19 through 31 gives the following 13 offsets, in seconds.

**0**, 2, 8, 14, 22, 38, **71**, 77, 80, 88, 94, 141, **142**.

The [offline checker](../analysis/README.md) repeats the calculation. The surviving files are a sample. The combinations overlap and we chose the interval after seeing it. These counts cannot tell us whether someone used a timer.

### Were the other scripts updated too?

We checked one Intervals homepage archived on 15 October and two SaddoBoxing pages archived on 16 October. All three archive fingerprints matched the original index. Each site kept the same reported software revision between those pages and our 27 December comparison. We compared the filenames of both directly included and preloaded theme scripts.

Intervals kept four earlier filenames and added one. SaddoBoxing kept five and added one. Both additions carried the matching source. The nine other files had dates in March, May or October. That weighs against a single refresh changing the timestamps of every file on either site. We could not run the same comparison at Failbetter Games, where the survey retained just one theme script. A selective rebuild remains possible. Matching names alone cannot verify the earlier file contents.

The [archived crawler layout](https://github.com/discourse/discourse/blob/94d7d5fcceb8a998e6c5292ba3ab0fe317ac74dc/app/views/layouts/crawler.html.erb#L8-L11) can include theme code at the top of a page even when other scripts are missing. The archived 19 December Intervals and 21 December Failbetter homepages lacked the later reference. Each matched its own 27 December page in reported build and ordered stylesheet links, 30 and 25 respectively. This is stronger evidence about what the pages contained than about when someone saved a change.

In the 18:00–18:59 UTC check on 28 December the Intervals homepage no longer listed the script. The other two still returned the files we saved on 27 December. The [ten-forum table](../README.md#the-ten-forums) includes all three.

### Four editable labels

The saved theme names contained ten-digit endings. Interpreting them as seconds since the Unix epoch gives the following 25 December UTC times. We read the numbers separately from the dates in the files’ response headers.

| Forum | Decoded UTC | Earliest available file time in this comparison |
| --- | --- | --- |
| Mudspike | 07:11:25 | 26 Dec 08:39:01 |
| Victorious in Prayer | 07:33:58 | 26 Dec 08:39:06 |
| Wiren Board | 17:00:37 | 25 Dec 17:00:43 |
| Viki | 17:32:35 | 25 Dec 17:32:38 |

The close pairs differ by six and three seconds. Labels are editable and a file timestamp can reflect a later build. We cannot use the labels to date four staff actions. An archived Roon file already pointed to the first address on 24 December.

[Advertising and versions](comparisons.md) · [Alternative explanations](README.md#three-explanations-we-tested)
