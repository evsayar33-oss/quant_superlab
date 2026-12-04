# H022 — macd_cross on global_assets [1d]  ❌ REJECT

- Kind: rule · Source: Appel MACD
- For system: `macro-model`
- Data: 2008-01-02 00:00:00 → 2026-12-01 00:00:00 · 10 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 95 (failed: 0)
- Final variant: `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only`

## Verdict reasons
- DSR 0.138 < 0.9 (luck not excluded after 95 trials)
- OOS Sharpe (excess of T-bill) -0.276 < 0.5
- bootstrap P(SR>0) 0.619 < 0.85
- only 53% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H022_macd_cross_global_assets_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0032 | 0.0812 |
| vol | 0.0448 | 0.1116 |
| sharpe | 0.095 | 0.755 |
| sharpe_excess_rf | -0.276 | None |
| sortino | -0.379 | 1.057 |
| max_dd | -0.1238 | -0.2308 |
| max_dd_bars | 1706 | 630 |
| calmar | 0.026 | 0.352 |
| ulcer | 0.0584 | 0.0554 |
| var95 | -0.0042 | -0.0104 |
| cvar95 | -0.0071 | -0.0163 |
| omega | 1.022 | 1.147 |
| tail_ratio | 0.976 | 1.018 |
| skew | -0.385 | -0.619 |
| kurtosis | 15.305 | 12.076 |
| hit_rate | 0.403 | 0.549 |
| turnover_ann | 19.1 | None |

- **Gate Sharpe (excess of T-bill): -0.276**
- Deflated Sharpe: **0.138** · PBO: **0.705** · Reality Check p: **1.0**
- PSR 0.642 · Info ratio -0.8 · Beta 0.179 · Up/Down capture 0.22/0.245
- Sharpe with 2× costs: -0.119 · Walk-forward efficiency: 0.092
- Bootstrap: {'p_sharpe_pos': 0.619, 'cagr_p05': -0.0148, 'maxdd_p05': -0.2848, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.76, '2013': 0.25, '2014': -1.2, '2015': -1.2, '2016': 0.61, '2017': 0.8, '2018': -0.78, '2019': 1.3, '2020': 0.86, '2021': 0.83, '2022': -1.42, '2023': -0.3, '2024': 1.31, '2025': -0.1, '2026': 0.58}

![monthly](charts/H022_macd_cross_global_assets_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.32, "ann_ret": 0.0138, "bars": 3228}, "bear": {"sharpe": -1.01, "ann_ret": -0.0552, "bars": 518}, "calm": {"sharpe": -0.55, "ann_ret": -0.0192, "bars": 2055}, "stressed": {"sharpe": 0.6, "ann_ret": 0.0328, "bars": 1691}, "vix_lt_20": {"sharpe": 0.8, "ann_ret": 0.034, "bars": 2813}, "vix_20_30": {"sharpe": -1.5, "ann_ret": -0.0737, "bars": 774}, "vix_ge_30": {"sharpe": -2.42, "ann_ret": -0.1428, "bars": 159}, "curve_inverted": {"sharpe": 0.57, "ann_ret": 0.0266, "bars": 614}, "curve_normal": {"sharpe": -0.0, "ann_ret": -0.0001, "bars": 3132}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -7e-05, "1": -4e-05, "2": 6e-05, "3": -1e-05, "4": 0.00013}, "month": {"1": 8e-05, "2": 0.0001, "3": -8e-05, "4": 0.00016, "5": 0.00016, "6": -0.00027, "7": 0.00011, "8": 9e-05, "9": -8e-05, "10": -4e-05, "11": 0.0002, "12": -0.00022}}`

## Trades (OOS)
`{"n_trades": 1011, "trades_per_year": 67.9, "win_rate": 0.415, "avg_trade": 0.0027, "median_trade": -0.0031, "avg_win": 0.0276, "avg_loss": -0.0151, "profit_factor": 1.302, "payoff": 1.832, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.096, "max_consec_losses": 20, "avg_bars": 8.9, "avg_bars_win": 13.8, "avg_bars_loss": 5.4, "avg_mfe": 0.0243, "avg_mae": -0.0134, "edge_ratio": 1.81, "exit_reasons": {"signal": 1011}, "long_short": {"1": {"count": 1011, "mean": 0.0027}}}`

## Robustness
- **delay**: `{"sharpe": 0.265, "sharpe_delayed_1bar": 0.334, "retained": 1.262}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.264, "neighbour_median": 0.299, "share_positive": 1.0, "stability": 1.132}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.19, "sharpe_median": 0.253}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.0638, "random_median_ann": 0.0706, "random_p95_ann": 0.0934, "trades_actual": 1540, "p_value": 0.76}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.075, "maxdd_p95": -0.1143, "final_p05": 0.6093, "final_median": 0.6093, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.4518, "terminal_median": -0.1629, "maxdd_p05": -0.4793, "probability_drawdown_below_50pct": 0.031, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1547, "mean": -0.0006, "hit": 0.505, "t": -2.14, "per_bar": -0.00059}, "2": {"n": 1546, "mean": 0.0002, "hit": 0.523, "t": 0.42, "per_bar": 0.00011}, "3": {"n": 1541, "mean": 0.0001, "hit": 0.546, "t": 0.1, "per_bar": 2e-05}, "5": {"n": 1540, "mean": 0.0001, "hit": 0.531, "t": 0.1, "per_bar": 2e-05}, "10": {"n": 1540, "mean": 0.0019, "hit": 0.538, "t": 1.77, "per_bar": 0.00019}, "15": {"n": 1538, "mean": 0.0022, "hit": 0.557, "t": 1.64, "per_bar": 0.00015}, "20": {"n": 1533, "mean": 0.0048, "hit": 0.57, "t": 3.26, "per_bar": 0.00024}, "40": {"n": 1519, "mean": 0.0116, "hit": 0.576, "t": 5.61, "per_bar": 0.00029}, "60": {"n": 1509, "mean": 0.0151, "hit": 0.6, "t": 5.9, "per_bar": 0.00025}, "best_holding_bars": 60}`
![hold](charts/H022_macd_cross_global_assets_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 1547, "mean": 0.0102, "hit": 0.565, "per_bar": 0.0003, "t": 4.9642}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1547, "mean": 0.01, "hit": 0.565, "per_bar": 0.0003, "t": 4.946}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1547, "mean": 0.0094, "hit": 0.5663, "per_bar": 0.0002, "t": 4.8049}, {"stop": 0.03, "target": NaN, "max_hold": 40, "n": 1547, "mean": 0.0066, "hit": 0.3794, "per_bar": 0.0003, "t": 4.5903}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 1547, "mean": 0.0085, "hit": 0.5721, "per_bar": 0.0002, "t": 4.5634}]`
![exit](charts/H022_macd_cross_global_assets_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.095, "cagr": 0.0032, "max_dd": -0.1238}, "vol_target_0.1": {"sharpe": 0.066, "cagr": 0.0021, "max_dd": -0.1926}, "vol_target_0.15": {"sharpe": 0.084, "cagr": 0.0035, "max_dd": -0.2207}, "vol_target_0.2": {"sharpe": 0.09, "cagr": 0.004, "max_dd": -0.2352}, "dd_brake_0.1": {"sharpe": 0.061, "cagr": 0.0017, "max_dd": -0.1158}, "dd_brake_0.2": {"sharpe": 0.095, "cagr": 0.0032, "max_dd": -0.1238}, "equity_ma_41": {"sharpe": 0.029, "cagr": 0.0004, "max_dd": -0.0703}, "equity_ma_125": {"sharpe": -0.13, "cagr": -0.0045, "max_dd": -0.0978}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +1.7%, Sharpe 0.265, maks. düşüş -26.7%, MC P(≤−%50) 0.0%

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
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.212 · -17% / (0.1, 0.2): 4/6 · 0.179 · -21% / (0.12, 0.25): 2/6 · 0.114 · -27% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/6 · 0.355 · -18% / 0.15: 2/6 · 0.312 · -22% / 0.25: 1/6 · 0.268 · -25% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · -0.146 · -23% / 60: 6/6 · -0.041 · -18% / 90: 6/6 · -0.023 · -14% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.238 · -27% / 0.05: 0/6 · 0.237 · -28% / 0.07: 0/6 · 0.265 · -27% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.191 · -30% / 0.06: 0/6 · 0.206 · -30% / 0.08: 0/6 · 0.229 · -28% |

## Walk-forward windows
- 2020-12-16 00:00:00 → 2021-06-16 00:00:00: IS 1.119 / OOS 0.472 — `macd_cross|cfg=(5, 35, 5),zero_filter=False|f=none|x=signal_only|size=vol0.2`
- 2021-06-17 00:00:00 → 2021-12-13 00:00:00: IS 1.204 / OOS 0.811 — `macd_cross|cfg=(5, 35, 5),zero_filter=False|f=none|x=signal_only|size=vol0.2`
- 2021-12-14 00:00:00 → 2022-06-13 00:00:00: IS 1.536 / OOS -1.981 — `macd_cross|cfg=(19, 39, 9),zero_filter=True|f=none|x=signal_only|size=vol0.2`
- 2022-06-14 00:00:00 → 2022-12-09 00:00:00: IS 1.374 / OOS 0.176 — `macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only`
- 2022-12-12 00:00:00 → 2023-06-12 00:00:00: IS 1.244 / OOS 2.37 — `macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only`
- 2023-06-13 00:00:00 → 2023-12-08 00:00:00: IS 1.331 / OOS -1.688 — `macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only`
- 2023-12-11 00:00:00 → 2024-06-10 00:00:00: IS 0.897 / OOS 1.842 — `macd_cross|cfg=(8, 21, 5),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2024-06-11 00:00:00 → 2024-12-06 00:00:00: IS 0.911 / OOS 1.186 — `macd_cross|cfg=(8, 21, 5),zero_filter=True|f=trend_sma200|x=signal_only|size=vol0.2`
- 2024-12-09 00:00:00 → 2025-06-10 00:00:00: IS 0.916 / OOS -1.175 — `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2025-06-11 00:00:00 → 2025-12-08 00:00:00: IS 1.031 / OOS 1.106 — `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only|size=atr_risk0.02`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 1.408 / OOS 1.558 — `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only`
- 2026-06-10 00:00:00 → 2026-12-01 00:00:00: IS 1.386 / OOS -0.579 — `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only`

## Best variants (full sample, reference only)
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only: Sharpe 0.698
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 0.658
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 0.658
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=vol0.2: Sharpe 0.641
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.641
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=vol0.1: Sharpe 0.612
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
 "exit_long_next_open": [
  "TLT",
  "IEF"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).