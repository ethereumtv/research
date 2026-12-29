[Evidence register](README.md) · [Tables](tables/README.md) · [Original survey](../methodology.md)

# Did a release label or advertising setting explain the pattern?

## Three counts that answer different questions

| Unit | What is counted | What it can tell us |
| --- | --- | --- |
| 2,534 recognized survey inputs | Two original passes, 2,522 final hostnames. Of the original inputs, 1,939 had at least one successful theme response when retries were included. | How much of the survey yielded a response |
| 2,521 destinations in a separate version recount | A fixed roster of 2,529 labelled keys, with eight duplicate destinations removed. Includes the selected GLPI lead. | What the stored scripts show after merging redirects and applying the readability rule |
| 2,584 destinations in the expanded directory comparison | The version roster plus 63 additional destinations. There were 2,213 responses with status 200. | How often the name search recorded a match, subject to missing and incomplete data |

A hostname can be an alias. None of these counts is a census of forum installations, exposed devices or people. Flashbots is the originating case, outside the nine additional matches.

## The October label

We counted a destination as readable if a listed theme script produced a nonempty response with status 200. For the stricter check, one pass had to account for every listed script with a successful, nonempty response below the read limit. Neither definition tests all content on a site.

| Review stage | October family, matches / readable | Other families, matches / readable |
| --- | ---: | ---: |
| First survey | 8 / 68 | 0 / 1,116 |
| Both surveys | 8 / 82 | 0 / 1,245 |
| After retries | 8 / 82 | 0 / 1,845 |
| Include the separately identified GLPI lead | 9 / 83 | 0 / 1,845 |
| Stricter coverage, including GLPI | 9 / 82 | 0 / 1,812 |

Retrying missed formats added 600 readable controls outside the October family. Of the 2,521 destinations, 590 had no listed script under the test and three listed scripts but yielded no readable one. Counting every missing result as a negative would exaggerate coverage. GLPI was selected through a source map, so it stays out of the survey-only comparison.

Only two matches displayed the exact bare label `2026.10.0`. Six carried a rolling suffix and one a second suffix. The following rolling label had 69 destinations but only 47 readable ones. The archive had no identical revision spanning the two adjacent rolling labels. The evidence cannot establish that the label alone determined selection. All comparisons are retrospective.

In a subset with member counts, the eight survey matches also spanned three size bands. The [member-count table](tables/membership-bands.csv) lets readers compare direct, nonredirected destinations in that subset. Rounded member counts do not measure traffic. The subset is smaller than the overall survey.

The [version coverage](tables/version-coverage.csv) and [displayed labels](tables/labels.csv) cannot identify an installed patch, private backport or particular flaw. If the selection started with one version family, untouched hosts on a different family would tell us little about the entry method. The available evidence does not rule out an earlier or later issue, a compromised account or a deployment process.

## The advertising plugin

The [page pairs](tables/archive-pairs.csv) show three histories. Five pages gained an advertising stylesheet, two already had one and two lacked it in both views. The same 541-byte source appeared across all three histories, including the two forums where advertising was off. The built-in advertising plugin was unnecessary for the page to refer to the script.

All five pages that gained the stylesheet showed the switch on by 27 December. The 46 selected provider fields were empty on each, seven house-ad slots per page were blank and the available records showed no house-ad creative. Only the switch differed from the reference defaults among the 123 visible settings. The public view cannot exclude custom integrations or private settings.

Only two of the five had an older full page directly showing the switch off. The others showed a missing stylesheet. The [windows](tables/ad-windows.csv) measure the interval between observations. They cover different page types and, in one case, different hostnames and languages. We cannot place the switch and script change in order or establish a common timestamp.

The five new stylesheet cases also shared a numeric fragment in a theme name. Another forum with the same fragment, Roon, already had advertising on. Its 103 comparable public advertising values stayed the same. On Wiren Board, only the switch changed among 104 comparable values.

Empty placements can occur in ordinary configurations. Of 73 other readable forums in the same software family, 13 had the switch on. Six of those 13 had no other visible change from the reference defaults. In a broader comparison with all 123 settings, 69 of 98 enabled forums had that configuration. These [comparison groups](tables/ad-settings.csv) overlap.

A shared setup procedure could explain the pattern. A planned or unfinished ad configuration could also leave empty fields. We found no evidence naming an advertising provider as the source, explaining the purpose of enabling the switch or tying it to a particular edit.

[Account comparison](accounts.md) · [Two version histories](themes.md)
