# H042 — gold_silver_ratio on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Gold/silver ratio mean reversion (relative value)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 18 trials)
- OOS Sharpe (excess of T-bill) 0.13595654146131939 < 0.5
- OOS MaxDD -0.5353 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.802 < 0.85
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H042_gold_silver_ratio_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | 0.0226 | 0.0494 |
| vol | 0.2198 | 0.2454 |
| sharpe | 0.212 | 0.3197541937348087 |
| sharpe_excess_rf | 0.136 | None |
| sortino | 0.191 | 0.444 |
| max_dd | -0.5353 | -0.5898 |
| max_dd_bars | 3076 | 2115 |
| calmar | 0.042 | 0.084 |
| ulcer | 0.329 | 0.276 |
| var95 | -0.0213 | -0.0238 |
| cvar95 | -0.0359 | -0.0366 |
| omega | 1.056 | 1.057 |
| tail_ratio | 1.038 | 1.015 |
| skew | -0.32 | -0.463 |
| kurtosis | 11.006 | 5.089 |
| hit_rate | 0.232 | 0.514 |
| turnover_ann | 10.45 | None |

- **Gate Sharpe (excess of T-bill): 0.13595654146131939**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.793 · Info ratio -0.181 · Beta 0.643 · Up/Down capture 0.564/0.562
- Sharpe with 2× costs: 0.18806788861321108 · Walk-forward efficiency: 0.24
- Bootstrap: {'p_sharpe_pos': 0.802, 'cagr_p05': -0.066, 'maxdd_p05': -0.8008, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 1.52, '2013': -0.67, '2014': -1.53, '2015': 1.52, '2016': 0.76, '2017': 0.08, '2018': 0.84, '2019': 1.36, '2020': 0.09, '2021': -0.32, '2022': 0.02, '2023': 0.2, '2024': 1.63, '2025': 1.86, '2026': 0.03}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H042_gold_silver_ratio_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.88, "ann_ret": 0.1885, "bars": 2182}, "bear": {"sharpe": -0.66, "ann_ret": -0.15, "bars": 1576}, "calm": {"sharpe": -0.07, "ann_ret": -0.0107, "bars": 2005}, "stressed": {"sharpe": 0.41, "ann_ret": 0.1121, "bars": 1753}, "vix_lt_20": {"sharpe": 0.52, "ann_ret": 0.0923, "bars": 2816}, "vix_20_30": {"sharpe": -0.26, "ann_ret": -0.0686, "bars": 783}, "vix_ge_30": {"sharpe": -0.41, "ann_ret": -0.1962, "bars": 159}, "curve_inverted": {"sharpe": 0.65, "ann_ret": 0.1384, "bars": 614}, "curve_normal": {"sharpe": 0.13, "ann_ret": 0.0286, "bars": 3144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00094, "1": 5e-05, "2": 0.00062, "3": -0.00039, "4": -0.00025}, "month": {"1": 0.00095, "2": -0.00033, "3": 0.00028, "4": 0.00081, "5": 0.00021, "6": -0.00114, "7": 0.00047, "8": 0.00043, "9": -0.00071, "10": -0.00034, "11": 0.00091, "12": 0.00069}}`

## Robustness
- **delay**: `{"sharpe": 0.394, "sharpe_delayed_1bar": 0.326, "retained": 0.827}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.384, "neighbour_median": 0.141, "share_positive": 1.0, "stability": 0.369}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.381, "sharpe_median": 0.392}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.212, "cagr": 0.0226, "max_dd": -0.5353}, "vol_target_0.1": {"sharpe": 0.133, "cagr": 0.0088, "max_dd": -0.4408}, "vol_target_0.15": {"sharpe": 0.135, "cagr": 0.0086, "max_dd": -0.5627}, "vol_target_0.2": {"sharpe": 0.155, "cagr": 0.0108, "max_dd": -0.6344}, "dd_brake_0.1": {"sharpe": 0.225, "cagr": 0.021, "max_dd": -0.3699}, "dd_brake_0.2": {"sharpe": 0.188, "cagr": 0.0168, "max_dd": -0.3881}, "equity_ma_41": {"sharpe": 0.26, "cagr": 0.0265, "max_dd": -0.4066}, "equity_ma_125": {"sharpe": 0.045, "cagr": -0.0039, "max_dd": -0.4438}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +6.4%, Sharpe 0.394, maks. düşüş -45.1%, MC P(≤−%50) 1.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | +13.8% | -8.4% |
| euro_2011 | +3.2% | -6.5% |
| gold_crash_2013 | -15.3% | -27.1% |
| covid_2020 | -19.2% | -35.7% |
| rates_2022 | -10.7% | -25.9% |
| tariff_apr_2025 | -6.9% | -12.6% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.322 · -39% / (0.1, 0.2): 4/6 · 0.33 · -35% / (0.12, 0.25): 4/6 · 0.241 · -50% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.293 · -29% / 0.15: 5/6 · 0.283 · -40% / 0.25: 5/6 · 0.326 · -47% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 0.331 · -34% / 60: 5/6 · 0.416 · -34% / 90: 5/6 · 0.405 · -32% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 4/6 · 0.382 · -48% / 0.05: 2/6 · 0.427 · -43% / 0.07: 1/6 · 0.419 · -45% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · 0.368 · -45% / 0.06: 0/6 · 0.395 · -45% / 0.08: 0/6 · 0.395 · -45% |

## Walk-forward windows
- 2021-06-18 00:00:00 → 2021-12-14 00:00:00: IS 0.65 / OOS -1.301 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2021-12-15 00:00:00 → 2022-06-14 00:00:00: IS 0.614 / OOS -0.224 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2022-06-15 00:00:00 → 2022-12-12 00:00:00: IS 0.49 / OOS 0.472 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=both`
- 2022-12-13 00:00:00 → 2023-06-13 00:00:00: IS 0.376 / OOS 0.414 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2023-06-14 00:00:00 → 2023-12-11 00:00:00: IS 0.337 / OOS -0.06 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`
- 2023-12-12 00:00:00 → 2024-06-11 00:00:00: IS 0.149 / OOS 0.838 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`
- 2024-06-12 00:00:00 → 2024-12-09 00:00:00: IS 0.342 / OOS 3.058 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2024-12-10 00:00:00 → 2025-06-11 00:00:00: IS 0.867 / OOS 1.69 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2025-06-12 00:00:00 → 2025-12-09 00:00:00: IS 1.126 / OOS 1.802 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.662 / OOS -0.069 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`
- 2026-06-11 00:00:00 → 2026-12-08 00:00:00: IS 1.213 / OOS 0.334 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2026-12-09 00:00:00 → 2026-12-18 00:00:00: IS 1.027 / OOS -5.609 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`

## Best variants (full sample, reference only)
- gold_silver_ratio|z_n=504,entry=1.0,neutral=flat: Sharpe 0.384
- gold_silver_ratio|z_n=504,entry=2.0,neutral=both: Sharpe 0.353
- gold_silver_ratio|z_n=504,entry=1.5,neutral=both: Sharpe 0.338
- gold_silver_ratio|z_n=504,entry=1.0,neutral=both: Sharpe 0.334
- gold_silver_ratio|z_n=252,entry=1.5,neutral=flat: Sharpe 0.327
- gold_silver_ratio|z_n=252,entry=2.0,neutral=both: Sharpe 0.287
- gold_silver_ratio|z_n=252,entry=1.5,neutral=both: Sharpe 0.279
- gold_silver_ratio|z_n=126,entry=2.0,neutral=both: Sharpe 0.275
- gold_silver_ratio|z_n=252,entry=1.0,neutral=both: Sharpe 0.274
- gold_silver_ratio|z_n=126,entry=1.5,neutral=both: Sharpe 0.255

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).