[Case overview](../README.md) · [Evidence register](README.md) · [Timeline](../timeline.md)

# Two script addresses matched a public Discourse report

**31 December 2026** · We compared a screenshot published on 30 December with [fingerprints we published on 29 December](https://github.com/ethereumtv/research/blob/82983ad4723017754e8b6e7622b553e4d6bdf0fb/investigations/2026-12-flashbots/supplement/tables/address-comparison.csv). The screenshot shows a change from the first script address in our table to the second. Both full addresses match, in order.

This is one administrator’s report about an unnamed, self-hosted forum. We did not examine that installation or its original logs. We cannot tell whether it overlaps with the [ten forums we checked](../README.md#the-ten-forums). All forum, account and scan counts stay unchanged.

## What the administrator reported

In the [opening post on Discourse Meta](https://meta.discourse.org/t/site-hacked-they-installed-a-virus-component-which-puts-a-hidden-i-frame-that-hacks-site-visitors-devices-using-my-admin-account/421239), an administrator described finding a hidden frame on the site and tracing it to an unfamiliar theme component. The staff log attributed the change to the administrator’s account. The administrator said the browser showed aborted requests. That observation cannot establish that the outside code ran or that a visitor lost data.

In a [follow-up](https://meta.discourse.org/t/site-hacked-they-installed-a-virus-component-which-puts-a-hidden-i-frame-that-hacks-site-visitors-devices-using-my-admin-account/421239/3), the administrator said they removed both the component and a connected app, changed their password and set up two-factor authentication. They said the component returned while they were offline. We cannot determine how it returned or whether the same access was used twice.

## What we verified

The fourth image in the opening post shows two versions of the theme code side by side. We read the two encoded addresses from the image, checked the transcription twice and recovered each complete address offline. We treated the text as data. We did not visit either address or run the displayed code.

| Screenshot | Bytes in address | SHA-256 of the full address | Match in our 29 December table |
| --- | ---: | --- | --- |
| Before the edit, left | 75 | `e92e07cad793ac463234ac2d0efb960441d6eae794b4c94bc46283e001119634` | First address, also in Flashcam |
| After the edit, right | 75 | `99599a3193d49b32e860d73bba92b176e023c7564fbd391698eb5ea9c1f00eca` | Second address |

We calculated SHA-256 over each address exactly as written, preserving case, with no surrounding quotes or trailing newline. Compare the values above with the first two data rows of [address-comparison.csv](tables/address-comparison.csv), in the `address_sha256` column. The hashes identify the addresses only. They say nothing about what a server returned to a particular browser.

The order also matches the [earlier changes at Roon and Wiren Board](themes.md#two-histories-and-a-shared-compiled-portion). For Roon we had an archived copy of the earlier file. For Wiren Board a reconstruction matched its recorded size and digest. We could not recover the earlier file itself.

## Two more clues in the images

- **Advertising.** The fifth image shows the advertising plugin switched from off to on. The entry appears immediately below two theme edits in a newest-first list. The relative times do not establish the exact interval, who changed the setting or why. In our [earlier comparison](comparisons.md#the-advertising-plugin), five forums gained an advertising stylesheet. Only two had an older page showing the setting switched off. We could not establish the [order of events](tables/ad-windows.csv) on any of the five.
- **Username.** The eighth image shows `adsddsd009`, one of the [three spellings](accounts.md) in our earlier records. A shared spelling cannot establish common ownership or connect an account to a theme edit. Please do not contact account holders.

## What Discourse said

[Discourse support](https://meta.discourse.org/t/site-hacked-they-installed-a-virus-component-which-puts-a-hidden-i-frame-that-hacks-site-visitors-devices-using-my-admin-account/421239/6) confirmed that the reported version, `2026.10.0-latest`, was affected by the [user API key vulnerability patched on 10 November](https://github.com/discourse/discourse/security/advisories/GHSA-6xwm-rw64-6mhg). Staff said the evidence strongly suggested exploitation of that flaw. They pointed to an unauthorized app that could read and make changes as the administrator without a new login. This does not establish a bypass of two-factor authentication, a flaw in the impersonation feature or a new vulnerability.

The [Intervals timeline](tables/intervals-timeline.csv) has a different source. That team traced a key with administrator permissions to a theme change in its own logs. We have no equivalent evidence linking a particular key to the edits in this public report.

**For forum teams.** Preserve logs and key records. Check **Preferences → Security → Apps** on each staff account. The administrator API key list does not show these connections. Revoke unauthorized access, update Discourse and review staff sessions, themes and site settings. The administrator [later described plans to rebuild](https://meta.discourse.org/t/site-hacked-they-installed-a-virus-component-which-puts-a-hidden-i-frame-that-hacks-site-visitors-devices-using-my-admin-account/421239/9) on a fresh server. We have no independent record of the outcome.

We cite the public discussion without reproducing account pages, screenshots, network identifiers, executable code or live script addresses. The repository checks can verify the published files. They cannot authenticate the screenshots.
