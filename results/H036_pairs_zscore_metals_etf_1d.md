# H036 — pairs_zscore on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Gatev, Goetzmann & Rouwenhorst (2006) Pairs Trading; Vidyamurthy (2004)
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 24 (failed: 0)
- Final variant: `pairs_zscore|form=252,entry_z=2.0,min_corr=0.8,hedge=ratio`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 24 trials)
- OOS Sharpe (excess of T-bill) -0.36489193168771 < 0.5
- bootstrap P(SR>0) 0.732 < 0.85
- only 54% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H036_pairs_zscore_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.91 | 12.91 |
| cagr | 0.0044 | 0.0776 |
| vol | 0.0384 | 0.2487 |
| sharpe | 0.134 | 0.4256642623823542 |
| sharpe_excess_rf | -0.365 | None |
| sortino | -0.523 | 0.593 |
| max_dd | -0.1084 | -0.4505 |
| max_dd_bars | 1195 | 890 |
| calmar | 0.041 | 0.172 |
| ulcer | 0.0268 | 0.1723 |
| var95 | -0.0031 | -0.0242 |
| cvar95 | -0.0058 | -0.0371 |
| omega | 1.036 | 1.077 |
| tail_ratio | 0.941 | 1.009 |
| skew | 0.919 | -0.472 |
| kurtosis | 31.344 | 5.2 |
| hit_rate | 0.329 | 0.522 |
| turnover_ann | 7.47 | None |

- **Gate Sharpe (excess of T-bill): -0.36489193168771**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.685 · Info ratio -0.396 · Beta -0.011 · Up/Down capture -0.012/-0.016
- Sharpe with 2× costs: 0.03643607843026493 · Walk-forward efficiency: 0.154
- Bootstrap: {'p_sharpe_pos': 0.732, 'cagr_p05': -0.0102, 'maxdd_p05': -0.2084, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -0.05, '2015': 0.06, '2016': -1.7, '2017': 1.55, '2018': -0.34, '2019': -0.12, '2020': 0.27, '2021': -0.2, '2022': 0.26, '2023': 1.32, '2024': 1.45, '2025': -0.84, '2026': 0.32}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H036_pairs_zscore_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.17, "ann_ret": 0.0074, "bars": 2038}, "bear": {"sharpe": 0.05, "ann_ret": 0.0014, "bars": 1212}, "calm": {"sharpe": -0.25, "ann_ret": -0.0071, "bars": 1712}, "stressed": {"sharpe": 0.39, "ann_ret": 0.0187, "bars": 1538}, "vix_lt_20": {"sharpe": -0.05, "ann_ret": -0.0017, "bars": 2353}, "vix_20_30": {"sharpe": 0.96, "ann_ret": 0.0334, "bars": 738}, "vix_ge_30": {"sharpe": -0.31, "ann_ret": -0.0255, "bars": 159}, "curve_inverted": {"sharpe": 0.65, "ann_ret": 0.0239, "bars": 614}, "curve_normal": {"sharpe": 0.02, "ann_ret": 0.0008, "bars": 2636}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00014, "1": -4e-05, "2": 3e-05, "3": -8e-05, "4": 7e-05}, "month": {"1": 8e-05, "2": -0.00021, "3": 0.00031, "4": 0.00015, "5": -4e-05, "6": -9e-05, "7": 3e-05, "8": -0.00011, "9": 6e-05, "10": 8e-05, "11": 9e-05, "12": -0.00013}}`

## Robustness
- **delay**: `{"sharpe": 0.315, "sharpe_delayed_1bar": 0.363, "retained": 1.154}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.3, "neighbour_median": 0.268, "share_positive": 1.0, "stability": 0.895}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.185, "sharpe_median": 0.283}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.134, "cagr": 0.0044, "max_dd": -0.1084}, "vol_target_0.1": {"sharpe": 0.035, "cagr": 0.0003, "max_dd": -0.1809}, "vol_target_0.15": {"sharpe": 0.074, "cagr": 0.0028, "max_dd": -0.1987}, "vol_target_0.2": {"sharpe": 0.124, "cagr": 0.0065, "max_dd": -0.2087}, "dd_brake_0.1": {"sharpe": 0.124, "cagr": 0.004, "max_dd": -0.1085}, "dd_brake_0.2": {"sharpe": 0.134, "cagr": 0.0044, "max_dd": -0.1084}, "equity_ma_41": {"sharpe": -0.319, "cagr": -0.0068, "max_dd": -0.1125}, "equity_ma_125": {"sharpe": -0.068, "cagr": -0.0017, "max_dd": -0.1147}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +0.3%, Sharpe 0.315, maks. düşüş -3.3%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| euro_2011 | +0.5% | -0.1% |
| gold_crash_2013 | +0.5% | -0.1% |
| covid_2020 | -0.7% | -1.2% |
| rates_2022 | +0.2% | -0.2% |
| tariff_apr_2025 | +0.2% | -0.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 0/5 · 0.315 · -3% / (0.1, 0.2): 0/5 · 0.315 · -3% / (0.12, 0.25): 0/5 · 0.315 · -3% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 0/5 · 0.315 · -3% / 0.15: 0/5 · 0.315 · -3% / 0.25: 0/5 · 0.315 · -3% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 1/5 · -1.506 · -15% / 60: 1/5 · -1.314 · -14% / 90: 1/5 · -1.115 · -13% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/5 · 0.315 · -3% / 0.05: 0/5 · 0.315 · -3% / 0.07: 0/5 · 0.315 · -3% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/5 · 0.199 · -3% / 0.06: 0/5 · 0.299 · -3% / 0.08: 0/5 · 0.306 · -3% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.703 / OOS -0.281 — `pairs_zscore|form=126,entry_z=2.0,min_corr=0.6,hedge=ols`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 0.695 / OOS 0.0 — `pairs_zscore|form=126,entry_z=2.0,min_corr=0.6,hedge=ols`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 0.695 / OOS -0.256 — `pairs_zscore|form=126,entry_z=2.0,min_corr=0.6,hedge=ols`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.595 / OOS 0.471 — `pairs_zscore|form=126,entry_z=2.0,min_corr=0.8,hedge=ratio`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 0.785 / OOS 0.931 — `pairs_zscore|form=252,entry_z=2.0,min_corr=0.6,hedge=ratio`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 1.088 / OOS 1.971 — `pairs_zscore|form=252,entry_z=1.5,min_corr=0.6,hedge=ratio`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 1.647 / OOS 0.75 — `pairs_zscore|form=252,entry_z=1.5,min_corr=0.6,hedge=ratio`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 1.432 / OOS 2.021 — `pairs_zscore|form=252,entry_z=1.5,min_corr=0.6,hedge=ratio`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 1.689 / OOS -0.46 — `pairs_zscore|form=252,entry_z=1.5,min_corr=0.6,hedge=ratio`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 1.101 / OOS -0.478 — `pairs_zscore|form=252,entry_z=1.5,min_corr=0.6,hedge=ratio`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 0.842 / OOS -0.207 — `pairs_zscore|form=126,entry_z=1.5,min_corr=0.6,hedge=ratio`
- 2026-06-18 00:00:00 → 2026-12-15 00:00:00: IS 0.964 / OOS 0.188 — `pairs_zscore|form=252,entry_z=2.0,min_corr=0.8,hedge=ratio`

## Best variants (full sample, reference only)
- pairs_zscore|form=126,entry_z=2.0,min_corr=0.6,hedge=ratio: Sharpe 0.414
- pairs_zscore|form=252,entry_z=2.0,min_corr=0.6,hedge=ratio: Sharpe 0.412
- pairs_zscore|form=126,entry_z=2.0,min_corr=0.8,hedge=ratio: Sharpe 0.383
- pairs_zscore|form=126,entry_z=1.5,min_corr=0.6,hedge=ratio: Sharpe 0.365
- pairs_zscore|form=252,entry_z=1.5,min_corr=0.6,hedge=ratio: Sharpe 0.335
- pairs_zscore|form=126,entry_z=2.5,min_corr=0.6,hedge=ols: Sharpe 0.305
- pairs_zscore|form=252,entry_z=2.0,min_corr=0.8,hedge=ratio: Sharpe 0.3
- pairs_zscore|form=252,entry_z=2.5,min_corr=0.6,hedge=ratio: Sharpe 0.291
- pairs_zscore|form=126,entry_z=2.5,min_corr=0.8,hedge=ratio: Sharpe 0.184
- pairs_zscore|form=126,entry_z=2.5,min_corr=0.6,hedge=ratio: Sharpe 0.165

## Current targets / signals
```json
{
 "SLV": 0.1,
 "COPX": 0.1,
 "PPLT": -0.05,
 "GDX": -0.05,
 "SIL": -0.1
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).