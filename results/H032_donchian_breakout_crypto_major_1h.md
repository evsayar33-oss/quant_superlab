# H032 — donchian_breakout on crypto_major [1h]  ❌ REJECT

- Kind: rule · Source: Turtle / Donchian
- For system: `karma_perp_bot`
- Data: 2022-01-01 00:00:00 → 2026-12-19 10:00:00 · 10 assets · 8766.2 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 56 (failed: 0)
- Final variant: `donchian_breakout|entry=20,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- OOS too short (2.93y < 3.0y)
- DSR 0.3202087941182795 < 0.9 (luck not excluded after 56 trials)
- OOS Sharpe (excess of T-bill) 0.4107228079954942 < 0.5
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H032_donchian_breakout_crypto_major_1h_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 2.93 | 2.93 |
| cagr | 0.1299 | -0.2027 |
| vol | 0.3215 | 0.6756 |
| sharpe | 0.54 | 0.003435173078410931 |
| sharpe_excess_rf | 0.411 | None |
| sortino | 0.606 | 0.005 |
| max_dd | -0.3641 | -0.8199 |
| max_dd_bars | 16090 | 17771 |
| calmar | 0.357 | -0.247 |
| ulcer | 0.2085 | 0.4667 |
| var95 | -0.0031 | -0.0106 |
| cvar95 | -0.0079 | -0.0178 |
| omega | 1.035 | 1.0 |
| tail_ratio | 1.032 | 0.971 |
| skew | 1.591 | -0.56 |
| kurtosis | 91.062 | 14.373 |
| hit_rate | 0.341 | 0.51 |
| turnover_ann | 93.69 | None |

- **Gate Sharpe (excess of T-bill): 0.4107228079954942**
- Deflated Sharpe: **0.3202087941182795** · PBO: **0.26644915715062534** · Reality Check p: **0.8043912175648703**
- PSR 0.824 · Info ratio 0.222 · Beta -0.038 · Up/Down capture 0.0/-0.008
- Sharpe with 2× costs: 0.21951764773166402 · Walk-forward efficiency: 0.639
- Bootstrap: {'p_sharpe_pos': 0.851, 'cagr_p05': -0.1185, 'maxdd_p05': -0.5225, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2024': 1.13, '2025': 0.05, '2026': 0.57}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H032_donchian_breakout_crypto_major_1h_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.45, "ann_ret": 0.1588, "bars": 17667}, "bear": {"sharpe": 0.84, "ann_ret": 0.2062, "bars": 8046}, "calm": {"sharpe": 2.04, "ann_ret": 0.6368, "bars": 11864}, "stressed": {"sharpe": -0.68, "ann_ret": -0.2231, "bars": 13849}, "vix_lt_20": {"sharpe": 0.83, "ann_ret": 0.2613, "bars": 20289}, "vix_20_30": {"sharpe": -0.46, "ann_ret": -0.1522, "bars": 4848}, "vix_ge_30": {"sharpe": -0.35, "ann_ret": -0.1689, "bars": 576}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -1e-05, "1": -0.00011, "2": 1e-05, "3": 5e-05, "4": 0.00014, "5": 6e-05, "6": 1e-05}, "month": {"1": 1e-05, "2": -2e-05, "3": -1e-05, "4": -5e-05, "5": -1e-05, "6": 2e-05, "7": 6e-05, "8": 1e-05, "9": -2e-05, "10": -1e-05, "11": 0.00026, "12": -0.0}, "hour": {"0": 0.00011, "1": 0.00019, "2": -0.00011, "3": 1e-05, "4": 9e-05, "5": -7e-05, "6": 0.0, "7": -5e-05, "8": 2e-05, "9": 0.0, "10": 1e-05, "11": -0.00015, "12": 4e-05, "13": -6e-05, "14": -4e-05, "15": 5e-05, "16": 0.00016, "17": 4e-05, "18": 5e-05, "19": -0.00014, "20": 1e-05, "21": -5e-05, "22": 0.00029, "23": 9e-05}}`

## Trades (OOS)
`{"n_trades": 1662, "trades_per_year": 566.6, "win_rate": 0.353, "avg_trade": 0.0027, "median_trade": -0.0112, "avg_win": 0.0549, "avg_loss": -0.0258, "profit_factor": 1.163, "payoff": 2.13, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.049, "max_consec_losses": 37, "avg_bars": 39.1, "avg_bars_win": 64.3, "avg_bars_loss": 25.3, "avg_mfe": 0.0533, "avg_mae": -0.0249, "edge_ratio": 2.143, "exit_reasons": {"signal": 1662}, "long_short": {"-1": {"count": 956, "mean": 0.0002}, "1": {"count": 706, "mean": 0.0061}}}`

## Robustness
- **delay**: `{"sharpe": -0.319, "sharpe_delayed_1bar": -0.21, "retained": null}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": -0.318, "neighbour_median": -0.095, "share_positive": 0.333, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.487, "sharpe_median": -0.375}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.2393, "random_median_ann": -0.6882, "random_p95_ann": -0.4742, "trades_actual": 3996, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.3915, "maxdd_p95": -0.546, "final_p05": 1.5272, "final_median": 1.5272, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.6516, "terminal_median": -0.0906, "maxdd_p05": -0.7219, "probability_drawdown_below_50pct": 0.418, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2024-01-13 02:00:00", "to": "2024-10-06 22:00:00", "n": 6429, "block_return": -0.07018540620879808, "remaining_return": 0.5389100231124488}, {"from": "2024-10-06 23:00:00", "to": "2025-07-01 18:00:00", "n": 6428, "block_return": 0.2934009235809928, "remaining_return": 0.10630893478862408}, {"from": "2025-07-01 19:00:00", "to": "2026-03-26 14:00:00", "n": 6428, "block_return": 0.08351038733323063, "remaining_return": 0.3206158563401396}, {"from": "2026-03-26 15:00:00", "to": "2026-12-19 10:00:00", "n": 6428, "block_return": 0.09811287214467966, "remaining_return": 0.30305457145482334}], "positive_remaining": 4, "worst_remaining_return": 0.10630893478862408, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 9034, "mean": -0.0001, "hit": 0.445, "t": -0.43, "per_bar": -5e-05}, "2": {"n": 9034, "mean": -0.0001, "hit": 0.448, "t": -0.57, "per_bar": -5e-05}, "3": {"n": 9034, "mean": 0.0, "hit": 0.449, "t": 0.25, "per_bar": 2e-05}, "5": {"n": 9034, "mean": 0.0004, "hit": 0.463, "t": 1.85, "per_bar": 9e-05}, "10": {"n": 9034, "mean": 0.0006, "hit": 0.471, "t": 1.86, "per_bar": 6e-05}, "15": {"n": 9034, "mean": 0.0017, "hit": 0.483, "t": 4.22, "per_bar": 0.00011}, "20": {"n": 9034, "mean": 0.0025, "hit": 0.482, "t": 5.29, "per_bar": 0.00012}, "40": {"n": 9034, "mean": 0.0042, "hit": 0.473, "t": 6.47, "per_bar": 0.00011}, "60": {"n": 9034, "mean": 0.0074, "hit": 0.483, "t": 9.03, "per_bar": 0.00012}, "best_holding_bars": 60}`
![hold](charts/H032_donchian_breakout_crypto_major_1h_hold.png)
- Event study short: `{"1": {"n": 11438, "mean": -0.0002, "hit": 0.435, "t": -2.06, "per_bar": -0.00024}, "2": {"n": 11438, "mean": -0.0002, "hit": 0.441, "t": -1.23, "per_bar": -9e-05}, "3": {"n": 11438, "mean": -0.0003, "hit": 0.445, "t": -1.62, "per_bar": -0.0001}, "5": {"n": 11438, "mean": 0.0001, "hit": 0.46, "t": 0.3, "per_bar": 1e-05}, "10": {"n": 11438, "mean": 0.0002, "hit": 0.473, "t": 0.74, "per_bar": 2e-05}, "15": {"n": 11438, "mean": -0.0005, "hit": 0.468, "t": -1.51, "per_bar": -4e-05}, "20": {"n": 11438, "mean": -0.0007, "hit": 0.478, "t": -1.7, "per_bar": -3e-05}, "40": {"n": 11430, "mean": 0.0008, "hit": 0.49, "t": 1.35, "per_bar": 2e-05}, "60": {"n": 11430, "mean": 0.0003, "hit": 0.494, "t": 0.46, "per_bar": 1e-05}, "best_holding_bars": 40}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 9034, "mean": 0.0022, "hit": 0.4522, "per_bar": 0.0001, "t": 3.3691}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 9034, "mean": 0.002, "hit": 0.452, "per_bar": 0.0001, "t": 3.0898}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 9034, "mean": 0.0015, "hit": 0.4533, "per_bar": 0.0, "t": 2.5382}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 9034, "mean": 0.0011, "hit": 0.4501, "per_bar": 0.0, "t": 1.6869}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 9034, "mean": 0.0009, "hit": 0.4499, "per_bar": 0.0, "t": 1.4216}]`
![exit](charts/H032_donchian_breakout_crypto_major_1h_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.54, "cagr": 0.1299, "max_dd": -0.3641}, "vol_target_0.1": {"sharpe": 0.707, "cagr": 0.0854, "max_dd": -0.1359}, "vol_target_0.15": {"sharpe": 0.789, "cagr": 0.1344, "max_dd": -0.1662}, "vol_target_0.2": {"sharpe": 0.827, "cagr": 0.1765, "max_dd": -0.1891}, "dd_brake_0.1": {"sharpe": 0.347, "cagr": 0.0558, "max_dd": -0.2842}, "dd_brake_0.2": {"sharpe": 0.412, "cagr": 0.0797, "max_dd": -0.3294}, "equity_ma_1461": {"sharpe": 0.316, "cagr": 0.0503, "max_dd": -0.3504}, "equity_ma_4383": {"sharpe": 0.182, "cagr": 0.0107, "max_dd": -0.3962}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -27.3%, Sharpe -0.319, maks. düşüş -89.6%, MC P(≤−%50) 50.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| luna_2022 | +18.4% | -28.1% |
| ftx_2022 | -17.6% | -29.3% |
| aug_2024 | +6.6% | -22.7% |
| oct_2025 | -7.6% | -14.7% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/4 · -0.321 · -31% / (0.1, 0.2): 4/4 · -0.613 · -42% / (0.12, 0.25): 4/4 · -0.624 · -45% |
| Volatilite hedefi | ✅ geçti | 0.25: 4/4 · -0.113 · -68% / 0.35: 4/4 · -0.207 · -80% / 0.5: 3/4 · -0.188 · -87% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 2/4 · -0.188 · -75% / 60: 2/4 · -0.3 · -76% / 90: 2/4 · -0.351 · -73% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 2/4 · -0.391 · -91% / 0.05: 1/4 · -0.368 · -90% / 0.07: 1/4 · -0.319 · -90% |
| Piyasa çöküş bekçisi | ✅ geçti | 0.08: 4/4 · -0.044 · -84% / 0.1: 3/4 · -0.104 · -85% / 0.15: 3/4 · -0.212 · -88% |

## Walk-forward windows
- 2025-01-12 08:00:00 → 2025-03-14 04:00:00: IS 1.566 / OOS -0.876 — `donchian_breakout|entry=100,exit=20|f=none|x=signal_only|size=atr_risk0.005`
- 2025-03-14 05:00:00 → 2025-05-14 01:00:00: IS 1.061 / OOS -0.391 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only|size=atr_risk0.01`
- 2025-05-14 02:00:00 → 2025-07-13 22:00:00: IS 1.389 / OOS -0.963 — `donchian_breakout|entry=100,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2025-07-13 23:00:00 → 2025-09-12 19:00:00: IS 1.31 / OOS 1.499 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only|size=atr_risk0.01`
- 2025-09-12 20:00:00 → 2025-11-12 16:00:00: IS 1.626 / OOS 0.566 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only`
- 2025-11-12 17:00:00 → 2026-01-12 13:00:00: IS 1.135 / OOS -3.753 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-01-12 14:00:00 → 2026-03-14 10:00:00: IS 0.462 / OOS 0.385 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-03-14 11:00:00 → 2026-05-14 07:00:00: IS 0.672 / OOS -2.862 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-05-14 08:00:00 → 2026-07-14 04:00:00: IS 0.185 / OOS 1.904 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-07-14 05:00:00 → 2026-09-13 01:00:00: IS 0.639 / OOS 1.016 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-09-13 02:00:00 → 2026-11-12 22:00:00: IS 0.585 / OOS -2.331 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-11-12 23:00:00 → 2026-12-19 10:00:00: IS 0.425 / OOS 1.854 — `donchian_breakout|entry=20,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.2: Sharpe 0.246
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.246
- donchian_breakout|entry=55,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.2: Sharpe 0.168
- donchian_breakout|entry=55,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.168
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.005: Sharpe 0.14
- donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.121
- donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.2: Sharpe 0.121
- donchian_breakout|entry=55,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.005: Sharpe 0.08
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.02: Sharpe 0.078
- donchian_breakout|entry=100,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.069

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