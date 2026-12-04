# H007 — ts_momentum on us_sectors [1d]  🟡 WATCH

- Kind: strategy · Source: Moskowitz, Ooi & Pedersen (2012) Time Series Momentum
- For system: `sp500_shock_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-01 00:00:00 · 11 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0002, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `ts_momentum|lookback=252,vol_target=0.15`

## Verdict reasons
- OOS Sharpe (excess of T-bill) 0.362 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H007_ts_momentum_us_sectors_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.88 | 12.88 |
| cagr | 0.0463 | 0.1159 |
| vol | 0.0818 | 0.161 |
| sharpe | 0.595 | 0.762 |
| sharpe_excess_rf | 0.362 | None |
| sortino | 0.477 | 1.066 |
| max_dd | -0.1556 | -0.3634 |
| max_dd_bars | 949 | 329 |
| calmar | 0.298 | 0.319 |
| ulcer | 0.0567 | 0.0539 |
| var95 | -0.0077 | -0.0145 |
| cvar95 | -0.013 | -0.0241 |
| omega | 1.122 | 1.16 |
| tail_ratio | 0.961 | 0.983 |
| skew | -1.348 | -0.565 |
| kurtosis | 15.417 | 19.155 |
| hit_rate | 0.543 | 0.552 |
| turnover_ann | 2.53 | None |

- **Gate Sharpe (excess of T-bill): 0.362**
- Deflated Sharpe: **0.98** · PBO: **0.747** · Reality Check p: **0.998**
- PSR 0.981 · Info ratio -0.635 · Beta 0.367 · Up/Down capture 0.49/0.505
- Sharpe with 2× costs: 0.583 · Walk-forward efficiency: 0.733
- Bootstrap: {'p_sharpe_pos': 0.991, 'cagr_p05': 0.0116, 'maxdd_p05': -0.2968, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 1.07, '2015': 0.0, '2016': 0.42, '2017': 2.54, '2018': -0.23, '2019': 1.11, '2020': -0.51, '2021': 1.54, '2022': -0.92, '2023': 0.36, '2024': 1.37, '2025': 0.64, '2026': 1.15}

![monthly](charts/H007_ts_momentum_us_sectors_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.07, "ann_ret": 0.0838, "bars": 2726}, "bear": {"sharpe": -1.42, "ann_ret": -0.1374, "bars": 515}, "calm": {"sharpe": 1.11, "ann_ret": 0.0689, "bars": 1689}, "stressed": {"sharpe": 0.27, "ann_ret": 0.0266, "bars": 1552}, "vix_lt_20": {"sharpe": 2.44, "ann_ret": 0.165, "bars": 2352}, "vix_20_30": {"sharpe": -1.89, "ann_ret": -0.1713, "bars": 730}, "vix_ge_30": {"sharpe": -3.98, "ann_ret": -0.6627, "bars": 159}, "curve_inverted": {"sharpe": -0.06, "ann_ret": -0.0056, "bars": 614}, "curve_normal": {"sharpe": 0.77, "ann_ret": 0.0613, "bars": 2627}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00032, "1": 4e-05, "2": 0.00027, "3": 5e-05, "4": 0.0003}, "month": {"1": 0.00034, "2": -0.00013, "3": -4e-05, "4": 0.0002, "5": 0.00022, "6": 0.0003, "7": 0.00059, "8": 0.00027, "9": -0.00026, "10": 0.00014, "11": 0.00078, "12": -0.00011}}`

## Robustness
- **delay**: `{"sharpe": 0.716, "sharpe_delayed_1bar": 0.68, "retained": 0.95}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.693, "neighbour_median": 0.693, "share_positive": 1.0, "stability": 1.0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.708, "sharpe_median": 0.715}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.595, "cagr": 0.0463, "max_dd": -0.1556}, "vol_target_0.1": {"sharpe": 0.626, "cagr": 0.0626, "max_dd": -0.1633}, "vol_target_0.15": {"sharpe": 0.647, "cagr": 0.0824, "max_dd": -0.2127}, "vol_target_0.2": {"sharpe": 0.625, "cagr": 0.0861, "max_dd": -0.2552}, "dd_brake_0.1": {"sharpe": 0.477, "cagr": 0.035, "max_dd": -0.2241}, "dd_brake_0.2": {"sharpe": 0.595, "cagr": 0.0463, "max_dd": -0.1556}, "equity_ma_41": {"sharpe": 0.354, "cagr": 0.0186, "max_dd": -0.1254}, "equity_ma_125": {"sharpe": 0.278, "cagr": 0.0163, "max_dd": -0.2064}, "best_by_calmar": "vol_target_0.15"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +8.1%, Sharpe 0.716, maks. düşüş -28.6%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | -10.8% | -16.0% |
| china_2015 | -5.9% | -9.5% |
| q4_2018 | -11.1% | -10.8% |
| covid_2020 | -24.5% | -28.6% |
| bear_2022 | -7.1% | -8.5% |
| tariff_apr_2025 | -3.3% | -8.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/6 · 0.602 · -19% / (0.1, 0.2): 4/6 · 0.653 · -21% / (0.12, 0.25): 2/6 · 0.616 · -24% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.743 · -13% / 0.15: 5/6 · 0.755 · -17% / 0.25: 1/6 · 0.75 · -23% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.224 · -27% / 60: 6/6 · 0.421 · -18% / 90: 5/6 · 0.413 · -22% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/6 · 0.709 · -25% / 0.05: 0/6 · 0.647 · -34% / 0.07: 0/6 · 0.694 · -32% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/6 · 0.698 · -30% / 0.06: 0/6 · 0.632 · -37% / 0.08: 0/6 · 0.668 · -36% |

## Walk-forward windows
- 2020-12-23 00:00:00 → 2021-06-23 00:00:00: IS 0.081 / OOS 2.368 — `ts_momentum|lookback=63,vol_target=0.1`
- 2021-06-24 00:00:00 → 2021-12-20 00:00:00: IS 0.482 / OOS 0.586 — `ts_momentum|lookback=63,vol_target=0.1`
- 2021-12-21 00:00:00 → 2022-06-21 00:00:00: IS 0.754 / OOS -1.024 — `ts_momentum|lookback=63,vol_target=0.15`
- 2022-06-22 00:00:00 → 2022-12-16 00:00:00: IS 0.527 / OOS -0.372 — `ts_momentum|lookback=63,vol_target=0.15`
- 2022-12-19 00:00:00 → 2023-06-20 00:00:00: IS 0.278 / OOS 1.004 — `ts_momentum|lookback=63,vol_target=0.15`
- 2023-06-21 00:00:00 → 2023-12-15 00:00:00: IS 0.895 / OOS -0.643 — `ts_momentum|lookback=63,vol_target=0.1`
- 2023-12-18 00:00:00 → 2024-06-17 00:00:00: IS 0.629 / OOS 1.681 — `ts_momentum|lookback=252,vol_target=0.1`
- 2024-06-18 00:00:00 → 2024-12-13 00:00:00: IS 0.522 / OOS 2.193 — `ts_momentum|lookback=252,vol_target=0.15`
- 2024-12-16 00:00:00 → 2025-06-17 00:00:00: IS 0.678 / OOS -0.214 — `ts_momentum|lookback=252,vol_target=0.15`
- 2025-06-18 00:00:00 → 2025-12-15 00:00:00: IS 0.716 / OOS 1.569 — `ts_momentum|lookback=252,vol_target=0.15`
- 2025-12-16 00:00:00 → 2026-06-16 00:00:00: IS 0.818 / OOS 1.769 — `ts_momentum|lookback=252,vol_target=0.15`
- 2026-06-17 00:00:00 → 2026-12-01 00:00:00: IS 1.084 / OOS 0.308 — `ts_momentum|lookback=252,vol_target=0.15`

## Best variants (full sample, reference only)
- ts_momentum|lookback=63,vol_target=0.1: Sharpe 0.7
- ts_momentum|lookback=63,vol_target=0.15: Sharpe 0.7
- ts_momentum|lookback=252,vol_target=0.15: Sharpe 0.693
- ts_momentum|lookback=252,vol_target=0.1: Sharpe 0.693
- ts_momentum|lookback=126,vol_target=0.15: Sharpe 0.687
- ts_momentum|lookback=126,vol_target=0.1: Sharpe 0.687

## Current targets / signals
```json
{
 "XLRE": 0.0844,
 "XLF": 0.0771,
 "XLP": 0.076,
 "XLB": 0.0712,
 "XLV": 0.0705,
 "XLI": 0.0647,
 "XLY": 0.0596,
 "XLE": 0.0552,
 "XLK": 0.0347
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).