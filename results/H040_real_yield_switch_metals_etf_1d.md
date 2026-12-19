# H040 — real_yield_switch on metals_etf [1d]  ❌ REJECT

- Kind: strategy · Source: Gold vs real interest rates (Erb & Harvey 2013, The Golden Dilemma)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 3 (failed: 0)
- Final variant: `real_yield_switch|n=200`

## Verdict reasons
- DSR 0.28432156003616416 < 0.9 (luck not excluded after 3 trials)
- OOS Sharpe (excess of T-bill) -0.18937082039541822 < 0.5
- OOS MaxDD -0.4554 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.36 < 0.85
- only 40% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H040_real_yield_switch_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | -0.0307 | 0.0494 |
| vol | 0.1733 | 0.2454 |
| sharpe | -0.093 | 0.31975416286268615 |
| sharpe_excess_rf | -0.189 | None |
| sortino | -0.259 | 0.444 |
| max_dd | -0.4554 | -0.5898 |
| max_dd_bars | 3724 | 2115 |
| calmar | -0.067 | 0.084 |
| ulcer | 0.2978 | 0.276 |
| var95 | -0.0183 | -0.0238 |
| cvar95 | -0.0287 | -0.0366 |
| omega | 0.979 | 1.057 |
| tail_ratio | 0.957 | 1.015 |
| skew | -0.283 | -0.463 |
| kurtosis | 5.622 | 5.089 |
| hit_rate | 0.28 | 0.514 |
| turnover_ann | 13.13 | None |

- **Gate Sharpe (excess of T-bill): -0.18937082039541822**
- Deflated Sharpe: **0.28432156003616416** · PBO: **0.9782490483958673** · Reality Check p: **0.9900199600798403**
- PSR 0.359 · Info ratio -0.545 · Beta 0.499 · Up/Down capture 0.521/0.563
- Sharpe with 2× costs: -0.1309969949818554 · Walk-forward efficiency: -0.306
- Bootstrap: {'p_sharpe_pos': 0.36, 'cagr_p05': -0.0947, 'maxdd_p05': -0.8327, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.44, '2013': 0.66, '2014': 1.07, '2015': -3.09, '2016': -0.75, '2017': 1.07, '2018': -1.01, '2019': -0.32, '2020': 1.79, '2021': -0.5, '2022': -0.17, '2023': -0.76, '2024': 0.16, '2025': 1.14, '2026': -0.75}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H040_real_yield_switch_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.53, "ann_ret": 0.0904, "bars": 2182}, "bear": {"sharpe": -0.93, "ann_ret": -0.1637, "bars": 1576}, "calm": {"sharpe": -0.11, "ann_ret": -0.0169, "bars": 2005}, "stressed": {"sharpe": -0.08, "ann_ret": -0.0152, "bars": 1753}, "vix_lt_20": {"sharpe": -0.03, "ann_ret": -0.0051, "bars": 2816}, "vix_20_30": {"sharpe": 0.01, "ann_ret": 0.0014, "bars": 783}, "vix_ge_30": {"sharpe": -1.26, "ann_ret": -0.2982, "bars": 159}, "curve_inverted": {"sharpe": -0.24, "ann_ret": -0.0385, "bars": 614}, "curve_normal": {"sharpe": -0.07, "ann_ret": -0.0118, "bars": 3144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00013, "1": -0.00027, "2": 2e-05, "3": -0.00017, "4": -2e-05}, "month": {"1": 0.00125, "2": 0.00014, "3": -0.00023, "4": -0.00027, "5": -9e-05, "6": -0.00112, "7": 0.00011, "8": 1e-05, "9": -0.00057, "10": -0.00043, "11": 0.00024, "12": 0.00029}}`

## Robustness
- **delay**: `{"sharpe": -0.05, "sharpe_delayed_1bar": -0.018, "retained": null}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": -0.049, "neighbour_median": 0.132, "share_positive": 1.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.05, "sharpe_median": -0.047}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.093, "cagr": -0.0307, "max_dd": -0.4554}, "vol_target_0.1": {"sharpe": -0.01, "cagr": -0.0079, "max_dd": -0.4206}, "vol_target_0.15": {"sharpe": -0.07, "cagr": -0.0234, "max_dd": -0.5573}, "vol_target_0.2": {"sharpe": -0.102, "cagr": -0.0389, "max_dd": -0.6425}, "dd_brake_0.1": {"sharpe": -0.186, "cagr": -0.0217, "max_dd": -0.3732}, "dd_brake_0.2": {"sharpe": -0.15, "cagr": -0.0228, "max_dd": -0.383}, "equity_ma_41": {"sharpe": 0.053, "cagr": -0.0006, "max_dd": -0.2738}, "equity_ma_125": {"sharpe": 0.012, "cagr": -0.0058, "max_dd": -0.3727}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -2.4%, Sharpe -0.05, maks. düşüş -48.1%, MC P(≤−%50) 0.4%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | +0.0% | 0.0% |
| euro_2011 | -5.3% | -8.6% |
| gold_crash_2013 | +0.0% | 0.0% |
| covid_2020 | +0.0% | 0.0% |
| rates_2022 | -29.9% | -33.5% |
| tariff_apr_2025 | -9.8% | -9.8% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · -0.324 · -32% / (0.1, 0.2): 3/6 · -0.296 · -32% / (0.12, 0.25): 2/6 · -0.319 · -36% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/6 · -0.06 · -31% / 0.15: 3/6 · -0.094 · -45% / 0.25: 2/6 · -0.06 · -48% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 3/6 · -0.139 · -53% / 60: 3/6 · -0.082 · -49% / 90: 2/6 · -0.222 · -54% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · -0.098 · -52% / 0.05: 1/6 · -0.04 · -48% / 0.07: 0/6 · -0.05 · -48% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · -0.06 · -49% / 0.06: 0/6 · -0.051 · -48% / 0.08: 0/6 · -0.05 · -48% |

## Walk-forward windows
- 2021-06-18 00:00:00 → 2021-12-14 00:00:00: IS 0.857 / OOS -1.743 — `real_yield_switch|n=50`
- 2021-12-15 00:00:00 → 2022-06-14 00:00:00: IS 0.534 / OOS -0.734 — `real_yield_switch|n=50`
- 2022-06-15 00:00:00 → 2022-12-12 00:00:00: IS 0.534 / OOS 0.403 — `real_yield_switch|n=100`
- 2022-12-13 00:00:00 → 2023-06-13 00:00:00: IS 0.523 / OOS -1.575 — `real_yield_switch|n=100`
- 2023-06-14 00:00:00 → 2023-12-11 00:00:00: IS 0.313 / OOS -0.298 — `real_yield_switch|n=100`
- 2023-12-12 00:00:00 → 2024-06-11 00:00:00: IS -0.13 / OOS 1.399 — `real_yield_switch|n=100`
- 2024-06-12 00:00:00 → 2024-12-09 00:00:00: IS -0.017 / OOS -0.248 — `real_yield_switch|n=200`
- 2024-12-10 00:00:00 → 2025-06-11 00:00:00: IS 0.218 / OOS 1.111 — `real_yield_switch|n=200`
- 2025-06-12 00:00:00 → 2025-12-09 00:00:00: IS 0.329 / OOS -0.255 — `real_yield_switch|n=200`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 0.574 / OOS -0.893 — `real_yield_switch|n=200`
- 2026-06-11 00:00:00 → 2026-12-08 00:00:00: IS 0.332 / OOS -0.606 — `real_yield_switch|n=200`
- 2026-12-09 00:00:00 → 2026-12-18 00:00:00: IS 0.163 / OOS 0.0 — `real_yield_switch|n=200`

## Best variants (full sample, reference only)
- real_yield_switch|n=50: Sharpe 0.153
- real_yield_switch|n=100: Sharpe 0.11
- real_yield_switch|n=200: Sharpe -0.049

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).