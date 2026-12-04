# H037 — rsi_reversal on metals_etf [1d]  ❌ REJECT

- Kind: rule · Source: Wilder (1978) RSI; Connors (2009)
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-01 00:00:00 · 8 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 7405 (failed: 0)
- Final variant: `rsi_reversal+macd_cross|n=3,lo=30,exit=70|f=htf_week_sma30|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=True,within=0|size=atr_risk0.02`

## Verdict reasons
- DSR 0.0 < 0.9 (luck not excluded after 7405 trials)
- OOS Sharpe (excess of T-bill) -0.78 < 0.5
- bootstrap P(SR>0) 0.244 < 0.85
- only 46% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H037_rsi_reversal_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.88 | 12.88 |
| cagr | -0.0056 | 0.0804 |
| vol | 0.031 | 0.2481 |
| sharpe | -0.165 | 0.436 |
| sharpe_excess_rf | -0.78 | None |
| sortino | -1.086 | 0.609 |
| max_dd | -0.1032 | -0.4505 |
| max_dd_bars | 3083 | 890 |
| calmar | -0.054 | 0.178 |
| ulcer | 0.0516 | 0.1711 |
| var95 | -0.0012 | -0.0241 |
| cvar95 | -0.0047 | -0.0368 |
| omega | 0.922 | 1.079 |
| tail_ratio | 0.988 | 1.006 |
| skew | 0.809 | -0.463 |
| kurtosis | 85.876 | 5.233 |
| hit_rate | 0.096 | 0.521 |
| turnover_ann | 2.57 | None |

- **Gate Sharpe (excess of T-bill): -0.78**
- Deflated Sharpe: **0.0** · PBO: **0.373** · Reality Check p: **0.906**
- PSR 0.278 · Info ratio -0.471 · Beta 0.038 · Up/Down capture 0.033/0.039
- Sharpe with 2× costs: -0.207 · Walk-forward efficiency: -0.108
- Bootstrap: {'p_sharpe_pos': 0.244, 'cagr_p05': -0.0187, 'maxdd_p05': -0.2536, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -1.15, '2015': 0.0, '2016': -0.52, '2017': 0.91, '2018': -0.47, '2019': 0.01, '2020': 0.62, '2021': -0.54, '2022': 0.85, '2023': -0.06, '2024': 0.17, '2025': 1.16, '2026': -0.43}

![monthly](charts/H037_rsi_reversal_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.34, "ann_ret": 0.0082, "bars": 2038}, "bear": {"sharpe": -0.69, "ann_ret": -0.0277, "bars": 1203}, "calm": {"sharpe": -0.77, "ann_ret": -0.0237, "bars": 1713}, "stressed": {"sharpe": 0.5, "ann_ret": 0.0158, "bars": 1528}, "vix_lt_20": {"sharpe": -0.24, "ann_ret": -0.007, "bars": 2352}, "vix_20_30": {"sharpe": 0.21, "ann_ret": 0.0079, "bars": 730}, "vix_ge_30": {"sharpe": -1.51, "ann_ret": -0.0371, "bars": 159}, "curve_inverted": {"sharpe": 0.25, "ann_ret": 0.0069, "bars": 614}, "curve_normal": {"sharpe": -0.25, "ann_ret": -0.0079, "bars": 2627}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 7e-05, "1": 9e-05, "2": -1e-05, "3": -0.00026, "4": 1e-05}, "month": {"1": 9e-05, "2": 0.00011, "3": -0.0, "4": 7e-05, "5": -0.0001, "6": -3e-05, "7": 1e-05, "8": 1e-05, "9": -0.00013, "10": -0.00034, "11": 5e-05, "12": 6e-05}}`

## Trades (OOS)
`{"n_trades": 120, "trades_per_year": 9.3, "win_rate": 0.592, "avg_trade": 0.0012, "median_trade": 0.0033, "avg_win": 0.0234, "avg_loss": -0.0308, "profit_factor": 1.099, "payoff": 0.759, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.053, "max_consec_losses": 4, "avg_bars": 6.1, "avg_bars_win": 3.4, "avg_bars_loss": 9.9, "avg_mfe": 0.0145, "avg_mae": -0.0321, "edge_ratio": 0.451, "exit_reasons": {"signal": 120}, "long_short": {"1": {"count": 120, "mean": 0.0012}}}`

## Robustness
- **delay**: `{"sharpe": -0.055, "sharpe_delayed_1bar": -0.158, "retained": null}`
- **neighbourhood**: `{"neighbours": 0}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.266, "sharpe_median": -0.068}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.0513, "random_median_ann": 0.1518, "random_p95_ann": 0.4124, "trades_actual": 106, "p_value": 0.84}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.1241, "maxdd_p95": -0.1778, "final_p05": -0.0063, "final_median": -0.0063, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.2426, "terminal_median": -0.1012, "maxdd_p05": -0.2664, "probability_drawdown_below_50pct": 0.0, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 113, "mean": 0.0006, "hit": 0.522, "t": 0.64, "per_bar": 0.00064}, "2": {"n": 113, "mean": 0.005, "hit": 0.549, "t": 2.51, "per_bar": 0.0025}, "3": {"n": 113, "mean": 0.0088, "hit": 0.637, "t": 2.8, "per_bar": 0.00292}, "5": {"n": 113, "mean": 0.0074, "hit": 0.549, "t": 1.62, "per_bar": 0.00147}, "10": {"n": 113, "mean": 0.0089, "hit": 0.558, "t": 1.68, "per_bar": 0.00089}, "15": {"n": 113, "mean": 0.0118, "hit": 0.549, "t": 1.72, "per_bar": 0.00079}, "20": {"n": 113, "mean": 0.0145, "hit": 0.513, "t": 1.63, "per_bar": 0.00072}, "40": {"n": 111, "mean": 0.0414, "hit": 0.55, "t": 2.43, "per_bar": 0.00103}, "60": {"n": 110, "mean": 0.0416, "hit": 0.6, "t": 2.37, "per_bar": 0.00069}, "best_holding_bars": 3}`
![hold](charts/H037_rsi_reversal_metals_etf_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": 0.03, "target": 0.25, "max_hold": 40, "n": 113, "mean": 0.0277, "hit": 0.3097, "per_bar": 0.0014, "t": 3.0578}, {"stop": 0.08, "target": NaN, "max_hold": 40, "n": 113, "mean": 0.045, "hit": 0.469, "per_bar": 0.0014, "t": 2.9801}, {"stop": 0.02, "target": 0.15, "max_hold": 20, "n": 113, "mean": 0.016, "hit": 0.354, "per_bar": 0.0016, "t": 2.9564}, {"stop": 0.03, "target": NaN, "max_hold": 40, "n": 113, "mean": 0.0397, "hit": 0.3097, "per_bar": 0.0019, "t": 2.9525}, {"stop": 0.03, "target": 0.15, "max_hold": 40, "n": 113, "mean": 0.0209, "hit": 0.3274, "per_bar": 0.0012, "t": 2.9492}]`
![exit](charts/H037_rsi_reversal_metals_etf_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.165, "cagr": -0.0056, "max_dd": -0.1032}, "vol_target_0.1": {"sharpe": -0.197, "cagr": -0.0114, "max_dd": -0.1676}, "vol_target_0.15": {"sharpe": -0.158, "cagr": -0.0106, "max_dd": -0.1681}, "vol_target_0.2": {"sharpe": -0.155, "cagr": -0.011, "max_dd": -0.1808}, "dd_brake_0.1": {"sharpe": -0.188, "cagr": -0.0062, "max_dd": -0.1053}, "dd_brake_0.2": {"sharpe": -0.165, "cagr": -0.0056, "max_dd": -0.1032}, "equity_ma_41": {"sharpe": -0.242, "cagr": -0.0033, "max_dd": -0.0568}, "equity_ma_125": {"sharpe": -0.174, "cagr": -0.0025, "max_dd": -0.0556}, "best_by_calmar": "equity_ma_125"}`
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
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 1/5 · -0.316 · -16% / (0.1, 0.2): 1/5 · -0.157 · -14% / (0.12, 0.25): 1/5 · -0.173 · -15% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 1/5 · -0.063 · -17% / 0.15: 0/5 · -0.047 · -17% / 0.25: 0/5 · -0.055 · -17% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 1/5 · -0.148 · -10% / 60: 1/5 · -0.021 · -9% / 90: 1/5 · 0.059 · -10% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/5 · -0.048 · -17% / 0.05: 0/5 · -0.055 · -17% / 0.07: 0/5 · -0.055 · -17% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/5 · -0.078 · -17% / 0.06: 0/5 · -0.06 · -17% / 0.08: 0/5 · -0.059 · -17% |

## Walk-forward windows
- 2020-12-23 00:00:00 → 2021-06-23 00:00:00: IS 1.739 / OOS 0.599 — `rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=0|size=vol0.1`
- 2021-06-24 00:00:00 → 2021-12-20 00:00:00: IS 1.682 / OOS -1.225 — `rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=htf_week_sma30|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=5`
- 2021-12-21 00:00:00 → 2022-06-21 00:00:00: IS 1.704 / OOS -1.091 — `rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=htf_week_sma30|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=0|size=vol0.1`
- 2022-06-22 00:00:00 → 2022-12-16 00:00:00: IS 1.688 / OOS 1.574 — `rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=htf_week_sma30|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=5`
- 2022-12-19 00:00:00 → 2023-06-20 00:00:00: IS 1.805 / OOS 0.136 — `rsi_reversal+macd_cross|n=2,lo=30,exit=70|f=htf_week_sma30|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=5|size=atr_risk0.02`
- 2023-06-21 00:00:00 → 2023-12-15 00:00:00: IS 1.765 / OOS 1.064 — `rsi_reversal+macd_cross|n=5,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=True,within=5`
- 2023-12-18 00:00:00 → 2024-06-17 00:00:00: IS 1.464 / OOS 0.0 — `rsi_reversal+macd_cross|n=5,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=5`
- 2024-06-18 00:00:00 → 2024-12-13 00:00:00: IS 1.464 / OOS 0.239 — `rsi_reversal+macd_cross|n=5,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=5`
- 2024-12-16 00:00:00 → 2025-06-17 00:00:00: IS 1.348 / OOS -0.345 — `rsi_reversal+macd_cross|n=2,lo=20,exit=70|f=htf_week_sma30|x=signal_only|confirm=cfg=(8, 21, 5),zero_filter=False,within=3`
- 2025-06-18 00:00:00 → 2025-12-15 00:00:00: IS 1.429 / OOS 2.443 — `rsi_reversal+macd_cross|n=2,lo=20,exit=60|f=htf_week_sma30|x=signal_only|confirm=cfg=(8, 21, 5),zero_filter=False,within=3|size=atr_risk0.005`
- 2025-12-16 00:00:00 → 2026-06-16 00:00:00: IS 1.497 / OOS 1.369 — `rsi_reversal+macd_cross|n=3,lo=35,exit=70|f=htf_week_sma30|x=signal_only|confirm=cfg=(8, 21, 5),zero_filter=False,within=3`
- 2026-06-17 00:00:00 → 2026-12-01 00:00:00: IS 1.454 / OOS -1.423 — `rsi_reversal+macd_cross|n=3,lo=30,exit=70|f=htf_week_sma30|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=True,within=0|size=atr_risk0.02`

## Best variants (full sample, reference only)
- rsi_reversal+macd_cross|n=7,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=True,within=5: Sharpe 0.807
- rsi_reversal+macd_cross|n=7,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=True,within=3: Sharpe 0.762
- rsi_reversal+macd_cross|n=7,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=3: Sharpe 0.762
- rsi_reversal+macd_cross|n=7,lo=25,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=5: Sharpe 0.69
- rsi_reversal+macd_cross|n=7,lo=25,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=True,within=5: Sharpe 0.673
- rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=0|size=vol0.1: Sharpe 0.658
- rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=0|size=vol0.2: Sharpe 0.654
- rsi_reversal+macd_cross|n=5,lo=20,exit=70|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=True,within=5: Sharpe 0.609
- rsi_reversal+macd_cross|n=2,lo=35,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(6, 13, 4),zero_filter=False,within=0|size=atr_risk0.005: Sharpe 0.608
- rsi_reversal+macd_cross|n=7,lo=25,exit=60|f=trend_sma200|x=signal_only|confirm=cfg=(5, 35, 5),zero_filter=False,within=3: Sharpe 0.587

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "SIL",
  "COPX"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).