# H022 — macd_cross on global_assets [1d]  ❌ REJECT

- Kind: rule · Source: Appel MACD
- For system: `macro-model`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 10 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 95 (failed: 0)
- Final variant: `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only`

## Verdict reasons
- DSR 0.20302147391106468 < 0.9 (luck not excluded after 95 trials)
- OOS Sharpe (excess of T-bill) -0.3173190714315787 < 0.5
- bootstrap P(SR>0) 0.551 < 0.85
- only 53% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H022_macd_cross_global_assets_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | 0.0013 | 0.0803 |
| vol | 0.0452 | 0.1118 |
| sharpe | 0.052 | 0.7472986164791642 |
| sharpe_excess_rf | -0.317 | None |
| sortino | -0.433 | 1.045 |
| max_dd | -0.1197 | -0.2308 |
| max_dd_bars | 1706 | 630 |
| calmar | 0.011 | 0.348 |
| ulcer | 0.0579 | 0.0555 |
| var95 | -0.0043 | -0.0104 |
| cvar95 | -0.0073 | -0.0164 |
| omega | 1.012 | 1.146 |
| tail_ratio | 0.957 | 1.017 |
| skew | -0.427 | -0.619 |
| kurtosis | 14.95 | 11.99 |
| hit_rate | 0.404 | 0.549 |
| turnover_ann | 19.04 | None |

- **Gate Sharpe (excess of T-bill): -0.3173190714315787**
- Deflated Sharpe: **0.20302147391106468** · PBO: **0.7770527460576401** · Reality Check p: **1.0**
- PSR 0.58 · Info ratio -0.812 · Beta 0.181 · Up/Down capture 0.221/0.249
- Sharpe with 2× costs: -0.15865238430052894 · Walk-forward efficiency: 0.05
- Bootstrap: {'p_sharpe_pos': 0.551, 'cagr_p05': -0.0172, 'maxdd_p05': -0.2991, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.74, '2013': 0.24, '2014': -1.12, '2015': -1.07, '2016': 0.61, '2017': 0.77, '2018': -0.78, '2019': 1.21, '2020': 0.85, '2021': 0.72, '2022': -1.39, '2023': -0.3, '2024': 1.39, '2025': -0.35, '2026': 0.22}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H022_macd_cross_global_assets_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.3, "ann_ret": 0.0131, "bars": 3229}, "bear": {"sharpe": -1.13, "ann_ret": -0.0631, "bars": 529}, "calm": {"sharpe": -0.54, "ann_ret": -0.0188, "bars": 2055}, "stressed": {"sharpe": 0.5, "ann_ret": 0.0279, "bars": 1703}, "vix_lt_20": {"sharpe": 0.8, "ann_ret": 0.0341, "bars": 2816}, "vix_20_30": {"sharpe": -1.65, "ann_ret": -0.0827, "bars": 783}, "vix_ge_30": {"sharpe": -2.39, "ann_ret": -0.1407, "bars": 159}, "curve_inverted": {"sharpe": 0.55, "ann_ret": 0.0258, "bars": 614}, "curve_normal": {"sharpe": -0.05, "ann_ret": -0.0022, "bars": 3144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -8e-05, "1": -3e-05, "2": 7e-05, "3": -2e-05, "4": 0.00011}, "month": {"1": 7e-05, "2": 7e-05, "3": -8e-05, "4": 0.00017, "5": 0.00015, "6": -0.00028, "7": 0.00011, "8": 9e-05, "9": -8e-05, "10": -4e-05, "11": 0.0002, "12": -0.00027}}`

## Trades (OOS)
`{"n_trades": 1020, "trades_per_year": 68.3, "win_rate": 0.41, "avg_trade": 0.0022, "median_trade": -0.0033, "avg_win": 0.0277, "avg_loss": -0.0155, "profit_factor": 1.239, "payoff": 1.784, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.079, "max_consec_losses": 20, "avg_bars": 9.0, "avg_bars_win": 13.9, "avg_bars_loss": 5.6, "avg_mfe": 0.0243, "avg_mae": -0.0138, "edge_ratio": 1.768, "exit_reasons": {"signal": 1020}, "long_short": {"1": {"count": 1020, "mean": 0.0022}}}`

## Robustness
- **delay**: `{"sharpe": 0.253, "sharpe_delayed_1bar": 0.316, "retained": 1.251}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.252, "neighbour_median": 0.282, "share_positive": 1.0, "stability": 1.12}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.214, "sharpe_median": 0.243}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.0609, "random_median_ann": 0.065, "random_p95_ann": 0.1046, "trades_actual": 1548, "p_value": 0.76}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0747, "maxdd_p95": -0.1155, "final_p05": 0.5887, "final_median": 0.5887, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.4725, "terminal_median": -0.1836, "maxdd_p05": -0.4991, "probability_drawdown_below_50pct": 0.05, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2012-01-10 00:00:00", "to": "2015-10-05 00:00:00", "n": 940, "block_return": -0.06900989528434477, "remaining_return": 0.09562387827441797}, {"from": "2015-10-06 00:00:00", "to": "2019-07-01 00:00:00", "n": 940, "block_return": 0.015143044657704649, "remaining_return": 0.004799268961755825}, {"from": "2019-07-02 00:00:00", "to": "2023-03-23 00:00:00", "n": 939, "block_return": 0.015972073226160947, "remaining_return": 0.003979357350516225}, {"from": "2023-03-24 00:00:00", "to": "2026-12-18 00:00:00", "n": 939, "block_return": 0.06231294846303326, "remaining_return": -0.03981685374404761}], "positive_remaining": 3, "worst_remaining_return": -0.03981685374404761, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1553, "mean": -0.0006, "hit": 0.507, "t": -2.01, "per_bar": -0.00056}, "2": {"n": 1548, "mean": 0.0002, "hit": 0.523, "t": 0.45, "per_bar": 0.00011}, "3": {"n": 1548, "mean": 0.0001, "hit": 0.548, "t": 0.21, "per_bar": 4e-05}, "5": {"n": 1547, "mean": 0.0001, "hit": 0.531, "t": 0.15, "per_bar": 2e-05}, "10": {"n": 1547, "mean": 0.0018, "hit": 0.536, "t": 1.67, "per_bar": 0.00018}, "15": {"n": 1546, "mean": 0.0021, "hit": 0.554, "t": 1.6, "per_bar": 0.00014}, "20": {"n": 1540, "mean": 0.0046, "hit": 0.568, "t": 3.11, "per_bar": 0.00023}, "40": {"n": 1529, "mean": 0.0115, "hit": 0.576, "t": 5.58, "per_bar": 0.00029}, "60": {"n": 1518, "mean": 0.0147, "hit": 0.599, "t": 5.76, "per_bar": 0.00025}, "best_holding_bars": 60}`
![hold](charts/H022_macd_cross_global_assets_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 1553, "mean": 0.01, "hit": 0.5634, "per_bar": 0.0003, "t": 4.8802}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1553, "mean": 0.0098, "hit": 0.5634, "per_bar": 0.0002, "t": 4.8666}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1553, "mean": 0.0092, "hit": 0.5647, "per_bar": 0.0002, "t": 4.7173}, {"stop": 0.03, "target": NaN, "max_hold": 40, "n": 1553, "mean": 0.0065, "hit": 0.378, "per_bar": 0.0003, "t": 4.5108}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 1553, "mean": 0.0083, "hit": 0.5705, "per_bar": 0.0002, "t": 4.4711}]`
![exit](charts/H022_macd_cross_global_assets_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.052, "cagr": 0.0013, "max_dd": -0.1197}, "vol_target_0.1": {"sharpe": 0.028, "cagr": -0.0009, "max_dd": -0.1915}, "vol_target_0.15": {"sharpe": 0.04, "cagr": -0.0004, "max_dd": -0.2158}, "vol_target_0.2": {"sharpe": 0.047, "cagr": 0.0002, "max_dd": -0.228}, "dd_brake_0.1": {"sharpe": 0.035, "cagr": 0.0006, "max_dd": -0.1107}, "dd_brake_0.2": {"sharpe": 0.052, "cagr": 0.0013, "max_dd": -0.1197}, "equity_ma_41": {"sharpe": 0.025, "cagr": 0.0003, "max_dd": -0.0759}, "equity_ma_125": {"sharpe": -0.013, "cagr": -0.0009, "max_dd": -0.0745}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +1.6%, Sharpe 0.253, maks. düşüş -26.7%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -20.3% | -23.2% |
| euro_2011 | -7.9% | -8.7% |
| gold_crash_2013 | -2.3% | -3.7% |
| covid_2020 | -1.5% | -1.7% |
| rates_2022 | -7.2% | -10.3% |
| tariff_apr_2025 | -1.9% | -2.1% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.193 · -17% / (0.1, 0.2): 4/6 · 0.162 · -21% / (0.12, 0.25): 2/6 · 0.099 · -27% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/6 · 0.339 · -18% / 0.15: 2/6 · 0.298 · -22% / 0.25: 1/6 · 0.255 · -25% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · -0.15 · -23% / 60: 6/6 · -0.041 · -18% / 90: 6/6 · -0.023 · -14% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.226 · -27% / 0.05: 0/6 · 0.224 · -28% / 0.07: 0/6 · 0.253 · -27% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.179 · -30% / 0.06: 0/6 · 0.194 · -30% / 0.08: 0/6 · 0.217 · -28% |

## Walk-forward windows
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
- 2026-06-11 00:00:00 → 2026-12-08 00:00:00: IS 1.385 / OOS -0.81 — `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only`
- 2026-12-09 00:00:00 → 2026-12-18 00:00:00: IS 0.991 / OOS -2.721 — `macd_cross|cfg=(5, 35, 5),zero_filter=True|f=none|x=signal_only`

## Best variants (full sample, reference only)
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only: Sharpe 0.673
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 0.629
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 0.628
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=vol0.2: Sharpe 0.619
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.618
- macd_cross|cfg=(12, 26, 9),zero_filter=True|f=trend_sma200|x=signal_only|size=vol0.1: Sharpe 0.59
- macd_cross|cfg=(5, 35, 5),zero_filter=True|f=trend_sma200|x=signal_only|size=vol0.2: Sharpe 0.585
- macd_cross|cfg=(5, 35, 5),zero_filter=True|f=trend_sma200|x=signal_only: Sharpe 0.562
- macd_cross|cfg=(5, 35, 5),zero_filter=True|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.561
- macd_cross|cfg=(8, 21, 5),zero_filter=True|f=trend_sma200|x=signal_only: Sharpe 0.56

## Current targets / signals
```json
{
 "positions": {
  "SPY": 0.1,
  "QQQ": 0.1,
  "EEM": 0.1,
  "GLD": 0.1,
  "DBC": 0.1
 },
 "entry_long_next_open": [
  "IWM"
 ],
 "exit_long_next_open": [
  "GLD"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).