# H033 — ts_momentum on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012) Time Series Momentum
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-01 00:00:00 · 8 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `ts_momentum|lookback=252,vol_target=0.1`

## Verdict reasons
- DSR 0.799 < 0.9 (luck not excluded after 6 trials)
- OOS Sharpe (excess of T-bill) 0.101 < 0.5
- only 46% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H033_ts_momentum_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.88 | 12.88 |
| cagr | 0.0239 | 0.0804 |
| vol | 0.07 | 0.2481 |
| sharpe | 0.373 | 0.436 |
| sharpe_excess_rf | 0.101 | None |
| sortino | 0.136 | 0.609 |
| max_dd | -0.2068 | -0.4505 |
| max_dd_bars | 1100 | 890 |
| calmar | 0.116 | 0.178 |
| ulcer | 0.0833 | 0.1711 |
| var95 | -0.0068 | -0.0241 |
| cvar95 | -0.0112 | -0.0368 |
| omega | 1.08 | 1.079 |
| tail_ratio | 1.014 | 1.006 |
| skew | -0.737 | -0.463 |
| kurtosis | 9.876 | 5.233 |
| hit_rate | 0.443 | 0.521 |
| turnover_ann | 1.78 | None |

- **Gate Sharpe (excess of T-bill): 0.101**
- Deflated Sharpe: **0.799** · PBO: **0.466** · Reality Check p: **0.854**
- PSR 0.908 · Info ratio -0.413 · Beta 0.218 · Up/Down capture 0.229/0.228
- Sharpe with 2× costs: 0.36 · Walk-forward efficiency: 1.101
- Bootstrap: {'p_sharpe_pos': 0.923, 'cagr_p05': -0.0075, 'maxdd_p05': -0.3034, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -0.62, '2015': -1.17, '2016': 0.22, '2017': 1.49, '2018': -0.4, '2019': 0.96, '2020': 0.68, '2021': -0.09, '2022': -0.97, '2023': -2.02, '2024': 0.22, '2025': 2.68, '2026': -0.29}

![monthly](charts/H033_ts_momentum_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.84, "ann_ret": 0.0674, "bars": 2038}, "bear": {"sharpe": -0.94, "ann_ret": -0.0439, "bars": 1203}, "calm": {"sharpe": 0.87, "ann_ret": 0.049, "bars": 1713}, "stressed": {"sharpe": 0.01, "ann_ret": 0.0005, "bars": 1528}, "vix_lt_20": {"sharpe": 0.66, "ann_ret": 0.0415, "bars": 2352}, "vix_20_30": {"sharpe": 0.19, "ann_ret": 0.0131, "bars": 730}, "vix_ge_30": {"sharpe": -1.04, "ann_ret": -0.1423, "bars": 159}, "curve_inverted": {"sharpe": -0.33, "ann_ret": -0.0232, "bars": 614}, "curve_normal": {"sharpe": 0.54, "ann_ret": 0.0376, "bars": 2627}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00027, "1": 0.00023, "2": 0.00027, "3": -0.00018, "4": -7e-05}, "month": {"1": 0.00024, "2": -2e-05, "3": -7e-05, "4": 0.00017, "5": -9e-05, "6": -7e-05, "7": 0.00052, "8": 0.00035, "9": -0.00028, "10": -2e-05, "11": 8e-05, "12": 0.00044}}`

## Robustness
- **delay**: `{"sharpe": 0.334, "sharpe_delayed_1bar": 0.293, "retained": 0.876}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.323, "neighbour_median": 0.323, "share_positive": 1.0, "stability": 1.0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.327, "sharpe_median": 0.347}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.373, "cagr": 0.0239, "max_dd": -0.2068}, "vol_target_0.1": {"sharpe": 0.296, "cagr": 0.0231, "max_dd": -0.3326}, "vol_target_0.15": {"sharpe": 0.297, "cagr": 0.0286, "max_dd": -0.3746}, "vol_target_0.2": {"sharpe": 0.341, "cagr": 0.037, "max_dd": -0.3743}, "dd_brake_0.1": {"sharpe": 0.329, "cagr": 0.0191, "max_dd": -0.16}, "dd_brake_0.2": {"sharpe": 0.367, "cagr": 0.0235, "max_dd": -0.2047}, "equity_ma_41": {"sharpe": 0.413, "cagr": 0.0211, "max_dd": -0.0928}, "equity_ma_125": {"sharpe": 0.419, "cagr": 0.0231, "max_dd": -0.0917}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +1.7%, Sharpe 0.334, maks. düşüş -14.4%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| euro_2011 | -5.7% | -7.8% |
| gold_crash_2013 | -0.8% | -1.6% |
| covid_2020 | -3.8% | -8.7% |
| rates_2022 | -3.1% | -4.0% |
| tariff_apr_2025 | -1.9% | -3.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/5 · 0.261 · -12% / (0.1, 0.2): 0/5 · 0.213 · -15% / (0.12, 0.25): 0/5 · 0.255 · -14% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/5 · 0.314 · -14% / 0.15: 1/5 · 0.33 · -14% / 0.25: 0/5 · 0.334 · -14% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · -0.133 · -21% / 60: 5/5 · 0.056 · -15% / 90: 5/5 · 0.114 · -15% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/5 · 0.334 · -14% / 0.05: 0/5 · 0.334 · -14% / 0.07: 0/5 · 0.334 · -14% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/5 · 0.296 · -15% / 0.06: 0/5 · 0.327 · -15% / 0.08: 0/5 · 0.333 · -15% |

## Walk-forward windows
- 2020-12-23 00:00:00 → 2021-06-23 00:00:00: IS 0.612 / OOS 0.629 — `ts_momentum|lookback=126,vol_target=0.15`
- 2021-06-24 00:00:00 → 2021-12-20 00:00:00: IS 0.812 / OOS -1.29 — `ts_momentum|lookback=126,vol_target=0.1`
- 2021-12-21 00:00:00 → 2022-06-21 00:00:00: IS 0.653 / OOS -1.13 — `ts_momentum|lookback=126,vol_target=0.1`
- 2022-06-22 00:00:00 → 2022-12-16 00:00:00: IS 0.506 / OOS -1.952 — `ts_momentum|lookback=252,vol_target=0.15`
- 2022-12-19 00:00:00 → 2023-06-20 00:00:00: IS 0.277 / OOS -2.475 — `ts_momentum|lookback=252,vol_target=0.15`
- 2023-06-21 00:00:00 → 2023-12-15 00:00:00: IS 0.306 / OOS -1.679 — `ts_momentum|lookback=63,vol_target=0.15`
- 2023-12-18 00:00:00 → 2024-06-17 00:00:00: IS -0.235 / OOS 1.203 — `ts_momentum|lookback=252,vol_target=0.1`
- 2024-06-18 00:00:00 → 2024-12-13 00:00:00: IS -0.085 / OOS 0.102 — `ts_momentum|lookback=63,vol_target=0.1`
- 2024-12-16 00:00:00 → 2025-06-17 00:00:00: IS 0.159 / OOS 1.873 — `ts_momentum|lookback=252,vol_target=0.15`
- 2025-06-18 00:00:00 → 2025-12-15 00:00:00: IS 0.662 / OOS 3.056 — `ts_momentum|lookback=126,vol_target=0.1`
- 2025-12-16 00:00:00 → 2026-06-16 00:00:00: IS 1.268 / OOS 0.871 — `ts_momentum|lookback=126,vol_target=0.1`
- 2026-06-17 00:00:00 → 2026-12-01 00:00:00: IS 1.285 / OOS -1.391 — `ts_momentum|lookback=252,vol_target=0.1`

## Best variants (full sample, reference only)
- ts_momentum|lookback=126,vol_target=0.15: Sharpe 0.47
- ts_momentum|lookback=126,vol_target=0.1: Sharpe 0.47
- ts_momentum|lookback=252,vol_target=0.15: Sharpe 0.323
- ts_momentum|lookback=252,vol_target=0.1: Sharpe 0.323
- ts_momentum|lookback=63,vol_target=0.15: Sharpe 0.236
- ts_momentum|lookback=63,vol_target=0.1: Sharpe 0.236

## Current targets / signals
```json
{
 "CPER": 0.0457,
 "COPX": 0.0262
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).