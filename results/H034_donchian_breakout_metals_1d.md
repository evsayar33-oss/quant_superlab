# H034 — donchian_breakout on metals [1d]  ❌ REJECT

- Kind: rule · Source: Turtle / Donchian
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 5 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 114 (failed: 0)
- Final variant: `donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.02`

## Verdict reasons
- DSR 0.06102577338811578 < 0.9 (luck not excluded after 114 trials)
- OOS Sharpe (excess of T-bill) -0.3811816410579169 < 0.5
- OOS MaxDD -0.4505 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.169 < 0.85
- only 27% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H034_donchian_breakout_metals_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | -0.0276 | 0.0448 |
| vol | 0.1032 | 0.2219 |
| sharpe | -0.219 | 0.3093005763134886 |
| sharpe_excess_rf | -0.381 | None |
| sortino | -0.508 | 0.426 |
| max_dd | -0.4505 | -0.4721 |
| max_dd_bars | 3585 | 2108 |
| calmar | -0.061 | 0.095 |
| ulcer | 0.3002 | 0.223 |
| var95 | -0.0099 | -0.0213 |
| cvar95 | -0.0169 | -0.0328 |
| omega | 0.951 | 1.057 |
| tail_ratio | 0.893 | 1.023 |
| skew | -0.971 | -0.678 |
| kurtosis | 22.611 | 8.502 |
| hit_rate | 0.408 | 0.527 |
| turnover_ann | 8.9 | None |

- **Gate Sharpe (excess of T-bill): -0.3811816410579169**
- Deflated Sharpe: **0.06102577338811578** · PBO: **0.8646003262642741** · Reality Check p: **0.9960079840319361**
- PSR 0.197 · Info ratio -0.389 · Beta 0.05 · Up/Down capture 0.048/0.07
- Sharpe with 2× costs: -0.27956543133036177 · Walk-forward efficiency: -0.955
- Bootstrap: {'p_sharpe_pos': 0.169, 'cagr_p05': -0.0645, 'maxdd_p05': -0.6802, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.51, '2013': -0.32, '2014': -0.79, '2015': -0.25, '2016': -0.09, '2017': -1.27, '2018': -0.28, '2019': 0.47, '2020': -0.44, '2021': -0.47, '2022': -0.62, '2023': -1.09, '2024': 0.26, '2025': 0.63, '2026': 0.24}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H034_donchian_breakout_metals_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.25, "ann_ret": -0.0259, "bars": 2225}, "bear": {"sharpe": -0.18, "ann_ret": -0.0179, "bars": 1533}, "calm": {"sharpe": 0.55, "ann_ret": 0.047, "bars": 1973}, "stressed": {"sharpe": -0.83, "ann_ret": -0.0996, "bars": 1785}, "vix_lt_20": {"sharpe": 0.07, "ann_ret": 0.0066, "bars": 2816}, "vix_20_30": {"sharpe": -0.88, "ann_ret": -0.085, "bars": 783}, "vix_ge_30": {"sharpe": -1.0, "ann_ret": -0.2339, "bars": 159}, "curve_inverted": {"sharpe": -0.05, "ann_ret": -0.0045, "bars": 615}, "curve_normal": {"sharpe": -0.25, "ann_ret": -0.0262, "bars": 3143}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -9e-05, "1": -0.00017, "2": 0.00046, "3": -0.00018, "4": -0.00048}, "month": {"1": -0.0003, "2": 0.00033, "3": -0.00069, "4": -0.00038, "5": -1e-05, "6": -0.00017, "7": 0.00051, "8": 0.00036, "9": -9e-05, "10": -0.00041, "11": -5e-05, "12": -0.00017}}`

## Trades (OOS)
`{"n_trades": 307, "trades_per_year": 20.6, "win_rate": 0.287, "avg_trade": -0.0163, "median_trade": -0.0227, "avg_win": 0.0566, "avg_loss": -0.0456, "profit_factor": 0.498, "payoff": 1.24, "expectancy_r": null, "sqn": null, "kelly_fraction": -0.288, "max_consec_losses": 16, "avg_bars": 20.9, "avg_bars_win": 34.8, "avg_bars_loss": 15.4, "avg_mfe": 0.058, "avg_mae": -0.0379, "edge_ratio": 1.531, "exit_reasons": {"signal": 307}, "long_short": {"-1": {"count": 123, "mean": -0.0232}, "1": {"count": 184, "mean": -0.0118}}}`

## Robustness
- **delay**: `{"sharpe": -0.003, "sharpe_delayed_1bar": -0.019, "retained": null}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": -0.003, "neighbour_median": -0.139, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.052, "sharpe_median": -0.009}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.0006, "random_median_ann": 0.0119, "random_p95_ann": 0.058, "trades_actual": 419, "p_value": 0.6}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.4459, "maxdd_p95": -0.5775, "final_p05": -0.1517, "final_median": -0.1517, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.7162, "terminal_median": -0.4785, "maxdd_p05": -0.7545, "probability_drawdown_below_50pct": 0.676, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2012-01-10 00:00:00", "to": "2015-10-05 00:00:00", "n": 940, "block_return": -0.2014880787725604, "remaining_return": -0.17552772657925259}, {"from": "2015-10-06 00:00:00", "to": "2019-07-05 00:00:00", "n": 940, "block_return": -0.08551737778832355, "remaining_return": -0.2800837073800987}, {"from": "2019-07-08 00:00:00", "to": "2023-03-28 00:00:00", "n": 939, "block_return": -0.14536126524330745, "remaining_return": -0.22967341371979577}, {"from": "2023-03-29 00:00:00", "to": "2026-12-18 00:00:00", "n": 939, "block_return": 0.05491635530744495, "remaining_return": -0.37592119438124927}], "positive_remaining": 0, "worst_remaining_return": -0.37592119438124927, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1707, "mean": -0.0005, "hit": 0.338, "t": -1.5, "per_bar": -0.00048}, "2": {"n": 1707, "mean": 0.0003, "hit": 0.518, "t": 0.47, "per_bar": 0.00013}, "3": {"n": 1707, "mean": 0.0005, "hit": 0.516, "t": 0.64, "per_bar": 0.00015}, "5": {"n": 1707, "mean": 0.0003, "hit": 0.526, "t": 0.3, "per_bar": 6e-05}, "10": {"n": 1707, "mean": 0.0017, "hit": 0.505, "t": 1.15, "per_bar": 0.00017}, "15": {"n": 1707, "mean": 0.0021, "hit": 0.518, "t": 1.19, "per_bar": 0.00014}, "20": {"n": 1707, "mean": 0.0051, "hit": 0.526, "t": 2.44, "per_bar": 0.00026}, "40": {"n": 1707, "mean": 0.0087, "hit": 0.494, "t": 3.26, "per_bar": 0.00022}, "60": {"n": 1707, "mean": 0.0165, "hit": 0.508, "t": 4.99, "per_bar": 0.00028}, "best_holding_bars": 60}`
![hold](charts/H034_donchian_breakout_metals_1d_hold.png)
- Event study short: `{"1": {"n": 1277, "mean": 0.0004, "hit": 0.32, "t": 1.03, "per_bar": 0.00037}, "2": {"n": 1277, "mean": -0.0002, "hit": 0.496, "t": -0.31, "per_bar": -0.0001}, "3": {"n": 1277, "mean": -0.001, "hit": 0.507, "t": -1.21, "per_bar": -0.00035}, "5": {"n": 1276, "mean": -0.0039, "hit": 0.471, "t": -3.29, "per_bar": -0.00078}, "10": {"n": 1276, "mean": -0.0068, "hit": 0.451, "t": -4.33, "per_bar": -0.00068}, "15": {"n": 1276, "mean": -0.0049, "hit": 0.459, "t": -2.65, "per_bar": -0.00033}, "20": {"n": 1263, "mean": -0.0073, "hit": 0.443, "t": -3.52, "per_bar": -0.00036}, "40": {"n": 1231, "mean": -0.0072, "hit": 0.491, "t": -2.46, "per_bar": -0.00018}, "60": {"n": 1206, "mean": -0.0244, "hit": 0.421, "t": -7.03, "per_bar": -0.00041}, "best_holding_bars": 1}`
- Best stop / target / max-hold combinations: `[{"stop": 0.02, "target": 0.15, "max_hold": 20, "n": 1707, "mean": 0.0075, "hit": 0.314, "per_bar": 0.0007, "t": 6.1949}, {"stop": 0.02, "target": 0.15, "max_hold": 40, "n": 1707, "mean": 0.0087, "hit": 0.2378, "per_bar": 0.0006, "t": 6.1039}, {"stop": 0.02, "target": 0.1, "max_hold": 20, "n": 1707, "mean": 0.0064, "hit": 0.3234, "per_bar": 0.0007, "t": 5.9681}, {"stop": 0.02, "target": 0.1, "max_hold": 40, "n": 1707, "mean": 0.0071, "hit": 0.2607, "per_bar": 0.0006, "t": 5.9253}, {"stop": 0.02, "target": 0.25, "max_hold": 20, "n": 1707, "mean": 0.0071, "hit": 0.3064, "per_bar": 0.0007, "t": 5.5214}]`
![exit](charts/H034_donchian_breakout_metals_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.219, "cagr": -0.0276, "max_dd": -0.4505}, "vol_target_0.1": {"sharpe": -0.123, "cagr": -0.0184, "max_dd": -0.3849}, "vol_target_0.15": {"sharpe": -0.125, "cagr": -0.0273, "max_dd": -0.4992}, "vol_target_0.2": {"sharpe": -0.136, "cagr": -0.0356, "max_dd": -0.5687}, "dd_brake_0.1": {"sharpe": -0.221, "cagr": -0.0157, "max_dd": -0.2953}, "dd_brake_0.2": {"sharpe": -0.309, "cagr": -0.0255, "max_dd": -0.3927}, "equity_ma_41": {"sharpe": -0.115, "cagr": -0.013, "max_dd": -0.285}, "equity_ma_125": {"sharpe": -0.337, "cagr": -0.0297, "max_dd": -0.4169}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -1.6%, Sharpe -0.003, maks. düşüş -72.2%, MC P(≤−%50) 0.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -5.5% | -12.1% |
| euro_2011 | +14.2% | -4.0% |
| gold_crash_2013 | +17.6% | -6.1% |
| covid_2020 | -2.6% | -12.3% |
| rates_2022 | -20.2% | -22.0% |
| tariff_apr_2025 | -8.0% | -8.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/6 · -0.05 · -20% / (0.1, 0.2): 6/6 · 0.033 · -19% / (0.12, 0.25): 5/6 · 0.015 · -22% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/6 · -0.033 · -54% / 0.15: 5/6 · 0.0 · -62% / 0.25: 4/6 · 0.001 · -69% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 3/6 · -0.246 · -76% / 60: 4/6 · -0.05 · -60% / 90: 3/6 · 0.066 · -56% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/6 · -0.077 · -73% / 0.05: 1/6 · -0.028 · -72% / 0.07: 0/6 · -0.006 · -71% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · -0.055 · -75% / 0.06: 0/6 · 0.008 · -72% / 0.08: 0/6 · 0.006 · -72% |

## Walk-forward windows
- 2021-06-23 00:00:00 → 2021-12-17 00:00:00: IS 0.734 / OOS -0.808 — `donchian_breakout|entry=40,exit=10|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2021-12-20 00:00:00 → 2022-06-17 00:00:00: IS 0.45 / OOS -1.077 — `donchian_breakout|entry=40,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2022-06-21 00:00:00 → 2022-12-15 00:00:00: IS 0.287 / OOS -0.705 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2022-12-16 00:00:00 → 2023-06-16 00:00:00: IS -0.058 / OOS -0.508 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2023-06-20 00:00:00 → 2023-12-13 00:00:00: IS -0.127 / OOS -1.947 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2023-12-14 00:00:00 → 2024-06-13 00:00:00: IS -0.534 / OOS 0.756 — `donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2024-06-14 00:00:00 → 2024-12-11 00:00:00: IS -0.547 / OOS -2.657 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=vol0.1`
- 2024-12-12 00:00:00 → 2025-06-12 00:00:00: IS -0.361 / OOS -1.382 — `donchian_breakout|entry=55,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`
- 2025-06-13 00:00:00 → 2025-12-09 00:00:00: IS -0.278 / OOS 1.663 — `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 0.388 / OOS 0.535 — `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`
- 2026-06-11 00:00:00 → 2026-12-08 00:00:00: IS 0.503 / OOS -0.638 — `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`
- 2026-12-09 00:00:00 → 2026-12-18 00:00:00: IS 0.554 / OOS 1.613 — `donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.02`

## Best variants (full sample, reference only)
- donchian_breakout|entry=40,exit=20|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.032
- donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.018
- donchian_breakout|entry=40,exit=20|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.016
- donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=vol0.1: Sharpe 0.007
- donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=atr_risk0.005: Sharpe 0.004
- donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=atr_risk0.01: Sharpe -0.002
- donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe -0.003
- donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1: Sharpe -0.003
- donchian_breakout|entry=40,exit=20|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.004
- donchian_breakout|entry=100,exit=10|f=none|x=signal_only|size=vol0.1: Sharpe -0.008

## Current targets / signals
```json
{
 "positions": {
  "GC=F": -0.25,
  "SI=F": -0.25,
  "PL=F": -0.25,
  "PA=F": -0.25
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).