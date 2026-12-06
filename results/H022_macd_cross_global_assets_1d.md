# H022 — macd_cross on global_assets [1d]  ❌ REJECT

- Kind: rule · Source: Appel MACD
- For system: `macro-model`
- Data: 2008-01-02 00:00:00 → 2026-12-04 00:00:00 · 10 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 95 (failed: 0)
- Final variant: `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only`

## Verdict reasons
- DSR 0.123 < 0.9 (luck not excluded after 95 trials)
- OOS Sharpe (excess of T-bill) -0.296 < 0.5
- bootstrap P(SR>0) 0.597 < 0.85
- only 53% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H022_macd_cross_global_assets_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0023 | 0.0812 |
| vol | 0.045 | 0.1116 |
| sharpe | 0.074 | 0.756 |
| sharpe_excess_rf | -0.296 | None |
| sortino | -0.405 | 1.058 |
| max_dd | -0.1197 | -0.2308 |
| max_dd_bars | 1706 | 630 |
| calmar | 0.019 | 0.352 |
| ulcer | 0.058 | 0.0554 |
| var95 | -0.0042 | -0.0104 |
| cvar95 | -0.0072 | -0.0163 |
| omega | 1.017 | 1.147 |
| tail_ratio | 0.957 | 1.018 |
| skew | -0.392 | -0.619 |
| kurtosis | 15.06 | 12.078 |
| hit_rate | 0.404 | 0.549 |
| turnover_ann | 18.99 | None |

- **Gate Sharpe (excess of T-bill): -0.296**
- Deflated Sharpe: **0.123** · PBO: **0.724** · Reality Check p: **1.0**
- PSR 0.612 · Info ratio -0.81 · Beta 0.18 · Up/Down capture 0.221/0.248
- Sharpe with 2× costs: -0.137 · Walk-forward efficiency: 0.071
- Bootstrap: {'p_sharpe_pos': 0.597, 'cagr_p05': -0.015, 'maxdd_p05': -0.2858, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.74, '2013': 0.24, '2014': -1.12, '2015': -1.07, '2016': 0.61, '2017': 0.77, '2018': -0.78, '2019': 1.21, '2020': 0.85, '2021': 0.72, '2022': -1.39, '2023': -0.3, '2024': 1.39, '2025': -0.35, '2026': 0.54}

![monthly](charts/H022_macd_cross_global_assets_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.3, "ann_ret": 0.0131, "bars": 3229}, "bear": {"sharpe": -1.05, "ann_ret": -0.0574, "bars": 519}, "calm": {"sharpe": -0.54, "ann_ret": -0.0188, "bars": 2055}, "stressed": {"sharpe": 0.55, "ann_ret": 0.0302, "bars": 1693}, "vix_lt_20": {"sharpe": 0.79, "ann_ret": 0.0337, "bars": 2815}, "vix_20_30": {"sharpe": -1.57, "ann_ret": -0.0775, "bars": 774}, "vix_ge_30": {"sharpe": -2.39, "ann_ret": -0.1407, "bars": 159}, "curve_inverted": {"sharpe": 0.55, "ann_ret": 0.0258, "bars": 614}, "curve_normal": {"sharpe": -0.02, "ann_ret": -0.0011, "bars": 3134}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -7e-05, "1": -4e-05, "2": 7e-05, "3": -0.0, "4": 0.0001}, "month": {"1": 7e-05, "2": 7e-05, "3": -8e-05, "4": 0.00017, "5": 0.00015, "6": -0.00028, "7": 0.00011, "8": 9e-05, "9": -8e-05, "10": -4e-05, "11": 0.0002, "12": -0.00023}}`

## Trades (OOS)
`{"n_trades": 1012, "trades_per_year": 68.0, "win_rate": 0.412, "avg_trade": 0.0023, "median_trade": -0.0032, "avg_win": 0.0277, "avg_loss": -0.0154, "profit_factor": 1.257, "payoff": 1.793, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.084, "max_consec_losses": 20, "avg_bars": 9.0, "avg_bars_win": 13.9, "avg_bars_loss": 5.5, "avg_mfe": 0.0243, "avg_mae": -0.0137, "edge_ratio": 1.777, "exit_reasons": {"signal": 1012}, "long_short": {"1": {"count": 1012, "mean": 0.0023}}}`

## Robustness
- **delay**: `{"sharpe": 0.264, "sharpe_delayed_1bar": 0.333, "retained": 1.26}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.263, "neighbour_median": 0.298, "share_positive": 1.0, "stability": 1.132}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.213, "sharpe_median": 0.243}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.0635, "random_median_ann": 0.0753, "random_p95_ann": 0.0993, "trades_actual": 1540, "p_value": 0.8}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.075, "maxdd_p95": -0.1143, "final_p05": 0.6093, "final_median": 0.6093, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.477, "terminal_median": -0.1666, "maxdd_p05": -0.5015, "probability_drawdown_below_50pct": 0.052, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1547, "mean": -0.0006, "hit": 0.506, "t": -2.14, "per_bar": -0.00059}, "2": {"n": 1547, "mean": 0.0002, "hit": 0.524, "t": 0.43, "per_bar": 0.00011}, "3": {"n": 1547, "mean": 0.0001, "hit": 0.548, "t": 0.21, "per_bar": 4e-05}, "5": {"n": 1546, "mean": 0.0001, "hit": 0.53, "t": 0.12, "per_bar": 2e-05}, "10": {"n": 1540, "mean": 0.0019, "hit": 0.538, "t": 1.77, "per_bar": 0.00019}, "15": {"n": 1540, "mean": 0.0022, "hit": 0.555, "t": 1.63, "per_bar": 0.00015}, "20": {"n": 1535, "mean": 0.0048, "hit": 0.57, "t": 3.21, "per_bar": 0.00024}, "40": {"n": 1524, "mean": 0.0117, "hit": 0.577, "t": 5.66, "per_bar": 0.00029}, "60": {"n": 1510, "mean": 0.0151, "hit": 0.6, "t": 5.9, "per_bar": 0.00025}, "best_holding_bars": 60}`
![hold](charts/H022_macd_cross_global_assets_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 1547, "mean": 0.0102, "hit": 0.5637, "per_bar": 0.0003, "t": 4.9871}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1547, "mean": 0.01, "hit": 0.5637, "per_bar": 0.0003, "t": 4.9693}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1547, "mean": 0.0095, "hit": 0.565, "per_bar": 0.0002, "t": 4.829}, {"stop": 0.03, "target": NaN, "max_hold": 40, "n": 1547, "mean": 0.0066, "hit": 0.3782, "per_bar": 0.0003, "t": 4.5973}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 1547, "mean": 0.0085, "hit": 0.5708, "per_bar": 0.0002, "t": 4.5888}]`
![exit](charts/H022_macd_cross_global_assets_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.074, "cagr": 0.0023, "max_dd": -0.1197}, "vol_target_0.1": {"sharpe": 0.049, "cagr": 0.0007, "max_dd": -0.1915}, "vol_target_0.15": {"sharpe": 0.062, "cagr": 0.0016, "max_dd": -0.2158}, "vol_target_0.2": {"sharpe": 0.069, "cagr": 0.0021, "max_dd": -0.228}, "dd_brake_0.1": {"sharpe": 0.057, "cagr": 0.0015, "max_dd": -0.1107}, "dd_brake_0.2": {"sharpe": 0.074, "cagr": 0.0023, "max_dd": -0.1197}, "equity_ma_41": {"sharpe": 0.025, "cagr": 0.0003, "max_dd": -0.0759}, "equity_ma_125": {"sharpe": -0.013, "cagr": -0.0009, "max_dd": -0.0745}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +1.7%, Sharpe 0.264, maks. düşüş -26.7%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -20.3% | -22.4% |
| euro_2011 | -7.9% | -8.7% |
| gold_crash_2013 | -2.3% | -3.7% |
| covid_2020 | -1.5% | -1.7% |
| rates_2022 | -7.2% | -10.3% |
| tariff_apr_2025 | -1.9% | -2.1% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.21 · -17% / (0.1, 0.2): 4/6 · 0.178 · -21% / (0.12, 0.25): 2/6 · 0.113 · -27% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/6 · 0.354 · -18% / 0.15: 2/6 · 0.311 · -22% / 0.25: 1/6 · 0.267 · -25% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · -0.15 · -23% / 60: 6/6 · -0.041 · -18% / 90: 6/6 · -0.023 · -14% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.237 · -27% / 0.05: 0/6 · 0.236 · -28% / 0.07: 0/6 · 0.264 · -27% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.19 · -30% / 0.06: 0/6 · 0.205 · -30% / 0.08: 0/6 · 0.228 · -28% |

## Walk-forward windows
- 2020-12-17 00:00:00 → 2021-06-17 00:00:00: IS 1.119 / OOS 0.501 — `macd_cross|cfg=(5, 35, 5),zero_filter=False|f=none|x=signal_only|size=vol0.2`
- 2021-06-18 00:00:00 → 2021-12-14 00:00:00: IS 1.209 / OOS 0.525 — `macd_cross|cfg=(5, 35, 5),zero_filter=False|f=none|x=signal_only|size=vol0.2`
- 2021-12-15 00:00:00 → 2022-06-14 00:00:00: IS 1.531 / OOS -1.956 — `macd_cross|cfg=(19, 39, 9),zero_filter=True|f=none|x=signal_only|size=vol0.2`
- 2022-06-15 00:00:00 → 2022-12-12 00:00:00: IS 1.361 / OOS 0.348 — `macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only`
- 2022-12-13 00:00:00 → 2023-06-13 00:00:00: IS 1.243 / OOS 2.631 — `macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only`
- 2023-06-14 00:00:00 → 2023-12-11 00:00:00: IS 1.359 / OOS -1.865 — `macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only`
- 2023-12-12 00:00:00 → 2024-06-11 00:00:00: IS 0.896 / OOS 1.842 — `macd_cross|cfg=(8, 21, 5),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2024-06-12 00:00:00 → 2024-12-09 00:00:00: IS 0.91 / OOS 1.349 — `macd_cross|cfg=(8, 21, 5),zero_filter=True|f=trend_sma200|x=signal_only|size=vol0.2`
- 2024-12-10 00:00:00 → 2025-06-11 00:00:00: IS 0.96 / OOS -1.531 — `macd_cross|cfg=(8, 21, 5),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2025-06-12 00:00:00 → 2025-12-09 00:00:00: IS 1.033 / OOS 1.094 — `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only|size=atr_risk0.02`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 1.407 / OOS 1.562 — `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only`
- 2026-06-11 00:00:00 → 2026-12-04 00:00:00: IS 1.385 / OOS -0.598 — `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only`

## Best variants (full sample, reference only)
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only: Sharpe 0.692
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 0.65
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 0.65
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=vol0.2: Sharpe 0.635
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.635
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=vol0.1: Sharpe 0.606
- macd_cross|cfg=(5, 35, 5),zero_filter=True|f=trend_sma200|x=signal_only|size=vol0.2: Sharpe 0.586
- macd_cross|cfg=(5, 35, 5),zero_filter=True|f=trend_sma200|x=signal_only: Sharpe 0.563
- macd_cross|cfg=(5, 35, 5),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.561
- macd_cross|cfg=(8, 21, 5),zero_filter=True|f=trend_sma200|x=signal_only: Sharpe 0.561

## Current targets / signals
```json
{
 "positions": {
  "SPY": 0.1,
  "QQQ": 0.1,
  "IWM": 0.1,
  "EFA": 0.1,
  "EEM": 0.1,
  "GLD": 0.1,
  "DBC": 0.1
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).