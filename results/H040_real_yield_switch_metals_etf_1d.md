# H040 — real_yield_switch on metals_etf [1d]  ❌ REJECT

- Kind: strategy · Source: Gold vs real interest rates (Erb & Harvey 2013, The Golden Dilemma)
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-01 00:00:00 · 8 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 3 (failed: 0)
- Final variant: `real_yield_switch|n=200`

## Verdict reasons
- DSR 0.277 < 0.9 (luck not excluded after 3 trials)
- OOS Sharpe (excess of T-bill) -0.157 < 0.5
- OOS MaxDD -0.4554 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.407 < 0.85
- only 40% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H040_real_yield_switch_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | -0.0259 | 0.0503 |
| vol | 0.1752 | 0.2448 |
| sharpe | -0.062 | 0.323 |
| sharpe_excess_rf | -0.157 | None |
| sortino | -0.215 | 0.449 |
| max_dd | -0.4554 | -0.5898 |
| max_dd_bars | 3711 | 2115 |
| calmar | -0.057 | 0.085 |
| ulcer | 0.281 | 0.2754 |
| var95 | -0.0185 | -0.0237 |
| cvar95 | -0.0289 | -0.0364 |
| omega | 0.986 | 1.058 |
| tail_ratio | 0.956 | 1.013 |
| skew | -0.27 | -0.456 |
| kurtosis | 5.425 | 5.126 |
| hit_rate | 0.287 | 0.514 |
| turnover_ann | 12.63 | None |

- **Gate Sharpe (excess of T-bill): -0.157**
- Deflated Sharpe: **0.277** · PBO: **0.984** · Reality Check p: **0.996**
- PSR 0.405 · Info ratio -0.526 · Beta 0.512 · Up/Down capture 0.535/0.574
- Sharpe with 2× costs: -0.098 · Walk-forward efficiency: -0.2
- Bootstrap: {'p_sharpe_pos': 0.407, 'cagr_p05': -0.093, 'maxdd_p05': -0.8166, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.42, '2013': 0.66, '2014': 1.07, '2015': -3.09, '2016': -0.75, '2017': 1.07, '2018': -1.01, '2019': -0.32, '2020': 1.79, '2021': -0.3, '2022': -0.03, '2023': -0.76, '2024': 0.16, '2025': 1.14, '2026': -0.77}

![monthly](charts/H040_real_yield_switch_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.61, "ann_ret": 0.1052, "bars": 2182}, "bear": {"sharpe": -0.97, "ann_ret": -0.1728, "bars": 1564}, "calm": {"sharpe": -0.07, "ann_ret": -0.0119, "bars": 2005}, "stressed": {"sharpe": -0.05, "ann_ret": -0.0096, "bars": 1741}, "vix_lt_20": {"sharpe": -0.01, "ann_ret": -0.0022, "bars": 2813}, "vix_20_30": {"sharpe": 0.16, "ann_ret": 0.0345, "bars": 774}, "vix_ge_30": {"sharpe": -1.58, "ann_ret": -0.3857, "bars": 159}, "curve_inverted": {"sharpe": -0.24, "ann_ret": -0.0385, "bars": 614}, "curve_normal": {"sharpe": -0.03, "ann_ret": -0.0054, "bars": 3132}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00015, "1": -0.00029, "2": 3e-05, "3": -7e-05, "4": -2e-05}, "month": {"1": 0.00123, "2": 0.00015, "3": -0.00023, "4": -0.00027, "5": -6e-05, "6": -0.00104, "7": 0.00011, "8": 1e-05, "9": -0.00057, "10": -0.00043, "11": 0.00024, "12": 0.00045}}`

## Robustness
- **delay**: `{"sharpe": -0.05, "sharpe_delayed_1bar": -0.018, "retained": null}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": -0.049, "neighbour_median": 0.132, "share_positive": 1.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.056, "sharpe_median": -0.048}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.062, "cagr": -0.0259, "max_dd": -0.4554}, "vol_target_0.1": {"sharpe": 0.011, "cagr": -0.0054, "max_dd": -0.4207}, "vol_target_0.15": {"sharpe": -0.046, "cagr": -0.0198, "max_dd": -0.5529}, "vol_target_0.2": {"sharpe": -0.076, "cagr": -0.0341, "max_dd": -0.63}, "dd_brake_0.1": {"sharpe": -0.166, "cagr": -0.0202, "max_dd": -0.3596}, "dd_brake_0.2": {"sharpe": -0.179, "cagr": -0.0275, "max_dd": -0.4164}, "equity_ma_41": {"sharpe": 0.032, "cagr": -0.0032, "max_dd": -0.2952}, "equity_ma_125": {"sharpe": -0.027, "cagr": -0.0106, "max_dd": -0.3794}, "best_by_calmar": "equity_ma_41"}`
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
| tariff_apr_2025 | -9.8% | -9.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · -0.324 · -32% / (0.1, 0.2): 3/6 · -0.296 · -32% / (0.12, 0.25): 2/6 · -0.32 · -36% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/6 · -0.06 · -31% / 0.15: 3/6 · -0.094 · -45% / 0.25: 2/6 · -0.06 · -48% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 3/6 · -0.139 · -53% / 60: 3/6 · -0.082 · -49% / 90: 2/6 · -0.222 · -54% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · -0.098 · -52% / 0.05: 1/6 · -0.04 · -48% / 0.07: 0/6 · -0.05 · -48% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · -0.06 · -49% / 0.06: 0/6 · -0.051 · -48% / 0.08: 0/6 · -0.051 · -48% |

## Walk-forward windows
- 2020-12-16 00:00:00 → 2021-06-16 00:00:00: IS 0.83 / OOS 1.129 — `real_yield_switch|n=50`
- 2021-06-17 00:00:00 → 2021-12-13 00:00:00: IS 0.974 / OOS -2.163 — `real_yield_switch|n=50`
- 2021-12-14 00:00:00 → 2022-06-13 00:00:00: IS 0.535 / OOS 0.046 — `real_yield_switch|n=100`
- 2022-06-14 00:00:00 → 2022-12-09 00:00:00: IS 0.554 / OOS 0.3 — `real_yield_switch|n=100`
- 2022-12-12 00:00:00 → 2023-06-12 00:00:00: IS 0.523 / OOS -1.57 — `real_yield_switch|n=100`
- 2023-06-13 00:00:00 → 2023-12-08 00:00:00: IS 0.313 / OOS -0.301 — `real_yield_switch|n=100`
- 2023-12-11 00:00:00 → 2024-06-10 00:00:00: IS -0.131 / OOS 1.53 — `real_yield_switch|n=100`
- 2024-06-11 00:00:00 → 2024-12-06 00:00:00: IS 0.001 / OOS -0.621 — `real_yield_switch|n=200`
- 2024-12-09 00:00:00 → 2025-06-10 00:00:00: IS 0.186 / OOS 1.267 — `real_yield_switch|n=200`
- 2025-06-11 00:00:00 → 2025-12-08 00:00:00: IS 0.326 / OOS -0.214 — `real_yield_switch|n=200`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 0.574 / OOS -0.678 — `real_yield_switch|n=200`
- 2026-06-10 00:00:00 → 2026-12-01 00:00:00: IS 0.386 / OOS -0.806 — `real_yield_switch|n=200`

## Best variants (full sample, reference only)
- real_yield_switch|n=50: Sharpe 0.153
- real_yield_switch|n=100: Sharpe 0.11
- real_yield_switch|n=200: Sharpe -0.049

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).