# H043 — copper_gold_rotation on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Copper/gold ratio as growth signal (risk-on industrial vs safe-haven gold)
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 3 (failed: 0)
- Final variant: `copper_gold_rotation|n=200`

## Verdict reasons
- DSR 0.8740729570669508 < 0.9 (luck not excluded after 3 trials)
- OOS Sharpe (excess of T-bill) 0.2630292861304616 < 0.5
- OOS MaxDD -0.5352 worse than -0.45 (local or USD)
- only 46% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H043_copper_gold_rotation_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.91 | 12.91 |
| cagr | 0.0551 | 0.0776 |
| vol | 0.2662 | 0.2487 |
| sharpe | 0.335 | 0.4256642622033768 |
| sharpe_excess_rf | 0.263 | None |
| sortino | 0.369 | 0.593 |
| max_dd | -0.5352 | -0.4505 |
| max_dd_bars | 1107 | 890 |
| calmar | 0.103 | 0.172 |
| ulcer | 0.2621 | 0.1723 |
| var95 | -0.0271 | -0.0242 |
| cvar95 | -0.039 | -0.0371 |
| omega | 1.06 | 1.077 |
| tail_ratio | 0.975 | 1.009 |
| skew | -0.282 | -0.472 |
| kurtosis | 3.733 | 5.2 |
| hit_rate | 0.51 | 0.522 |
| turnover_ann | 30.9 | None |

- **Gate Sharpe (excess of T-bill): 0.2630292861304616**
- Deflated Sharpe: **0.8740729570669508** · PBO: **0.9445350734094616** · Reality Check p: **0.7724550898203593**
- PSR 0.885 · Info ratio -0.14 · Beta 0.957 · Up/Down capture 0.969/0.979
- Sharpe with 2× costs: 0.2768249446648695 · Walk-forward efficiency: 0.988
- Bootstrap: {'p_sharpe_pos': 0.897, 'cagr_p05': -0.0588, 'maxdd_p05': -0.7919, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -1.01, '2015': -0.64, '2016': 1.38, '2017': 1.34, '2018': -0.9, '2019': 1.37, '2020': 1.58, '2021': -0.53, '2022': -0.71, '2023': -0.19, '2024': 0.58, '2025': 2.33, '2026': -0.54}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H043_copper_gold_rotation_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.35, "ann_ret": 0.3595, "bars": 2038}, "bear": {"sharpe": -1.38, "ann_ret": -0.3654, "bars": 1212}, "calm": {"sharpe": 0.06, "ann_ret": 0.0123, "bars": 1712}, "stressed": {"sharpe": 0.55, "ann_ret": 0.1748, "bars": 1538}, "vix_lt_20": {"sharpe": 0.33, "ann_ret": 0.0777, "bars": 2353}, "vix_20_30": {"sharpe": 0.52, "ann_ret": 0.1555, "bars": 738}, "vix_ge_30": {"sharpe": -0.11, "ann_ret": -0.0488, "bars": 159}, "curve_inverted": {"sharpe": 0.61, "ann_ret": 0.144, "bars": 614}, "curve_normal": {"sharpe": 0.28, "ann_ret": 0.0764, "bars": 2636}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00067, "1": 0.00019, "2": 0.00059, "3": -0.00017, "4": 0.00052}, "month": {"1": 0.00234, "2": 0.00149, "3": -0.00011, "4": 0.00181, "5": -0.00019, "6": -0.00033, "7": 0.00056, "8": 0.00025, "9": -0.00179, "10": -0.00062, "11": 0.00014, "12": 0.00101}}`

## Robustness
- **delay**: `{"sharpe": 0.303, "sharpe_delayed_1bar": 0.256, "retained": 0.842}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.303, "neighbour_median": 0.325, "share_positive": 1.0, "stability": 1.071}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.302, "sharpe_median": 0.307}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.335, "cagr": 0.0551, "max_dd": -0.5352}, "vol_target_0.1": {"sharpe": 0.173, "cagr": 0.0128, "max_dd": -0.303}, "vol_target_0.15": {"sharpe": 0.163, "cagr": 0.0133, "max_dd": -0.4234}, "vol_target_0.2": {"sharpe": 0.158, "cagr": 0.011, "max_dd": -0.526}, "dd_brake_0.1": {"sharpe": 0.348, "cagr": 0.0476, "max_dd": -0.3482}, "dd_brake_0.2": {"sharpe": 0.261, "cagr": 0.0331, "max_dd": -0.4169}, "equity_ma_41": {"sharpe": 0.471, "cagr": 0.0736, "max_dd": -0.2531}, "equity_ma_125": {"sharpe": 0.517, "cagr": 0.0853, "max_dd": -0.3242}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.6%, Sharpe 0.303, maks. düşüş -69.0%, MC P(≤−%50) 2.8%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| euro_2011 | -3.9% | -17.3% |
| gold_crash_2013 | -22.4% | -25.7% |
| covid_2020 | -4.5% | -24.6% |
| rates_2022 | -30.1% | -34.8% |
| tariff_apr_2025 | -1.2% | -7.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/5 · 0.307 · -32% / (0.1, 0.2): 4/5 · 0.212 · -39% / (0.12, 0.25): 4/5 · 0.378 · -33% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/5 · 0.103 · -47% / 0.15: 5/5 · 0.138 · -59% / 0.25: 5/5 · 0.218 · -68% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · 0.171 · -41% / 60: 5/5 · 0.389 · -46% / 90: 4/5 · 0.364 · -33% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/5 · 0.228 · -70% / 0.05: 2/5 · 0.307 · -69% / 0.07: 1/5 · 0.312 · -70% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/5 · 0.292 · -68% / 0.06: 0/5 · 0.302 · -70% / 0.08: 0/5 · 0.303 · -70% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.987 / OOS 0.819 — `copper_gold_rotation|n=50`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.156 / OOS -2.167 — `copper_gold_rotation|n=50`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 0.998 / OOS -0.935 — `copper_gold_rotation|n=50`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.557 / OOS -0.643 — `copper_gold_rotation|n=50`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 0.403 / OOS 0.107 — `copper_gold_rotation|n=200`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 0.155 / OOS -0.366 — `copper_gold_rotation|n=100`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS -0.071 / OOS 0.808 — `copper_gold_rotation|n=200`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS -0.091 / OOS 0.781 — `copper_gold_rotation|n=200`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 0.267 / OOS 2.185 — `copper_gold_rotation|n=200`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 0.729 / OOS 2.216 — `copper_gold_rotation|n=200`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 1.165 / OOS 0.36 — `copper_gold_rotation|n=200`
- 2026-06-18 00:00:00 → 2026-12-15 00:00:00: IS 1.053 / OOS -1.538 — `copper_gold_rotation|n=200`

## Best variants (full sample, reference only)
- copper_gold_rotation|n=100: Sharpe 0.334
- copper_gold_rotation|n=50: Sharpe 0.316
- copper_gold_rotation|n=200: Sharpe 0.303

## Current targets / signals
```json
{
 "SLV": 0.1667,
 "PPLT": 0.1667,
 "PALL": 0.1667,
 "CPER": 0.1667,
 "SIL": 0.1667,
 "COPX": 0.1667
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).