# Point-in-time index change ledger (research-only)

This shared replay interface supports S&P 500, Nasdaq-100, and BIST 30/50/100/500.
It is an optional new evidence input, not a replacement for frozen backtests, H005
fixed-basket shadow, trade approvals, or all-exchange listing universes.

Free discovery: S&P DJI index page and press archive
(https://www.spglobal.com/spdji/en/indices/equity/sp-500/ and
https://press.spglobal.com/index.php?category=784); BIST periodic and exceptional
notices (https://www.borsaistanbul.com/endeksler/endeks-duyurulari).
Community rosters and ETF holdings may locate discrepancies but are not accepted
as authoritative. No free full authoritative baseline or complete event archive
has yet been authenticated; no data are fabricated or bundled.

Independent intake must authenticate the complete baseline, source hashes and
every effective-date addition/removal, validate publication/acquisition clocks,
check corrections and completeness, and establish storage/use rights. It must
pin the exact bundle digest externally. Consumer-side hashing alone is not
authentication. The coverage receipt is exact-session; weekend/holiday and
exchange session validation remains the caller's responsibility. The CLI only
supports changes effective at session open. For S&P 500 and Nasdaq-100, the
target-session roster is unavailable before the 09:30 New York core opening;
a planned roster is not returned as effective membership. Ambiguous intraday or close changes
require separate supported semantics and must not be coerced. Use canonical
provider symbols and independently verify identity changes. No historical
coverage is inferred from silence or today's roster.

Schema: index, schema, baseline (session, members, source_url, source_sha256,
published_at, acquired_at), changes (id, effective_session, effective_at,
add, remove, same source fields), coverage (from_session, through_session,
complete, retention_approved, same source fields). All times are offset aware.
Only the independently attested exact session is eligible.

`python -m lab.membership_ledger --ledger PATH --sha256 TRUSTED_SHA256 --index SP500 --session YYYY-MM-DD --decision-at ISO_UTC --symbol AAPL`

Deployment remains blocked until source intake, independent digest, consumer
wiring and actual session coverage pass. Current member count checks alone do not
prove completeness, listing history, historical market cap, or delisted prices.
