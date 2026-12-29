# How Ethereum TV reports investigations

[All investigations](README.md) · [First case](investigations/2026-12-flashbots/README.md)

## Make the claim testable

We start with a specific observation. For a web incident, a page can reference a file, a browser can request it, a server can return it and a device can run it. Each step needs its own evidence. We say how far we could follow the sequence and what would change our conclusion.

We distinguish our observations from third-party records and from our interpretation. Recovering a file twice from the same log checks the recovery. It still leaves us with one source.

## Count the right unit

We separate requests, reports, hostnames, domains and people. We match overlapping reports before counting them, distinguish missing data from recorded failures and flag comparisons that mix collection methods.

When the data allow, we compare repeat observations of the same address, count each domain once and test ordinary explanations such as analytics and caching. We label decisions made after looking at the results. A striking pattern can arise because the groups cover different dates or places.

## Keep a public record

Each case has a dated account, a timeline, methods, an evidence guide and a change history. We use tables of grouped observations where publishing the source material could identify people or lead readers to a dangerous resource. The guide states what the public files let readers check.

A SHA-256 digest can show whether a file matches a recorded value. It cannot establish who produced the file, when the content first appeared or whether an original observation was accurate. A checksum distributed alongside a file also needs a trusted reference for comparison.

## Cite and correct an edition

Cite Ethereum TV, the investigation title, the edition and the evidence cutoff. For a precise reference, add the case path, the table name and the relevant row labels. A tag identifies an edition in the repository.

When a correction changes a finding or count, we describe the earlier claim, the reason for the change and its effect on the conclusion in the case change history. When preserving an earlier edition, we label the original comparison and link the later evidence beside it. We update the checks, edition record and manifests together. See [how to report a correction](SECURITY.md).
