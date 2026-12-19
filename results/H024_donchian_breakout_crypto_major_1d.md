# H024 — donchian_breakout on crypto_major [1d]  🟡 WATCH

- Kind: rule · Source: Turtle / Donchian
- For system: `karma_perp_bot`
- Data: 2020-01-01 00:00:00 → 2026-12-18 00:00:00 · 10 assets · 365.4 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 61 (failed: 0)
- Final variant: `donchian_breakout|entry=55,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.005`

## Verdict reasons
- DSR 0.6120549214182466 < 0.9 (luck not excluded after 61 trials)
- OOS Sharpe (excess of T-bill) 0.2128946877887079 < 0.5
- bootstrap P(SR>0) 0.742 < 0.85
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H024_donchian_breakout_crypto_major_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 3.94 | 3.94 |
| cagr | 0.0685 | -0.0056 |
| vol | 0.2191 | 0.6279 |
| sharpe | 0.412 | 0.3054429832440163 |
| sharpe_excess_rf | 0.213 | None |
| sortino | 0.314 | 0.438 |
| max_dd | -0.2734 | -0.8124 |
| max_dd_bars | 740 | 740 |
| calmar | 0.251 | -0.007 |
| ulcer | 0.1485 | 0.4125 |
| var95 | -0.0147 | -0.0502 |
| cvar95 | -0.0278 | -0.0746 |
| omega | 1.086 | 1.045 |
| tail_ratio | 1.078 | 1.047 |
| skew | 0.365 | 0.042 |
| kurtosis | 12.868 | 3.964 |
| hit_rate | 0.437 | 0.508 |
| turnover_ann | 7.13 | None |

- **Gate Sharpe (excess of T-bill): 0.2128946877887079**
- Deflated Sharpe: **0.6120549214182466** · PBO: **0.7591082109842305** · Reality Check p: **0.7085828343313373**
- PSR 0.794 · Info ratio -0.158 · Beta 0.036 · Up/Down capture 0.061/0.043
- Sharpe with 2× costs: 0.37603690929460515 · Walk-forward efficiency: 0.556
- Bootstrap: {'p_sharpe_pos': 0.742, 'cagr_p05': -0.1268, 'maxdd_p05': -0.5554, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2023': 1.08, '2024': 0.23, '2025': -0.74, '2026': 0.29}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H024_donchian_breakout_crypto_major_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.23, "ann_ret": 0.0539, "bars": 1085}, "bear": {"sharpe": 1.11, "ann_ret": 0.2019, "bars": 353}, "calm": {"sharpe": -0.92, "ann_ret": -0.1399, "bars": 771}, "stressed": {"sharpe": 1.29, "ann_ret": 0.3563, "bars": 667}, "vix_lt_20": {"sharpe": 0.43, "ann_ret": 0.0952, "bars": 1159}, "vix_20_30": {"sharpe": 0.11, "ann_ret": 0.0248, "bars": 255}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -0.00048, "1": -0.00117, "2": 0.00075, "3": 0.00066, "4": 0.00076, "5": 0.00068, "6": 0.00051}, "month": {"1": -2e-05, "2": 0.00039, "3": -0.00033, "4": -0.00053, "5": -0.00072, "6": -0.0008, "7": -0.00069, "8": -0.00057, "9": -0.00041, "10": -0.00065, "11": 0.00487, "12": 0.00275}}`

## Trades (OOS)
`{"n_trades": 173, "trades_per_year": 44.0, "win_rate": 0.387, "avg_trade": -0.0112, "median_trade": -0.041, "avg_win": 0.1348, "avg_loss": -0.1035, "profit_factor": 0.823, "payoff": 1.303, "expectancy_r": null, "sqn": null, "kelly_fraction": -0.083, "max_consec_losses": 16, "avg_bars": 23.9, "avg_bars_win": 34.9, "avg_bars_loss": 17.0, "avg_mfe": 0.1968, "avg_mae": -0.0956, "edge_ratio": 2.06, "exit_reasons": {"signal": 173}, "long_short": {"-1": {"count": 89, "mean": -0.0073}, "1": {"count": 84, "mean": -0.0154}}}`

## Robustness
- **delay**: `{"sharpe": 1.129, "sharpe_delayed_1bar": 1.07, "retained": 0.948}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 1.113, "neighbour_median": 1.056, "share_positive": 1.0, "stability": 0.949}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.127, "sharpe_median": 1.161}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.9614, "random_median_ann": 0.5321, "random_p95_ann": 0.8557, "trades_actual": 271, "p_value": 0.04}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0862, "maxdd_p95": -0.1332, "final_p05": 46.8745, "final_median": 46.8745, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.4516, "terminal_median": 0.1566, "maxdd_p05": -0.5656, "probability_drawdown_below_50pct": 0.125, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2023-01-11 00:00:00", "to": "2024-01-05 00:00:00", "n": 360, "block_return": 0.270140482566198, "remaining_return": 0.022011425446071268}, {"from": "2024-01-06 00:00:00", "to": "2024-12-30 00:00:00", "n": 360, "block_return": 0.06861904033879088, "remaining_return": 0.21474354854532338}, {"from": "2024-12-31 00:00:00", "to": "2025-12-24 00:00:00", "n": 359, "block_return": -0.07742908630394443, "remaining_return": 0.4070442345767516}, {"from": "2025-12-25 00:00:00", "to": "2026-12-18 00:00:00", "n": 359, "block_return": 0.0366522260985814, "remaining_return": 0.2522020909457798}], "positive_remaining": 4, "worst_remaining_return": 0.022011425446071268, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 633, "mean": 0.0169, "hit": 0.504, "t": 4.26, "per_bar": 0.01686}, "2": {"n": 633, "mean": 0.0307, "hit": 0.537, "t": 5.22, "per_bar": 0.01535}, "3": {"n": 633, "mean": 0.0464, "hit": 0.558, "t": 5.98, "per_bar": 0.01546}, "5": {"n": 633, "mean": 0.0693, "hit": 0.561, "t": 6.27, "per_bar": 0.01386}, "10": {"n": 633, "mean": 0.1094, "hit": 0.556, "t": 8.41, "per_bar": 0.01094}, "15": {"n": 633, "mean": 0.1586, "hit": 0.586, "t": 8.96, "per_bar": 0.01057}, "20": {"n": 633, "mean": 0.2011, "hit": 0.596, "t": 9.32, "per_bar": 0.01006}, "40": {"n": 633, "mean": 0.3516, "hit": 0.596, "t": 8.66, "per_bar": 0.00879}, "60": {"n": 633, "mean": 0.4539, "hit": 0.581, "t": 9.29, "per_bar": 0.00756}, "best_holding_bars": 20}`
![hold](charts/H024_donchian_breakout_crypto_major_1d_hold.png)
- Event study short: `{"1": {"n": 382, "mean": -0.0059, "hit": 0.453, "t": -1.45, "per_bar": -0.00586}, "2": {"n": 382, "mean": -0.0067, "hit": 0.442, "t": -1.49, "per_bar": -0.00337}, "3": {"n": 382, "mean": -0.0062, "hit": 0.414, "t": -1.08, "per_bar": -0.00206}, "5": {"n": 382, "mean": 0.005, "hit": 0.469, "t": 0.86, "per_bar": 0.001}, "10": {"n": 382, "mean": -0.0034, "hit": 0.463, "t": -0.45, "per_bar": -0.00034}, "15": {"n": 372, "mean": -0.0058, "hit": 0.511, "t": -0.61, "per_bar": -0.00038}, "20": {"n": 370, "mean": -0.0116, "hit": 0.508, "t": -0.89, "per_bar": -0.00058}, "40": {"n": 344, "mean": -0.0308, "hit": 0.523, "t": -1.45, "per_bar": -0.00077}, "60": {"n": 334, "mean": -0.1052, "hit": 0.524, "t": -2.83, "per_bar": -0.00175}, "best_holding_bars": 5}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 20, "n": 633, "mean": 0.0728, "hit": 0.6114, "per_bar": 0.0049, "t": 10.321}, {"stop": NaN, "target": NaN, "max_hold": 20, "n": 633, "mean": 0.1989, "hit": 0.5924, "per_bar": 0.0099, "t": 9.2233}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 633, "mean": 0.0768, "hit": 0.6556, "per_bar": 0.0031, "t": 8.7797}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 633, "mean": 0.3494, "hit": 0.5956, "per_bar": 0.0087, "t": 8.6108}, {"stop": NaN, "target": 0.25, "max_hold": 10, "n": 633, "mean": 0.0518, "hit": 0.564, "per_bar": 0.0062, "t": 8.3489}]`
![exit](charts/H024_donchian_breakout_crypto_major_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.412, "cagr": 0.0685, "max_dd": -0.2734}, "vol_target_0.1": {"sharpe": 0.192, "cagr": 0.0169, "max_dd": -0.189}, "vol_target_0.15": {"sharpe": 0.13, "cagr": 0.0066, "max_dd": -0.2713}, "vol_target_0.2": {"sharpe": 0.122, "cagr": 0.0011, "max_dd": -0.3254}, "dd_brake_0.1": {"sharpe": 0.216, "cagr": 0.0229, "max_dd": -0.265}, "dd_brake_0.2": {"sharpe": 0.288, "cagr": 0.0392, "max_dd": -0.2649}, "equity_ma_60": {"sharpe": 0.628, "cagr": 0.1061, "max_dd": -0.2511}, "equity_ma_182": {"sharpe": 0.649, "cagr": 0.1059, "max_dd": -0.2039}, "best_by_calmar": "equity_ma_182"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: covid_2020, may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +27.0%, Sharpe 1.129, maks. düşüş -32.8%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| covid_2020 | -1.7% | -2.6% |
| may_2021 | -12.7% | -14.4% |
| luna_2022 | +19.1% | -6.5% |
| ftx_2022 | -3.7% | -5.6% |
| aug_2024 | -0.0% | -2.3% |
| oct_2025 | -3.6% | -4.8% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.971 · -25% / (0.1, 0.2): 4/6 · 0.989 · -25% / (0.12, 0.25): 4/6 · 1.038 · -24% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 2/6 · 0.98 · -32% / 0.35: 1/6 · 1.022 · -33% / 0.5: 0/6 · 1.054 · -33% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 1.014 · -37% / 60: 5/6 · 1.033 · -30% / 90: 4/6 · 1.059 · -35% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 0/6 · 0.968 · -33% / 0.05: 0/6 · 1.041 · -33% / 0.07: 0/6 · 1.118 · -33% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 2/6 · 1.043 · -32% / 0.1: 2/6 · 1.089 · -32% / 0.15: 1/6 · 1.14 · -33% |

## Walk-forward windows
- 2024-01-10 00:00:00 → 2024-04-09 00:00:00: IS 0.622 / OOS 1.426 — `donchian_breakout|entry=55,exit=10|f=none|x=signal_only|size=vol0.1`
- 2024-04-10 00:00:00 → 2024-07-09 00:00:00: IS 0.871 / OOS -0.562 — `donchian_breakout|entry=20,exit=10|f=none|x=signal_only|size=atr_risk0.005`
- 2024-07-10 00:00:00 → 2024-10-08 00:00:00: IS 0.558 / OOS -4.229 — `donchian_breakout|entry=20,exit=10|f=none|x=signal_only|size=atr_risk0.005`
- 2024-10-09 00:00:00 → 2025-01-07 00:00:00: IS 0.264 / OOS 3.791 — `donchian_breakout|entry=55,exit=10|f=none|x=signal_only|size=atr_risk0.005`
- 2025-01-08 00:00:00 → 2025-04-08 00:00:00: IS 1.077 / OOS 0.209 — `donchian_breakout|entry=55,exit=10|f=volume_confirm|x=signal_only|size=atr_risk0.005`
- 2025-04-09 00:00:00 → 2025-07-08 00:00:00: IS 1.198 / OOS -3.8 — `donchian_breakout|entry=100,exit=10|f=none|x=signal_only|size=atr_risk0.005`
- 2025-07-09 00:00:00 → 2025-10-07 00:00:00: IS 1.201 / OOS -0.248 — `donchian_breakout|entry=100,exit=10|f=none|x=signal_only|size=atr_risk0.005`
- 2025-10-08 00:00:00 → 2026-01-06 00:00:00: IS 1.328 / OOS -1.89 — `donchian_breakout|entry=100,exit=20|f=none|x=signal_only|size=atr_risk0.005`
- 2026-01-07 00:00:00 → 2026-04-07 00:00:00: IS 0.791 / OOS 0.3 — `donchian_breakout|entry=100,exit=20|f=none|x=signal_only|size=atr_risk0.005`
- 2026-04-08 00:00:00 → 2026-07-07 00:00:00: IS 0.422 / OOS -0.214 — `donchian_breakout|entry=100,exit=10|f=none|x=signal_only|size=atr_risk0.005`
- 2026-07-08 00:00:00 → 2026-10-06 00:00:00: IS 0.488 / OOS -0.365 — `donchian_breakout|entry=100,exit=10|f=none|x=signal_only|size=atr_risk0.005`
- 2026-10-07 00:00:00 → 2026-12-18 00:00:00: IS 0.778 / OOS 0.936 — `donchian_breakout|entry=55,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.005`

## Best variants (full sample, reference only)
- donchian_breakout|entry=55,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.005: Sharpe 1.113
- donchian_breakout|entry=55,exit=20|f=none|x=signal_only|size=atr_risk0.005: Sharpe 1.101
- donchian_breakout|entry=55,exit=10|f=none|x=signal_only|size=atr_risk0.005: Sharpe 1.095
- donchian_breakout|entry=55,exit=10|f=volume_confirm|x=signal_only|size=atr_risk0.005: Sharpe 1.079
- donchian_breakout|entry=100,exit=20|f=none|x=signal_only|size=atr_risk0.005: Sharpe 1.077
- donchian_breakout|entry=55,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.01: Sharpe 1.053
- donchian_breakout|entry=55,exit=20|f=volume_confirm|x=signal_only|size=vol0.1: Sharpe 1.051
- donchian_breakout|entry=55,exit=20|f=volume_confirm|x=signal_only|size=vol0.2: Sharpe 1.051
- donchian_breakout|entry=100,exit=20|f=none|x=signal_only|size=atr_risk0.01: Sharpe 1.047
- donchian_breakout|entry=55,exit=20|f=none|x=signal_only|size=vol0.1: Sharpe 1.044

## Current targets / signals
```json
{
 "positions": {
  "BTC/USDT": -0.0774,
  "ETH/USDT": -0.0619,
  "SOL/USDT": -0.0536,
  "BNB/USDT": -0.0725,
  "XRP/USDT": -0.0527,
  "ADA/USDT": -0.0358,
  "DOGE/USDT": -0.0453,
  "AVAX/USDT": -0.0285,
  "LINK/USDT": -0.0319,
  "DOT/USDT": -0.0274
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).