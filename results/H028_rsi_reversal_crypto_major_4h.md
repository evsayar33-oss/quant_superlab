# H028 — rsi_reversal on crypto_major [4h]  ❌ REJECT

- Kind: rule · Source: Wilder (1978) RSI; Connors (2009)
- For system: `karma_perp_bot`
- Data: 2021-01-01 00:00:00 → 2026-12-05 08:00:00 · 10 assets · 2191.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 290 (failed: 0)
- Final variant: `rsi_reversal|n=7,lo=20,exit=60|f=htf_week_sma10|x=signal_only`

## Verdict reasons
- DSR 0.018 < 0.9 (luck not excluded after 290 trials)
- OOS Sharpe (excess of T-bill) 0.055 < 0.5
- bootstrap P(SR>0) 0.846 < 0.85
- only 25% of OOS years positive
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H028_rsi_reversal_crypto_major_4h_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 3.39 | 3.39 |
| cagr | 0.0447 | -0.1061 |
| vol | 0.0957 | 0.6421 |
| sharpe | 0.505 | 0.148 |
| sharpe_excess_rf | 0.055 | None |
| sortino | 0.081 | 0.203 |
| max_dd | -0.1424 | -0.8116 |
| max_dd_bars | 5756 | 4359 |
| calmar | 0.314 | -0.131 |
| ulcer | 0.0502 | 0.4298 |
| var95 | -0.0008 | -0.0214 |
| cvar95 | -0.0042 | -0.0339 |
| omega | 1.101 | 1.009 |
| tail_ratio | 1.268 | 0.959 |
| skew | 1.556 | -0.571 |
| kurtosis | 121.312 | 9.28 |
| hit_rate | 0.076 | 0.51 |
| turnover_ann | 6.78 | None |

- **Gate Sharpe (excess of T-bill): 0.055**
- Deflated Sharpe: **0.018** · PBO: **0.204** · Reality Check p: **0.692**
- PSR 0.826 · Info ratio -0.071 · Beta -0.016 · Up/Down capture -0.02/-0.025
- Sharpe with 2× costs: 0.428 · Walk-forward efficiency: 0.347
- Bootstrap: {'p_sharpe_pos': 0.846, 'cagr_p05': -0.0234, 'maxdd_p05': -0.195, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2023': 0.0, '2024': 0.0, '2025': -0.38, '2026': 1.41}

![monthly](charts/H028_rsi_reversal_crypto_major_4h_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.07, "ann_ret": -0.005, "bars": 5505}, "bear": {"sharpe": 1.36, "ann_ret": 0.2003, "bars": 1934}, "calm": {"sharpe": 0.03, "ann_ret": 0.0039, "bars": 3395}, "stressed": {"sharpe": 1.28, "ann_ret": 0.0857, "bars": 4044}, "vix_lt_20": {"sharpe": 0.23, "ann_ret": 0.0224, "bars": 6104}, "vix_20_30": {"sharpe": 1.97, "ann_ret": 0.1811, "bars": 1191}, "vix_ge_30": {"sharpe": 3.03, "ann_ret": 0.051, "bars": 144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -4e-05, "1": -1e-05, "2": 0.0001, "3": 3e-05, "4": 3e-05, "5": -1e-05, "6": 6e-05}, "month": {"1": 7e-05, "2": 6e-05, "3": 0.00017, "4": -0.0, "5": -1e-05, "6": 0.0, "7": 8e-05, "8": -0.00011, "9": 2e-05, "10": 0.0, "11": 1e-05, "12": 3e-05}, "hour": {"0": 1e-05, "4": 3e-05, "8": 4e-05, "12": 2e-05, "16": 9e-05, "20": -5e-05}}`

## Trades (OOS)
`{"n_trades": 86, "trades_per_year": 25.3, "win_rate": 0.698, "avg_trade": 0.0066, "median_trade": 0.0104, "avg_win": 0.0305, "avg_loss": -0.0485, "profit_factor": 1.45, "payoff": 0.628, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.216, "max_consec_losses": 4, "avg_bars": 19.4, "avg_bars_win": 17.9, "avg_bars_loss": 22.8, "avg_mfe": 0.0306, "avg_mae": -0.0541, "edge_ratio": 0.566, "exit_reasons": {"signal": 86}, "long_short": {"-1": {"count": 44, "mean": 0.018}, "1": {"count": 42, "mean": -0.0053}}}`

## Robustness
- **delay**: `{"sharpe": -0.595, "sharpe_delayed_1bar": -0.504, "retained": null}`
- **neighbourhood**: `{"neighbours": 13, "best_sharpe": -0.595, "neighbour_median": -0.776, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.766, "sharpe_median": -0.618}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.9084, "random_median_ann": -1.0668, "random_p95_ann": -0.5377, "trades_actual": 1118, "p_value": 0.4}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.7863, "maxdd_p95": -0.8198, "final_p05": -0.7587, "final_median": -0.7587, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.1592, "terminal_median": 0.1131, "maxdd_p05": -0.2647, "probability_drawdown_below_50pct": 0.0, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 727, "mean": -0.0004, "hit": 0.525, "t": -0.52, "per_bar": -0.00039}, "2": {"n": 727, "mean": -0.0009, "hit": 0.52, "t": -0.77, "per_bar": -0.00047}, "3": {"n": 727, "mean": 0.0043, "hit": 0.561, "t": 3.05, "per_bar": 0.00145}, "5": {"n": 727, "mean": 0.0058, "hit": 0.576, "t": 3.07, "per_bar": 0.00115}, "10": {"n": 727, "mean": 0.0021, "hit": 0.527, "t": 0.94, "per_bar": 0.00021}, "15": {"n": 727, "mean": 0.0033, "hit": 0.513, "t": 1.18, "per_bar": 0.00022}, "20": {"n": 727, "mean": 0.0044, "hit": 0.523, "t": 1.32, "per_bar": 0.00022}, "40": {"n": 727, "mean": 0.0119, "hit": 0.492, "t": 2.77, "per_bar": 0.0003}, "60": {"n": 727, "mean": 0.011, "hit": 0.468, "t": 1.96, "per_bar": 0.00018}, "best_holding_bars": 5}`
![hold](charts/H028_rsi_reversal_crypto_major_4h_hold.png)
- Event study short: `{"1": {"n": 1025, "mean": -0.0015, "hit": 0.486, "t": -2.06, "per_bar": -0.00148}, "2": {"n": 1025, "mean": -0.0032, "hit": 0.491, "t": -3.23, "per_bar": -0.0016}, "3": {"n": 1025, "mean": -0.0028, "hit": 0.513, "t": -2.44, "per_bar": -0.00094}, "5": {"n": 1025, "mean": -0.0018, "hit": 0.525, "t": -1.14, "per_bar": -0.00037}, "10": {"n": 1025, "mean": -0.0074, "hit": 0.494, "t": -3.17, "per_bar": -0.00074}, "15": {"n": 1025, "mean": -0.01, "hit": 0.531, "t": -3.15, "per_bar": -0.00066}, "20": {"n": 1025, "mean": -0.0144, "hit": 0.512, "t": -3.86, "per_bar": -0.00072}, "40": {"n": 1024, "mean": -0.0247, "hit": 0.518, "t": -4.22, "per_bar": -0.00062}, "60": {"n": 1023, "mean": -0.0346, "hit": 0.523, "t": -4.82, "per_bar": -0.00058}, "best_holding_bars": 5}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.1, "max_hold": 40, "n": 727, "mean": 0.0079, "hit": 0.5296, "per_bar": 0.0002, "t": 2.5031}, {"stop": NaN, "target": 0.03, "max_hold": 40, "n": 727, "mean": 0.0045, "hit": 0.7648, "per_bar": 0.0003, "t": 2.456}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 727, "mean": 0.0097, "hit": 0.4759, "per_bar": 0.0002, "t": 2.2599}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 727, "mean": 0.0077, "hit": 0.4924, "per_bar": 0.0002, "t": 2.1729}, {"stop": NaN, "target": 0.1, "max_hold": 20, "n": 727, "mean": 0.0056, "hit": 0.5406, "per_bar": 0.0003, "t": 2.1216}]`
![exit](charts/H028_rsi_reversal_crypto_major_4h_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.505, "cagr": 0.0447, "max_dd": -0.1424}, "vol_target_0.1": {"sharpe": -0.082, "cagr": -0.0125, "max_dd": -0.1985}, "vol_target_0.15": {"sharpe": 0.012, "cagr": -0.0059, "max_dd": -0.2311}, "vol_target_0.2": {"sharpe": 0.179, "cagr": 0.0153, "max_dd": -0.2337}, "dd_brake_0.1": {"sharpe": 0.344, "cagr": 0.0261, "max_dd": -0.1553}, "dd_brake_0.2": {"sharpe": 0.505, "cagr": 0.0447, "max_dd": -0.1424}, "equity_ma_365": {"sharpe": 0.503, "cagr": 0.0278, "max_dd": -0.1078}, "equity_ma_1095": {"sharpe": 1.02, "cagr": 0.0544, "max_dd": -0.0417}, "best_by_calmar": "equity_ma_1095"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -16.9%, Sharpe -0.595, maks. düşüş -80.6%, MC P(≤−%50) 6.6%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| may_2021 | -11.1% | -35.7% |
| luna_2022 | +4.9% | -4.2% |
| ftx_2022 | -6.3% | -12.3% |
| aug_2024 | -3.2% | -11.4% |
| oct_2025 | +0.1% | -5.1% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ✅ geçti | (0.08, 0.16): 5/5 · -0.446 · -13% / (0.1, 0.2): 5/5 · -0.491 · -16% / (0.12, 0.25): 5/5 · -0.592 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 3/5 · -0.564 · -74% / 0.35: 2/5 · -0.561 · -76% / 0.5: 2/5 · -0.628 · -80% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/5 · -1.522 · -69% / 60: 4/5 · -1.309 · -58% / 90: 4/5 · -1.152 · -53% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 2/5 · -0.719 · -81% / 0.05: 1/5 · -0.747 · -82% / 0.07: 2/5 · -0.709 · -82% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 2/5 · -0.969 · -85% / 0.1: 3/5 · -0.806 · -83% / 0.15: 0/5 · -0.622 · -81% |

## Walk-forward windows
- 2024-01-13 00:00:00 → 2024-04-13 00:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only|size=atr_risk0.005`
- 2024-04-13 04:00:00 → 2024-07-13 04:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only`
- 2024-07-13 08:00:00 → 2024-10-12 08:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only|size=atr_risk0.005`
- 2024-10-12 12:00:00 → 2025-01-11 12:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only`
- 2025-01-11 16:00:00 → 2025-04-12 16:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only`
- 2025-04-12 20:00:00 → 2025-07-12 20:00:00: IS 1.465 / OOS -0.461 — `rsi_reversal|n=9,lo=10,exit=50|f=htf_week_sma10|x=signal_only`
- 2025-07-13 00:00:00 → 2025-10-12 00:00:00: IS 2.097 / OOS -0.217 — `rsi_reversal|n=28,lo=25,exit=60|f=htf_week_sma10|x=signal_only`
- 2025-10-12 04:00:00 → 2026-01-11 04:00:00: IS 1.679 / OOS -0.634 — `rsi_reversal|n=28,lo=30,exit=60|f=htf_week_sma10|x=signal_only|size=atr_risk0.02`
- 2026-01-11 08:00:00 → 2026-04-12 08:00:00: IS 1.697 / OOS 3.363 — `rsi_reversal|n=28,lo=30,exit=60|f=htf_week_sma10|x=signal_only|size=atr_risk0.02`
- 2026-04-12 12:00:00 → 2026-07-12 12:00:00: IS 1.537 / OOS 1.075 — `rsi_reversal|n=28,lo=30,exit=60|f=htf_week_sma10|x=signal_only|size=atr_risk0.02`
- 2026-07-12 16:00:00 → 2026-10-11 16:00:00: IS 1.526 / OOS -1.786 — `rsi_reversal|n=9,lo=10,exit=50|f=htf_week_sma10|x=signal_only`
- 2026-10-11 20:00:00 → 2026-12-05 08:00:00: IS 1.21 / OOS 3.388 — `rsi_reversal|n=7,lo=20,exit=60|f=htf_week_sma10|x=signal_only`

## Best variants (full sample, reference only)
- rsi_reversal|n=7,lo=20,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.301
- rsi_reversal|n=28,lo=10,exit=60|f=htf_week_sma10|x=signal_only: Sharpe -0.325
- rsi_reversal|n=28,lo=10,exit=60|f=none|x=signal_only: Sharpe -0.351
- rsi_reversal|n=9,lo=20,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.403
- rsi_reversal|n=5,lo=10,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.407
- rsi_reversal|n=5,lo=20,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.409
- rsi_reversal|n=28,lo=25,exit=70|f=none|x=signal_only|size=vol0.1: Sharpe -0.41
- rsi_reversal|n=28,lo=25,exit=70|f=none|x=signal_only|size=vol0.2: Sharpe -0.41
- rsi_reversal|n=9,lo=25,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.411
- rsi_reversal|n=7,lo=25,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.414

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