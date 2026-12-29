[Evidence register](README.md) · [Tables](tables/README.md) · [Privacy](../../../REDACTIONS.md)

# A recurring username is a clue

We saw three spellings in eight of the nine public directories we could compare with the additional forum findings. Two sets of saved records agreed on the counts. In three cases, earlier directory results saved before the dedicated search also matched. Those earlier results still came after the code observations.

| Public spelling | Number of the nine directories |
| --- | ---: |
| `adsddsd` | 6 |
| `adsddsd009` | 1 |
| `adsddsd009_47` | 1 |
| No match recorded | 1 |

We could not read the Flashbots directory. It is outside this table. These [spelling counts](tables/directory-spellings.csv) identify a lead for operators to check privately. A public name is not a shared account identifier. The [operator’s timeline](disclosure.md) connects a flagged account to the creation of two keys on one forum. We cannot identify the people behind the names or infer common control. Please do not contact account holders.

## Where the counts overlap

We checked the same spelling across the nine forums above and the five we contacted as a precaution. Each forum appears once. Flashbots is outside this comparison because we could not read its directory.

| Group | Exact username | Variant | No match | Forums |
| --- | ---: | ---: | ---: | ---: |
| Forums beyond Flashbots with related code | 6 | 2 | 1 | 9 |
| Precautionary contacts with no matching script in our homepage checks | 4 | 1 | 0 | 5 |
| Total | 10 | 3 | 1 | 14 |

Six forums appear in both the group of ten with related code and the group of ten with the exact username. The five precautionary contacts were selected because the name or a variant appeared, so their results cannot tell us how common the name was. The [wider directory comparison](tables/directory-coverage.csv) below uses a different denominator.

One of those five teams [reviewed its web logs](disclosure.md) after an initial staff review found no suspicious edits. It reported an apparent attempt to exploit the user API key flaw while the forum was unpatched. The operator found no evidence that the attempt succeeded. A profile lookup does not establish that the client making the request controlled the account. We lack signup times for most matches, so the counts cannot establish a common registration date or a single account holder.

## What happens when we change the comparison?

The original collection had 2,529 labelled keys and an unanswered Flashbots lookup. After merging redirects we had 2,521 labelled destinations. The extension contributed 63 more. Among these 2,584 destinations, 2,213 returned a status of 200 for the directory request. A successful response may still be incomplete. The extension retained less information about negative results.

| Among responses with status 200 | With a match | Total |
| --- | ---: | ---: |
| October version family | 12 | 84 |
| Other labels | 1 | 2,129 |

A fairer comparison holds the release family and script coverage more nearly constant. Among the original 70 forums with a successful directory response and a pass that covered all listed scripts below the read limit, eight of nine with the script had a matching name. Four of the other 61 did. Restricting the search to the exact seven letters gave six of nine and three of 61. The pattern also persisted in the larger half by reported member count.

The labels were chosen once we had seen the names. The comparison is exploratory. The [coverage](tables/directory-coverage.csv) and [controls](tables/directory-controls.csv) cannot estimate the probability that a particular member was involved.

## Why activity did not establish the sequence

Only one of the eight had a direct signup time available in the material we reviewed. It preceded a time suggested by an editable theme name. That does not date the original script addition. Counts of registrations, adjacent account numbers and last-seen times on other forums also fall short of proving the order. The earlier suggestion that an account definitely signed up after a change goes beyond those records.

In one precautionary case the Basic badge already appeared before the replies we reviewed. Those replies could not have caused the earlier award. Neither the badge nor a read count established intent.

Two samples from the nine forums contained 459 distinct local accounts with recorded activity, including seven of the matching entries. Two had two visit dates, one topic entered, one post read, no posts written and the lowest ordinary trust level. No other sampled account met every condition. Remove the date requirement and seven other accounts fit. We selected the rule after seeing the pattern. The [sensitivity table](tables/activity-controls.csv) illustrates why the result depends on the rule.

### A second check on the three registration histories

We tried to put registration and the theme change in order without assuming that account numbers advance at a steady rate. Using only the public directory counts, for two histories we could place a registration on either side of the file time while satisfying the saved counts. In a third, one member was the only plausible candidate among visitors visible in the weekly list, assuming sequential numbers and stable eligibility. A registration missing from that list could produce the same totals. We have withheld account-level dates and site assignments.

A directory shows the member’s visible status at a point in time. It cannot reconstruct which account’s permissions a key carried earlier. The [published advisory](https://github.com/discourse/discourse/security/advisories/GHSA-6xwm-rw64-6mhg) explains how those could differ. The public records do not connect a username to a key. The [operator’s account](disclosure.md) places the first unauthorized key 559 seconds before creation of the theme component. That puts activity involving the account before the change on one forum. It cannot date signup. We did not review the underlying logs.

### Could a new member create a key?

The three 27 December page copies in the [timing comparison](themes.md#two-gaps-of-71-seconds) all showed open registration. Together they exposed 2,299 setting entries, counting each site separately. None showed the groups allowed to authorize user API keys. The [published default](https://github.com/discourse/discourse/security/advisories/GHSA-6xwm-rw64-6mhg) includes Trust Level 0 on open-registration sites. The default does not establish a particular forum’s settings on the day or a particular member’s authority.

## Why the Flashbots question stays open

The [December archive index](tables/flashbots-index.csv) held 1,883 entries, including 87 profile paths, but no directory result. Its last indexed capture was on 21 December. No matching string appeared in the paths we checked. These are counts of paths, not people.

We tested whether a public homepage would have revealed an account we already knew existed. In 13 cases the earlier and later directory observations agreed on a local account, yet every intervening homepage missed the name. Eight pages did link to other profiles. A missing name on the saved Flashbots pages is therefore weak evidence of absence.

A staff action linked to a recorded session or key and the relevant theme revision could establish which account or credential authorized the change. The public directories cannot supply that link.

[How to handle evidence privately](disclosure.md#what-would-change-the-findings)
