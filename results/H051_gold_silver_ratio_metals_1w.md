# H051 — gold_silver_ratio on metals [1w]  🟡 WATCH

- Kind: strategy · Source: Gold/silver ratio mean reversion (relative value)
- For system: `metals`
- Data: 2005-01-07 00:00:00 → 2026-12-04 00:00:00 · 5 assets · 52.2 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 18 (failed: 0)
- Final variant: `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`

## Verdict reasons
- DSR 0.713 < 0.9 (luck not excluded after 18 trials)
- OOS Sharpe (excess of T-bill) 0.285 < 0.5
- OOS MaxDD -0.6101 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H051_gold_silver_ratio_metals_1w_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 17.9 | 17.9 |
| cagr | 0.0517 | 0.0851 |
| vol | 0.1971 | 0.2209 |
| sharpe | 0.355 | 0.481 |
| sharpe_excess_rf | 0.285 | None |
| sortino | 0.408 | 0.702 |
| max_dd | -0.6101 | -0.5034 |
| max_dd_bars | 705 | 465 |
| calmar | 0.085 | 0.169 |
| ulcer | 0.3728 | 0.2315 |
| var95 | -0.04 | -0.043 |
| cvar95 | -0.0678 | -0.0684 |
| omega | 1.217 | 1.199 |
| tail_ratio | 1.138 | 1.065 |
| skew | -0.426 | -0.187 |
| kurtosis | 9.39 | 3.747 |
| hit_rate | 0.261 | 0.549 |
| turnover_ann | 4.58 | None |

- **Gate Sharpe (excess of T-bill): 0.285**
- Deflated Sharpe: **0.713** · PBO: **0.791** · Reality Check p: **0.454**
- PSR 0.931 · Info ratio -0.216 · Beta 0.611 · Up/Down capture 0.548/0.526
- Sharpe with 2× costs: 0.339 · Walk-forward efficiency: 0.41
- Bootstrap: {'p_sharpe_pos': 0.944, 'cagr_p05': -0.0223, 'maxdd_p05': -0.7034, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2009': 1.39, '2010': 1.91, '2011': 0.08, '2012': 0.49, '2013': -1.76, '2014': -0.03, '2015': -1.21, '2016': 0.98, '2017': 0.0, '2018': -0.36, '2019': 1.04, '2020': -0.15, '2021': 0.0, '2022': 0.34, '2023': 1.06, '2024': 2.14, '2025': 1.41, '2026': -0.88}

![monthly](charts/H051_gold_silver_ratio_metals_1w_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.03, "ann_ret": 0.212, "bars": 612}, "bear": {"sharpe": -1.16, "ann_ret": -0.199, "bars": 323}, "calm": {"sharpe": 0.26, "ann_ret": 0.0357, "bars": 487}, "stressed": {"sharpe": 0.44, "ann_ret": 0.1073, "bars": 448}, "vix_lt_20": {"sharpe": 0.48, "ann_ret": 0.0682, "bars": 627}, "vix_20_30": {"sharpe": 0.9, "ann_ret": 0.1808, "bars": 235}, "vix_ge_30": {"sharpe": -0.61, "ann_ret": -0.2705, "bars": 73}, "curve_inverted": {"sharpe": 0.66, "ann_ret": 0.1353, "bars": 125}, "curve_normal": {"sharpe": 0.31, "ann_ret": 0.06, "bars": 810}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"4": 0.00134}, "month": {"1": 0.00217, "2": -0.00064, "3": 0.00268, "4": 0.00319, "5": 0.00266, "6": -0.00255, "7": 0.0003, "8": 0.00351, "9": 0.00088, "10": 0.00065, "11": -0.00069, "12": 0.00369}}`

## Robustness
- **delay**: `{"sharpe": 0.565, "sharpe_delayed_1bar": 0.602, "retained": 1.065}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.564, "neighbour_median": 0.551, "share_positive": 1.0, "stability": 0.977}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.562, "sharpe_median": 0.565}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.355, "cagr": 0.0517, "max_dd": -0.6101}, "vol_target_0.1": {"sharpe": 0.334, "cagr": 0.0362, "max_dd": -0.5638}, "vol_target_0.15": {"sharpe": 0.313, "cagr": 0.04, "max_dd": -0.6786}, "vol_target_0.2": {"sharpe": 0.31, "cagr": 0.044, "max_dd": -0.7469}, "dd_brake_0.1": {"sharpe": 0.408, "cagr": 0.0488, "max_dd": -0.4331}, "dd_brake_0.2": {"sharpe": 0.372, "cagr": 0.046, "max_dd": -0.511}, "equity_ma_8": {"sharpe": 0.369, "cagr": 0.0418, "max_dd": -0.3404}, "equity_ma_26": {"sharpe": 0.448, "cagr": 0.0538, "max_dd": -0.3646}, "best_by_calmar": "equity_ma_26"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +11.2%, Sharpe 0.565, maks. düşüş -56.7%, MC P(≤−%50) 14.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | +6.5% | -24.2% |
| euro_2011 | -10.5% | -21.9% |
| gold_crash_2013 | -25.4% | -22.3% |
| covid_2020 | -24.4% | -27.5% |
| rates_2022 | -17.2% | -22.9% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/5 · 0.734 · -24% / (0.1, 0.2): 5/5 · 0.666 · -32% / (0.12, 0.25): 5/5 · 0.607 · -38% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/5 · 0.421 · -40% / 0.15: 5/5 · 0.467 · -44% / 0.25: 5/5 · 0.539 · -52% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · 0.454 · -37% / 60: 5/5 · 0.319 · -59% / 90: 5/5 · 0.324 · -59% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/5 · 0.565 · -57% / 0.05: 0/5 · 0.565 · -57% / 0.07: 0/5 · 0.565 · -57% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 4/5 · 0.531 · -51% / 0.06: 3/5 · 0.554 · -56% / 0.08: 3/5 · 0.573 · -57% |

## Walk-forward windows
- 2020-12-25 00:00:00 → 2021-06-18 00:00:00: IS 0.742 / OOS -1.417 — `gold_silver_ratio|z_n=504,entry=1.5,neutral=flat`
- 2021-06-25 00:00:00 → 2021-12-17 00:00:00: IS 0.742 / OOS 0.0 — `gold_silver_ratio|z_n=504,entry=1.5,neutral=flat`
- 2021-12-24 00:00:00 → 2022-06-17 00:00:00: IS 0.726 / OOS 0.585 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`
- 2022-06-24 00:00:00 → 2022-12-16 00:00:00: IS 0.694 / OOS 0.225 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`
- 2022-12-23 00:00:00 → 2023-06-16 00:00:00: IS 0.583 / OOS 0.699 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=both`
- 2023-06-23 00:00:00 → 2023-12-15 00:00:00: IS 0.868 / OOS 2.208 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`
- 2023-12-22 00:00:00 → 2024-06-14 00:00:00: IS 0.697 / OOS 2.335 — `gold_silver_ratio|z_n=504,entry=1.0,neutral=flat`
- 2024-06-21 00:00:00 → 2024-12-13 00:00:00: IS 1.204 / OOS 1.889 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2024-12-20 00:00:00 → 2025-06-13 00:00:00: IS 1.443 / OOS 1.466 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2025-06-20 00:00:00 → 2025-12-12 00:00:00: IS 1.472 / OOS 1.358 — `gold_silver_ratio|z_n=126,entry=1.0,neutral=flat`
- 2025-12-19 00:00:00 → 2026-06-12 00:00:00: IS 1.69 / OOS -0.011 — `gold_silver_ratio|z_n=126,entry=1.5,neutral=both`
- 2026-06-19 00:00:00 → 2026-12-04 00:00:00: IS 1.541 / OOS -1.25 — `gold_silver_ratio|z_n=504,entry=2.0,neutral=both`

## Best variants (full sample, reference only)
- gold_silver_ratio|z_n=504,entry=1.5,neutral=both: Sharpe 0.581
- gold_silver_ratio|z_n=504,entry=1.0,neutral=both: Sharpe 0.579
- gold_silver_ratio|z_n=252,entry=1.0,neutral=both: Sharpe 0.577
- gold_silver_ratio|z_n=126,entry=1.0,neutral=both: Sharpe 0.569
- gold_silver_ratio|z_n=504,entry=2.0,neutral=both: Sharpe 0.564
- gold_silver_ratio|z_n=252,entry=1.5,neutral=both: Sharpe 0.563
- gold_silver_ratio|z_n=252,entry=2.0,neutral=both: Sharpe 0.551
- gold_silver_ratio|z_n=126,entry=1.5,neutral=both: Sharpe 0.529
- gold_silver_ratio|z_n=504,entry=1.0,neutral=flat: Sharpe 0.524
- gold_silver_ratio|z_n=126,entry=2.0,neutral=both: Sharpe 0.506

## Current targets / signals
```json
{
 "GC=F": 0.5,
 "SI=F": 0.5
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).