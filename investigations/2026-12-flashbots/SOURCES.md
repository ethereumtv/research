[Case overview](README.md) · [Claims and limits](supplement/README.md)

# Earlier reporting and sources

We used the following reporting to understand what the code could mean. The evidence connecting ten discussion boards comes from Ethereum TV’s own records. Previous attacks elsewhere do not establish that somebody exploited a reader here.

The links below lead to publications, official guidance and documentation. No link opens a forum capture, a suspect script or a scan result. All evidence calculations work offline.

## Intervals.icu’s warning and timeline

The [public incident report](https://forum.intervals.icu/t/security-incident-on-the-intervals-icu-forum-26-28-december/134554) appeared at 20:10:25 UTC on 28 December 2026. Intervals says the script was live from 14:24 UTC on 26 December to 16:25 UTC on 28 December. The team reports an unpatched Discourse flaw, administrator access and steps to contain the incident. It found no evidence of access to training app accounts or training data, attacks on visitors’ phones or data loss. On 29 December the team reported recovering part of the code. It says the code targeted iPhones across browsers and gathered browser details on all device types. The team could not identify which versions of iOS were vulnerable. The report does not establish that an exploit reached a phone or that anyone lost funds.

In separate correspondence the operator identified the specific advisory below. The Intervals team confirmed that the [event times](supplement/tables/intervals-timeline.csv) came from the forum logs and agreed we could cite them. The public warning gives minutes only. We did not review the underlying logs. The operator’s report covers Intervals alone.

The [three-file comparison](supplement/browser-comparison.md) combines a separate operator report with historical public scans already in our records. We had the archived file hashes before receiving the comparison. The operator’s report is the source for what the browser stored.

## A public report on Discourse Meta

On 30 December, a self-hosted forum administrator [described a theme change](https://meta.discourse.org/t/site-hacked-they-installed-a-virus-component-which-puts-a-hidden-i-frame-that-hacks-site-visitors-devices-using-my-admin-account/421239) and [clarified what they removed](https://meta.discourse.org/t/site-hacked-they-installed-a-virus-component-which-puts-a-hidden-i-frame-that-hacks-site-visitors-devices-using-my-admin-account/421239/3). [Discourse support](https://meta.discourse.org/t/site-hacked-they-installed-a-virus-component-which-puts-a-hidden-i-frame-that-hacks-site-visitors-devices-using-my-admin-account/421239/6) assessed the likely entry point. The administrator later [outlined a recovery plan](https://meta.discourse.org/t/site-hacked-they-installed-a-virus-component-which-puts-a-hidden-i-frame-that-hacks-site-visitors-devices-using-my-admin-account/421239/9). We used these posts and the images in the opening post for our [dated comparison](supplement/operator-report-30.md). The administrator did not name the forum.

## The additional comparisons

- The [29 December update](supplement/forum-update-29.md) uses our saved homepage and file observations. Roon Community, “URL:Phishing link?”, post 19 on 28 December, reported removal and an ongoing investigation. We omit links to affected discussions. The [Flashbots status page](https://status.flashbots.net/) covered Protect and did not establish the status of the forum.
- [Domain Name Wire](https://domainnamewire.com/2026/09/09/verisign-changes-drop-time-for-com-and-net-domains/) reported the change in the daily release window for .com and .net domains. The [grouped comparison](supplement/scans.md#what-the-registration-dates-add) uses our saved registration records and earlier Internet Archive capture dates.

## The domain and the Vietnam comparison

The [Vietnam News Agency](https://en.vietnamplus.vn/website-on-territorial-borders-opens-post14944.vnp) reported the launch of the National Border Committee’s website by name in 2009. We used it to identify the public portal. The article makes no claim about this incident. Our [comparison](supplement/scans.md) uses archived third-party scan records and content fingerprints for the December evidence.

The registration dates, registrar and nameservers come from the retained registry record. [Report URI](https://report-uri.com/threat-intel/ios-exploit-kit-routers) published its broader research on 18 December. Its attached list changes. We verified the entry on 28 December. The page counts cover its wider research. The number of domain names that still resolved does not establish how many sent working exploits.

## Discourse permissions

The [user API key specification](https://meta.discourse.org/t/user-api-keys-specification/48536) explains why an app can act for a member. The [10 November security advisory](https://github.com/discourse/discourse/security/advisories/GHSA-6xwm-rw64-6mhg) describes the permission failure and default eligibility on forums with open registration. [Discourse releases](https://releases.discourse.org/) lists updates. The advisory names no affected community. The [methods](methodology.md) explain what we could compare with our own records.

## Previous investigations

| Source | Why we used it |
| --- | --- |
| [Report URI](https://report-uri.com/threat-intel/ios-exploit-kit-routers) | Linked the outside domain to hidden pages used in iPhone exploit delivery. Its analysis of iOS version checks describes the wider campaign. It does not identify a loader recovered from Intervals. |
| [Google Threat Intelligence on Coruna](https://cloud.google.com/blog/topics/threat-intelligence/coruna-powerful-ios-exploit-kit) | Described the exploit kit and attacks seen elsewhere. |
| [Google Threat Intelligence on DarkSword](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain) | Explained a separate iOS exploit chain. |
| [Kaspersky on wallet apps](https://www.kaspersky.com/about/press-releases/kaspersky-uncovers-iphone-attacks-using-coruna-and-darksword-to-steal-cryptocurrency-and-hijack-instagram-and-telegram-accounts) | Reported six listed apps and dormant Tonkeeper support. |
| [Kaspersky Securelist](https://securelist.com/malware-report-q3-2026-mobile-statistics/121844/) | Documented an earlier campaign involving wallet data. |
| [iVerify](https://www.iverify.com/blog/ios-exploit-kits-global-news-sites) | Documented delivery on news sites. |
| [Matt Kirkland at Ohey](https://ohey.ca/research/top-100k-web-threats-december-2026/) | Traced a separate delivery route through a chat widget. |
| [Bitquery](https://bitquery.io/investigations/iphone-wallet-drain-tron-usdt) | Investigated reported wallet losses in other incidents. |

## Guidance for readers

| Source | Why we used it |
| --- | --- |
| [Apple on web attacks](https://support.apple.com/en-us/126776) | What missing security updates can mean for a visit. |
| [Apple software updates](https://support.apple.com/en-us/118575) | How to install the latest supported update. |
| [Apple Lockdown Mode](https://support.apple.com/en-us/105120) | Who may benefit from the additional protection. |
| [Trust Wallet](https://trustwallet.com/blog/security/private-key-vs-recovery-phrase) | Why a recovery phrase must stay private. |
| [MetaMask](https://support.metamask.com/stay-safe/protect-yourself/ive-been-hacked-scammed-unauthorized-transactions-on-my-account/) | How to respond to suspected wallet compromise. |
| [Security Alliance](https://securityalliance.org/our-work/seal-911) | Official access to SEAL 911 for active incidents. |
| [Coinbase Wallet in the App Store](https://apps.apple.com/us/app/coinbase-wallet-trade-to-win/id1278383455) | The listing used to check an app identifier in our notes. |

## Records and interpretation

| Source | Why we used it |
| --- | --- |
| [Flashbots documentation](https://docs.flashbots.net/) | What the project does. |
| [Discourse source](https://github.com/discourse/discourse) | How the forum software works. The methods link to the specific source used. |
| [Discourse maintenance release](https://releases.discourse.org/changelog/v2026.10.1/) | A release can contain many changes. It does not identify a cause. |
| [HTTP Archive page data](https://httparchive.org/docs/reference/tables/pages) | Definitions for page records. |
| [HTTP Archive request data](https://httparchive.org/docs/reference/tables/requests) | Definitions for resource requests. |
| [WARC revisit records](https://iipc.github.io/warc-specifications/specifications/warc-format/warc-1.1/#revisit) | Why revisits do not give new measurements here. |
| [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.8.2) | Meaning of the modification-time header. |
| [Cloudflare analytics](https://developers.cloudflare.com/web-analytics/get-started/) | An alternative explanation for regional differences. |
| [urlscan search documentation](https://urlscan.io/docs/search/) | How to interpret the public report index. |
| [ICANN domain status codes](https://www.icann.org/resources/pages/epp-status-codes-2014-06-16-en) | Why restrictions on transfer and a suspension are different. |
| [Google Safe Browsing](https://transparencyreport.google.com/safe-browsing/search?hl=en) | Public site status. The result can change after the recorded check. |

The [methodology](methodology.md) links additional technical references at the relevant passages. For the archive comparison, we also consulted saved Common Crawl and Internet Archive records. The public tables describe the observations without exposing the original request paths.
