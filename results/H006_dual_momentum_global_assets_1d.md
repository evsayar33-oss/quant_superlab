# H006 — dual_momentum on global_assets [1d]  🟡 WATCH

- Kind: strategy · Source: Antonacci (2014) Dual Momentum Investing
- For system: `macro-model`
- Data: 2008-01-02 00:00:00 → 2026-12-04 00:00:00 · 10 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `dual_momentum|lookback=252,top_n=1`

## Verdict reasons
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H006_dual_momentum_global_assets_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.1126 | 0.0812 |
| vol | 0.1366 | 0.1116 |
| sharpe | 0.85 | 0.756 |
| sharpe_excess_rf | 0.728 | None |
| sortino | 0.999 | 1.058 |
| max_dd | -0.2768 | -0.2308 |
| max_dd_bars | 501 | 630 |
| calmar | 0.407 | 0.352 |
| ulcer | 0.0607 | 0.0554 |
| var95 | -0.0124 | -0.0104 |
| cvar95 | -0.0213 | -0.0163 |
| omega | 1.175 | 1.147 |
| tail_ratio | 1.03 | 1.018 |
| skew | -0.938 | -0.619 |
| kurtosis | 11.748 | 12.078 |
| hit_rate | 0.545 | 0.549 |
| turnover_ann | 4.73 | None |

- **Gate Sharpe (excess of T-bill): 0.728**
- Deflated Sharpe: **0.985** · PBO: **0.014** · Reality Check p: **0.556**
- PSR 0.999 · Info ratio 0.304 · Beta 0.811 · Up/Down capture 0.91/0.841
- Sharpe with 2× costs: 0.833 · Walk-forward efficiency: 0.808
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.0557, 'maxdd_p05': -0.3547, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.9, '2013': 1.79, '2014': 0.91, '2015': -0.04, '2016': 0.59, '2017': 2.33, '2018': 0.05, '2019': 1.48, '2020': 1.2, '2021': 1.88, '2022': -1.39, '2023': 1.2, '2024': 0.92, '2025': 2.61, '2026': 0.0}

![monthly](charts/H006_dual_momentum_global_assets_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.13, "ann_ret": 0.1496, "bars": 3229}, "bear": {"sharpe": -0.57, "ann_ret": -0.0925, "bars": 519}, "calm": {"sharpe": 0.96, "ann_ret": 0.1114, "bars": 2055}, "stressed": {"sharpe": 0.77, "ann_ret": 0.1218, "bars": 1693}, "vix_lt_20": {"sharpe": 1.82, "ann_ret": 0.2185, "bars": 2815}, "vix_20_30": {"sharpe": -1.08, "ann_ret": -0.1705, "bars": 774}, "vix_ge_30": {"sharpe": -1.21, "ann_ret": -0.3013, "bars": 159}, "curve_inverted": {"sharpe": 1.13, "ann_ret": 0.13, "bars": 614}, "curve_normal": {"sharpe": 0.81, "ann_ret": 0.1134, "bars": 3134}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00063, "1": 0.00069, "2": 0.00015, "3": 0.00043, "4": 0.00042}, "month": {"1": 0.00115, "2": 0.00047, "3": 0.00026, "4": 0.00023, "5": 0.00015, "6": 0.00065, "7": 0.00051, "8": 0.00047, "9": 8e-05, "10": 0.00055, "11": 0.00054, "12": 0.00052}}`

## Robustness
- **delay**: `{"sharpe": 0.541, "sharpe_delayed_1bar": 0.556, "retained": 1.029}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.526, "neighbour_median": 0.532, "share_positive": 1.0, "stability": 1.01}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.503, "sharpe_median": 0.521}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.85, "cagr": 0.1126, "max_dd": -0.2768}, "vol_target_0.1": {"sharpe": 0.903, "cagr": 0.0974, "max_dd": -0.159}, "vol_target_0.15": {"sharpe": 0.895, "cagr": 0.1376, "max_dd": -0.2205}, "vol_target_0.2": {"sharpe": 0.89, "cagr": 0.1662, "max_dd": -0.2568}, "dd_brake_0.1": {"sharpe": 0.946, "cagr": 0.114, "max_dd": -0.2106}, "dd_brake_0.2": {"sharpe": 0.835, "cagr": 0.108, "max_dd": -0.2954}, "equity_ma_41": {"sharpe": 0.657, "cagr": 0.0633, "max_dd": -0.1594}, "equity_ma_125": {"sharpe": 0.644, "cagr": 0.0689, "max_dd": -0.2583}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +9.3%, Sharpe 0.541, maks. düşüş -38.6%, MC P(≤−%50) 0.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -14.4% | -12.2% |
| euro_2011 | -0.5% | -15.4% |
| gold_crash_2013 | -3.7% | -12.4% |
| covid_2020 | -8.0% | -19.2% |
| rates_2022 | -7.0% | -23.2% |
| tariff_apr_2025 | -0.8% | -5.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/6 · 0.358 · -31% / (0.1, 0.2): 5/6 · 0.388 · -31% / (0.12, 0.25): 3/6 · 0.368 · -31% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/6 · 0.579 · -26% / 0.15: 5/6 · 0.581 · -32% / 0.25: 4/6 · 0.547 · -37% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 0.051 · -47% / 60: 5/6 · 0.18 · -48% / 90: 5/6 · 0.25 · -43% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/6 · 0.513 · -41% / 0.05: 2/6 · 0.567 · -39% / 0.07: 0/6 · 0.544 · -39% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/6 · 0.561 · -40% / 0.06: 1/6 · 0.579 · -39% / 0.08: 1/6 · 0.567 · -39% |

## Walk-forward windows
- 2020-12-17 00:00:00 → 2021-06-17 00:00:00: IS 0.816 / OOS 2.21 — `dual_momentum|lookback=126,top_n=5`
- 2021-06-18 00:00:00 → 2021-12-14 00:00:00: IS 1.004 / OOS 1.353 — `dual_momentum|lookback=126,top_n=5`
- 2021-12-15 00:00:00 → 2022-06-14 00:00:00: IS 1.291 / OOS -0.511 — `dual_momentum|lookback=126,top_n=5`
- 2022-06-15 00:00:00 → 2022-12-12 00:00:00: IS 1.164 / OOS -2.12 — `dual_momentum|lookback=126,top_n=5`
- 2022-12-13 00:00:00 → 2023-06-13 00:00:00: IS 0.897 / OOS 1.415 — `dual_momentum|lookback=126,top_n=5`
- 2023-06-14 00:00:00 → 2023-12-11 00:00:00: IS 1.174 / OOS -0.089 — `dual_momentum|lookback=126,top_n=5`
- 2023-12-12 00:00:00 → 2024-06-11 00:00:00: IS 0.717 / OOS 1.497 — `dual_momentum|lookback=126,top_n=5`
- 2024-06-12 00:00:00 → 2024-12-09 00:00:00: IS 0.669 / OOS 2.023 — `dual_momentum|lookback=252,top_n=1`
- 2024-12-10 00:00:00 → 2025-06-11 00:00:00: IS 1.09 / OOS 1.762 — `dual_momentum|lookback=252,top_n=1`
- 2025-06-12 00:00:00 → 2025-12-09 00:00:00: IS 0.78 / OOS 2.876 — `dual_momentum|lookback=252,top_n=5`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.627 / OOS 0.022 — `dual_momentum|lookback=252,top_n=1`
- 2026-06-11 00:00:00 → 2026-12-04 00:00:00: IS 1.378 / OOS 0.171 — `dual_momentum|lookback=252,top_n=1`

## Best variants (full sample, reference only)
- dual_momentum|lookback=126,top_n=5: Sharpe 0.93
- dual_momentum|lookback=252,top_n=5: Sharpe 0.704
- dual_momentum|lookback=126,top_n=3: Sharpe 0.616
- dual_momentum|lookback=252,top_n=3: Sharpe 0.532
- dual_momentum|lookback=252,top_n=1: Sharpe 0.526
- dual_momentum|lookback=126,top_n=1: Sharpe 0.305

## Current targets / signals
```json
{
 "DBC": 1.0
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).