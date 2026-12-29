[Evidence register](README.md) · [Timeline](../timeline.md) · [Corrections](../../../SECURITY.md)

# Outreach and remaining questions

**Updated 29 December 2026.** We reviewed the original notices on 28 December. We also reviewed subsequent Intervals replies, its public warning and two replies from one of the five precautionary recipients. We tried to reach all ten organizations whose forums had served related code. We also sent five precautionary notices. These two groups are separate. A sent message does not establish that an administrator received it.

| UTC in December | Record | What it establishes |
| --- | --- | --- |
| 23 and 26 | We emailed Flashbots and followed up. | We sent the first email after we saw the references disappear from the checked pages. |
| 24 | Earlier reporting notes record contact with SEAL 911. | We have no primary receipt here for that contact or confirmation of a later follow-up. |
| 27, evening | Mudspike reported disabling its component, posted a warning and said it was investigating. The checked homepage no longer listed the file when we checked later that day. | The operator acted before our message. The other eight additional forums still served matching files at that check. Flashbots returned no usable page. |
| 27 | We emailed eight additional forum teams, Discourse and five precautionary contacts. Three support systems acknowledged messages. | Two precautionary addresses failed and we retried both. A delivery notice also reported an unknown mailbox for GLPI. |
| 28 | We wrote directly to Victorious in Prayer and asked the organization to forward the warning. | We could not confirm a handoff to an administrator. |
| 28 | The registrar directed us to a form. Google Safe Browsing confirmed two separate URL submissions. The registrar acknowledged our domain report after we filed it through the form. | These are submission records. The [later scans](scans.md) do not establish blocking or removal. |
| 28 | Discourse said the 14 listed forums were self-hosted and that it could not contact their owners. It said it would alert its security team to check its own hosting service. | The list included the nine additional forums and five precautionary cases. **Flashbots was outside that list.** This reply did not identify an entry method. |
| 28 | We resent the GLPI warning to a contact listed by its forum. | We verified the sent item. No further rejection or response for that attempt appeared in the initial review. |
| 28, operator replies | Intervals attributed the incident to the [user API key flaw](https://github.com/discourse/discourse/security/advisories/GHSA-6xwm-rw64-6mhg). It linked an account we flagged to the creation of two unauthorized keys. The second carried administrator permissions and was used to create the component. | The operator sent the timeline as an AI-assisted summary. The time of creation was also in our original alert. We did not see the logs. |
| 28, follow-up | We asked about the source of the [five times](tables/intervals-timeline.csv). The Intervals team confirmed that the sequence came directly from the forum logs and agreed we could cite it. | A follow-up to an existing recipient does not increase the number of organizations contacted. |
| 28, 20:10:25 | [Intervals warned readers](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554) and reported removing the script, revoking access, updating the software and signing everyone out of the forum. | The public post describes an unpatched Discourse flaw and gives the window to the minute. It does not name a specific advisory or say who received the later code. |
| 28, first reply | One operator found no unusual staff actions or changes to themes, components, site settings or permissions from 23 to 28 December. | The operator later clarified that there were no active administrator API keys. Ordinary user API keys existed. |
| 28, follow-up | We asked about earlier requests, key revocations, unexpected sessions and the patch in place at the time. The operator then checked the web server logs. | The team found an apparent attempt to use the Discourse user API key flaw on 26 December. The forum was unpatched then and has since been updated. |
| 28, second reply | The operator reported a device request and no subsequent authorization or key retrieval by that client. It found no user key created on or after 26 December, no sign of deletion and no unexpected new staff sessions among those still present. | The operator could not determine why the requests stopped. Its web logs began on 21 December. We did not review raw logs. There is no evidence of a successful compromise here. The forum remains one of the five precautionary contacts. |
| 29 | [Intervals updated its warning](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554). The team recovered part of the code. It says the code targeted iPhones across browsers and gathered browser details on all device types. | The team could not identify which versions of iOS were vulnerable. The report does not establish that an exploit reached a phone or that anyone lost funds. |

The [later file comparison](browser-comparison.md) uses three fingerprints reported by Intervals. We withhold the message, device details and visit time.

The initial GLPI delivery notice had an authentication warning. Its original message identifier, recipient, time and subject matched our sent record. We treated that attempt as failed. Three saved copies of the forum’s contact information agreed on the alternative address.

The [organization counts](tables/outreach.csv) exclude the registrar, Google, Discourse and response services. The five precautionary forums had similar account names but no matching script in the material checked. We do not name them or treat them as five additional incidents. The [comparison by group](accounts.md) explains how four exact matches and one variant fit into the larger count.

## What would change the findings

| Open question | Useful evidence from an operator |
| --- | --- |
| Can one team corroborate the timeline? | A redacted event record tying the two authorizations and the component creation to the reported times, without personal details or key material |
| Did the change come from an approved update? | A preserved version of the theme, its parent assignment, a package revision and the corresponding approval record |
| Was there one editor or service? | An authenticated change record for each edit and evidence that links the actions across operators |
| Did advertising change at the same time? | Independent timestamps and change records for the setting and the theme |
| Did a reader receive an exploit? | Consented, independently reviewed device or response evidence showing delivery and the relevant sequence |
| Was the exposure removed? | A dated operator account of containment and a confirmed check of the relevant pages and deployment |

Please preserve sensitive material privately. A public correction should describe the observation, date and supporting reason. Do not send secrets, personal logs, wallet details or executable samples through a public issue.

## What our notices asked

We asked operators to preserve the relevant records, check whether the changes were authorized, remove any unauthorized component safely, review associated sessions and keys, and tell us what they could verify. For the precautionary cases we described the directory clue and the limits of the homepage check. We did not present a name as proof of responsibility.

[Reporting guidelines](../../../SECURITY.md) · [Omissions and privacy](../../../REDACTIONS.md)
