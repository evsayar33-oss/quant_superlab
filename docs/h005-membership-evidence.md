# Native H005 membership: source intake, not a new portfolio

The existing H005 history and the fixed-basket SHADOW analogue remain unchanged. The analogue must not be used as evidence that the S&P 500 membership mask was current.

The free historical repository contains two files. The legacy alphabetical selection picks a file ending January 2019; the better file inspected on December 12, 2026 still ended August 18, 2026. A later ETF holdings file is a cross-check, not an exact index membership file. Do not edit the existing historical/backtest membership cache or carry either stale file forward into a prospective decision. S&P DJI's [index page](https://www.spglobal.com/spdji/en/indices/equity/sp-500/) and [index policy](https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-equity-indices-policies-practices.pdf) distinguish index dissemination and official change dates. Announced changes only apply on their effective dates, not on publication.

For a new native lane, first validate a current full roster exported by the administrator or a licensed index constituents provider. Separately establish that ingestion and any retention is within the source's terms. Supply a bounded JSON receipt, independently authenticated/pinned, with:

* `schema: SP500_EXACT_SESSION_CONSTITUENTS_V1`, `index: SP500` and `session` as YYYY-MM-DD.
* `provenance` as `INDEX_ADMINISTRATOR` or `LICENSED_INDEX_CONSTITUENTS`, and the HTTPS `source_url`.
* Timezone-aware `published_at` and `acquired_at`, and `members` as a complete list of symbols.
* SHA-256 from the trusted intake step (not calculated from an unverified upload and self-attested).

`python -m lab.membership_receipts --receipt PATH --sha256 TRUSTED_SHA256 --session YYYY-MM-DD --decision-at ISO_UTC --symbol AAPL --symbol BRK-B`

An unavailable, stale, future, incomplete, duplicate, or ETF-proxy receipt fails closed. Do not commit full licensed rosters into the repository. This verifier does not fetch or authorize a data subscription. Passing it establishes a validated input for the exact session, not that the native lane registered a strategy or collected a market outcome.


## Scoped candidate eligibility (third independent intake route)

H005 uses a declared 30-symbol universe. For this research question an independently
authenticated explicit membership answer for every frozen candidate is sufficient
to establish candidate eligibility; it does not establish a complete index roster.
The candidate receipt requires source hash, source URL, exact effective session,
publication and acquisition clocks, explicit yes/no answer, retention approval and
complete coverage of the declared universe. Absence from an ETF or partial index
list cannot prove non-membership. No source acquisition or strategy approval is
implied by receipt verification.

`python -m lab.membership_receipts --candidate-receipt PATH --sha256 TRUSTED_SHA256 --session YYYY-MM-DD --decision-at ISO_UTC --symbol AAPL --symbol BRK-B`

Supply every symbol in the declared universe. This path does not modify existing
shadow ledgers or generate a prospective observation; native execution still
requires independently verified intake and a frozen consumer.
