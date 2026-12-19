# H037 — rsi_reversal on metals_etf [1d]  🟡 WATCH

- Kind: rule · Source: Wilder (1978) RSI; Connors (2009)
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 7405 (failed: 0)
- Final variant: `rsi_reversal+macd_cross|n=3,lo=30,exit=70|f=htf_week_sma30|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=True,within=0|size=atr_risk0.02`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 7405 trials)
- OOS Sharpe (excess of T-bill) -0.7699026288664711 < 0.5
- bootstrap P(SR>0) 0.264 < 0.85
- only 46% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H037_rsi_reversal_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.91 | 12.91 |
| cagr | -0.0052 | 0.0776 |
| vol | 0.031 | 0.2487 |
| sharpe | -0.153 | 0.42566424496036986 |
| sharpe_excess_rf | -0.77 | None |
| sortino | -1.074 | 0.593 |
| max_dd | -0.099 | -0.4505 |
| max_dd_bars | 3093 | 890 |
| calmar | -0.053 | 0.172 |
| ulcer | 0.0483 | 0.1723 |
| var95 | -0.0012 | -0.0242 |
| cvar95 | -0.0047 | -0.0371 |
| omega | 0.928 | 1.077 |
| tail_ratio | 0.989 | 1.009 |
| skew | 0.816 | -0.472 |
| kurtosis | 85.593 | 5.2 |
| hit_rate | 0.096 | 0.522 |
| turnover_ann | 2.56 | None |

- **Gate Sharpe (excess of T-bill): -0.7699026288664711**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.292 · Info ratio -0.459 · Beta 0.037 · Up/Down capture 0.033/0.039
- Sharpe with 2× costs: -0.19422772132635066 · Walk-forward efficiency: -0.1
- Bootstrap: {'p_sharpe_pos': 0.264, 'cagr_p05': -0.0175, 'maxdd_p05': -0.2464, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -1.15, '2015': 0.0, '2016': -0.52, '2017': 1.13, '2018': -0.47, '2019': 0.01, '2020': 0.62, '2021': -0.54, '2022': 0.87, '2023': -0.07, '2024': 0.17, '2025': 1.16, '2026': -0.42}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H037_rsi_reversal_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.34, "ann_ret": 0.0082, "bars": 2038}, "bear": {"sharpe": -0.66, "ann_ret": -0.0264, "bars": 1212}, "calm": {"sharpe": -0.75, "ann_ret": -0.0231, "bars": 1712}, "stressed": {"sharpe": 0.5, "ann_ret": 0.0157, "bars": 1538}, "vix_lt_20": {"sharpe": -0.22, "ann_ret": -0.0065, "bars": 2353}, "vix_20_30": {"sharpe": 0.22, "ann_ret": 0.0079, "bars": 738}, "vix_ge_30": {"sharpe": -1.51, "ann_ret": -0.0371, "bars": 159}, "curve_inverted": {"sharpe": 0.25, "ann_ret": 0.0069, "bars": 614}, "curve_normal": {"sharpe": -0.24, "ann_ret": -0.0075, "bars": 2636}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 7e-05, "1": 9e-05, "2": -0.0, "3": -0.00026, "4": 1e-05}, "month": {"1": 0.0001, "2": 0.00011, "3": -0.0, "4": 7e-05, "5": -0.0001, "6": -3e-05, "7": 1e-05, "8": 1e-05, "9": -0.00013, "10": -0.00034, "11": 5e-05, "12": 6e-05}}`

## Trades (OOS)
`{"n_trades": 120, "trades_per_year": 9.3, "win_rate": 0.592, "avg_trade": 0.0012, "median_trade": 0.0033, "avg_win": 0.0234, "avg_loss": -0.0308, "profit_factor": 1.099, "payoff": 0.759, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.053, "max_consec_losses": 4, "avg_bars": 6.1, "avg_bars_win": 3.4, "avg_bars_loss": 9.9, "avg_mfe": 0.0145, "avg_mae": -0.0321, "edge_ratio": 0.451, "exit_reasons": {"signal": 120}, "long_short": {"1": {"count": 120, "mean": 0.0012}}}`

## Robustness
- **delay**: `{"sharpe": -0.055, "sharpe_delayed_1bar": -0.153, "retained": null}`
- **neighbourhood**: `{"neighbours": 0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.245, "sharpe_median": -0.052}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.0513, "random_median_ann": 0.0871, "random_p95_ann": 0.3834, "trades_actual": 106, "p_value": 0.8}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.1241, "maxdd_p95": -0.1778, "final_p05": -0.0063, "final_median": -0.0063, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.2471, "terminal_median": -0.0949, "maxdd_p05": -0.2789, "probability_drawdown_below_50pct": 0.0, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2014-01-14 00:00:00", "to": "2017-04-05 00:00:00", "n": 813, "block_return": -0.04302181361612811, "remaining_return": -0.02322275041747326}, {"from": "2017-04-06 00:00:00", "to": "2020-06-29 00:00:00", "n": 813, "block_return": -0.0027993621280726824, "remaining_return": -0.06262141708881898}, {"from": "2020-06-30 00:00:00", "to": "2023-09-20 00:00:00", "n": 812, "block_return": 0.007045896824778093, "remaining_return": -0.07178558221248924}, {"from": "2023-09-21 00:00:00", "to": "2026-12-15 00:00:00", "n": 812, "block_return": -0.027334025347184876, "remaining_return": -0.03897684799741686}], "positive_remaining": 0, "worst_remaining_return": -0.07178558221248924, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 113, "mean": 0.0006, "hit": 0.522, "t": 0.64, "per_bar": 0.00064}, "2": {"n": 113, "mean": 0.005, "hit": 0.549, "t": 2.51, "per_bar": 0.0025}, "3": {"n": 113, "mean": 0.0088, "hit": 0.637, "t": 2.8, "per_bar": 0.00292}, "5": {"n": 113, "mean": 0.0074, "hit": 0.549, "t": 1.62, "per_bar": 0.00147}, "10": {"n": 113, "mean": 0.0089, "hit": 0.558, "t": 1.68, "per_bar": 0.00089}, "15": {"n": 113, "mean": 0.0118, "hit": 0.549, "t": 1.72, "per_bar": 0.00079}, "20": {"n": 113, "mean": 0.0145, "hit": 0.513, "t": 1.63, "per_bar": 0.00072}, "40": {"n": 113, "mean": 0.0376, "hit": 0.54, "t": 2.21, "per_bar": 0.00094}, "60": {"n": 110, "mean": 0.0416, "hit": 0.6, "t": 2.37, "per_bar": 0.00069}, "best_holding_bars": 3}`
![hold](charts/H037_rsi_reversal_metals_etf_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": 0.03, "target": 0.25, "max_hold": 40, "n": 113, "mean": 0.0277, "hit": 0.3097, "per_bar": 0.0014, "t": 3.0578}, {"stop": 0.08, "target": NaN, "max_hold": 40, "n": 113, "mean": 0.045, "hit": 0.469, "per_bar": 0.0014, "t": 2.9801}, {"stop": 0.02, "target": 0.15, "max_hold": 20, "n": 113, "mean": 0.016, "hit": 0.354, "per_bar": 0.0016, "t": 2.9564}, {"stop": 0.03, "target": NaN, "max_hold": 40, "n": 113, "mean": 0.0397, "hit": 0.3097, "per_bar": 0.0019, "t": 2.9525}, {"stop": 0.03, "target": 0.15, "max_hold": 40, "n": 113, "mean": 0.0209, "hit": 0.3274, "per_bar": 0.0012, "t": 2.9492}]`
![exit](charts/H037_rsi_reversal_metals_etf_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.153, "cagr": -0.0052, "max_dd": -0.099}, "vol_target_0.1": {"sharpe": -0.187, "cagr": -0.0109, "max_dd": -0.1625}, "vol_target_0.15": {"sharpe": -0.145, "cagr": -0.0099, "max_dd": -0.1605}, "vol_target_0.2": {"sharpe": -0.142, "cagr": -0.0103, "max_dd": -0.1731}, "dd_brake_0.1": {"sharpe": -0.153, "cagr": -0.0052, "max_dd": -0.099}, "dd_brake_0.2": {"sharpe": -0.153, "cagr": -0.0052, "max_dd": -0.099}, "equity_ma_41": {"sharpe": -0.21, "cagr": -0.0029, "max_dd": -0.0523}, "equity_ma_125": {"sharpe": -0.142, "cagr": -0.002, "max_dd": -0.0524}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -0.2%, Sharpe -0.055, maks. düşüş -16.8%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| euro_2011 | +0.0% | 0.0% |
| gold_crash_2013 | +0.0% | 0.0% |
| covid_2020 | +0.0% | 0.0% |
| rates_2022 | -3.3% | -8.1% |
| tariff_apr_2025 | +0.0% | 0.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 1/5 · -0.315 · -16% / (0.1, 0.2): 1/5 · -0.157 · -14% / (0.12, 0.25): 1/5 · -0.173 · -15% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 1/5 · -0.064 · -17% / 0.15: 0/5 · -0.047 · -17% / 0.25: 0/5 · -0.055 · -17% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 1/5 · -0.149 · -10% / 60: 1/5 · -0.021 · -9% / 90: 1/5 · 0.059 · -10% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/5 · -0.048 · -17% / 0.05: 0/5 · -0.055 · -17% / 0.07: 0/5 · -0.055 · -17% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/5 · -0.08 · -17% / 0.06: 0/5 · -0.06 · -17% / 0.08: 0/5 · -0.059 · -17% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 1.738 / OOS 0.6 — `rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=0|size=vol0.1`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.681 / OOS -1.225 — `rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=htf_week_sma30|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=5`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 1.703 / OOS -1.091 — `rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=htf_week_sma30|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=0|size=vol0.1`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 1.687 / OOS 1.524 — `rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=htf_week_sma30|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=5`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 1.801 / OOS 0.151 — `rsi_reversal+macd_cross|n=2,lo=30,exit=70|f=htf_week_sma30|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=5|size=atr_risk0.02`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 1.764 / OOS 1.064 — `rsi_reversal+macd_cross|n=5,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=True,within=5`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 1.463 / OOS 0.0 — `rsi_reversal+macd_cross|n=5,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=5`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 1.463 / OOS 0.239 — `rsi_reversal+macd_cross|n=5,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=5`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 1.348 / OOS -0.345 — `rsi_reversal+macd_cross|n=2,lo=20,exit=70|f=htf_week_sma30|x=signal_only|confirm=cfg=(8, 21, 5),zero_filter=False,within=3`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 1.428 / OOS 2.444 — `rsi_reversal+macd_cross|n=2,lo=20,exit=60|f=htf_week_sma30|x=signal_only|confirm=cfg=(8, 21, 5),zero_filter=False,within=3|size=atr_risk0.005`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 1.496 / OOS 1.369 — `rsi_reversal+macd_cross|n=3,lo=35,exit=70|f=htf_week_sma30|x=signal_only|confirm=cfg=(8, 21, 5),zero_filter=False,within=3`
- 2026-06-18 00:00:00 → 2026-12-15 00:00:00: IS 1.453 / OOS -1.371 — `rsi_reversal+macd_cross|n=3,lo=30,exit=70|f=htf_week_sma30|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=True,within=0|size=atr_risk0.02`

## Best variants (full sample, reference only)
- rsi_reversal+macd_cross|n=7,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=True,within=5: Sharpe 0.806
- rsi_reversal+macd_cross|n=7,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=3: Sharpe 0.761
- rsi_reversal+macd_cross|n=7,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=True,within=3: Sharpe 0.761
- rsi_reversal+macd_cross|n=7,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=5: Sharpe 0.689
- rsi_reversal+macd_cross|n=7,lo=25,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=True,within=5: Sharpe 0.672
- rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=0|size=vol0.1: Sharpe 0.657
- rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=0|size=vol0.2: Sharpe 0.653
- rsi_reversal+macd_cross|n=5,lo=20,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=True,within=5: Sharpe 0.608
- rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=0|size=atr_risk0.005: Sharpe 0.608
- rsi_reversal+macd_cross|n=7,lo=25,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=3: Sharpe 0.586

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).