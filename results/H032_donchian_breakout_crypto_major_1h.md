# H032 — donchian_breakout on crypto_major [1h]  ❌ REJECT

- Kind: rule · Source: Turtle / Donchian
- For system: `karma_perp_bot`
- Data: 2022-01-01 00:00:00 → 2026-12-02 09:00:00 · 10 assets · 8766.2 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 56 (failed: 0)
- Final variant: `donchian_breakout|entry=20,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- OOS too short (2.89y < 3.0y)
- DSR 0.367 < 0.9 (luck not excluded after 56 trials)
- OOS Sharpe (excess of T-bill) 0.358 < 0.5
- bootstrap P(SR>0) 0.809 < 0.85
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H032_donchian_breakout_crypto_major_1h_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 2.89 | 2.89 |
| cagr | 0.1103 | -0.1662 |
| vol | 0.3105 | 0.6718 |
| sharpe | 0.492 | 0.066 |
| sharpe_excess_rf | 0.358 | None |
| sortino | 0.524 | 0.091 |
| max_dd | -0.3657 | -0.7786 |
| max_dd_bars | 16016 | 17362 |
| calmar | 0.302 | -0.213 |
| ulcer | 0.2104 | 0.4595 |
| var95 | -0.0029 | -0.0105 |
| cvar95 | -0.0076 | -0.0177 |
| omega | 1.032 | 1.002 |
| tail_ratio | 1.042 | 0.974 |
| skew | 1.318 | -0.491 |
| kurtosis | 95.777 | 13.829 |
| hit_rate | 0.329 | 0.51 |
| turnover_ann | 90.82 | None |

- **Gate Sharpe (excess of T-bill): 0.358**
- Deflated Sharpe: **0.367** · PBO: **0.279** · Reality Check p: **0.818**
- PSR 0.799 · Info ratio 0.144 · Beta -0.019 · Up/Down capture 0.014/0.007
- Sharpe with 2× costs: 0.17 · Walk-forward efficiency: 0.571
- Bootstrap: {'p_sharpe_pos': 0.809, 'cagr_p05': -0.1255, 'maxdd_p05': -0.5216, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2024': 1.1, '2025': 0.04, '2026': 0.45}

![monthly](charts/H032_donchian_breakout_crypto_major_1h_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.44, "ann_ret": 0.1531, "bars": 17667}, "bear": {"sharpe": 0.82, "ann_ret": 0.1518, "bars": 7637}, "calm": {"sharpe": 2.05, "ann_ret": 0.64, "bars": 11864}, "stressed": {"sharpe": -0.9, "ann_ret": -0.2775, "bars": 13440}, "vix_lt_20": {"sharpe": 0.55, "ann_ret": 0.1685, "bars": 20216}, "vix_20_30": {"sharpe": 0.44, "ann_ret": 0.1314, "bars": 4512}, "vix_ge_30": {"sharpe": -0.48, "ann_ret": -0.2367, "bars": 576}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -2e-05, "1": -0.00011, "2": 1e-05, "3": 4e-05, "4": 0.00011, "5": 6e-05, "6": 3e-05}, "month": {"1": 1e-05, "2": -2e-05, "3": -1e-05, "4": -5e-05, "5": -1e-05, "6": 2e-05, "7": 6e-05, "8": 1e-05, "9": -3e-05, "10": -1e-05, "11": 0.00027, "12": -5e-05}, "hour": {"0": 0.00012, "1": 0.00019, "2": -0.00011, "3": 3e-05, "4": 9e-05, "5": -0.0001, "6": 0.0, "7": -4e-05, "8": 2e-05, "9": -2e-05, "10": 2e-05, "11": -0.00016, "12": 5e-05, "13": -3e-05, "14": -7e-05, "15": 3e-05, "16": 0.00017, "17": 6e-05, "18": 5e-05, "19": -0.00014, "20": 2e-05, "21": -3e-05, "22": 0.00019, "23": 7e-05}}`

## Trades (OOS)
`{"n_trades": 1616, "trades_per_year": 559.8, "win_rate": 0.351, "avg_trade": 0.0021, "median_trade": -0.0111, "avg_win": 0.0528, "avg_loss": -0.0253, "profit_factor": 1.13, "payoff": 2.092, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.041, "max_consec_losses": 24, "avg_bars": 37.8, "avg_bars_win": 61.9, "avg_bars_loss": 24.7, "avg_mfe": 0.0521, "avg_mae": -0.0246, "edge_ratio": 2.119, "exit_reasons": {"signal": 1616}, "long_short": {"-1": {"count": 896, "mean": -0.0}, "1": {"count": 720, "mean": 0.0048}}}`

## Robustness
- **delay**: `{"sharpe": -0.332, "sharpe_delayed_1bar": -0.226, "retained": null}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": -0.332, "neighbour_median": -0.141, "share_positive": 0.333, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.57, "sharpe_median": -0.4}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.2484, "random_median_ann": -0.7461, "random_p95_ann": -0.4889, "trades_actual": 3977, "p_value": 0.04}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.3866, "maxdd_p95": -0.5356, "final_p05": 1.4429, "final_median": 1.4429, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.6462, "terminal_median": -0.1514, "maxdd_p05": -0.7239, "probability_drawdown_below_50pct": 0.444, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 9058, "mean": -0.0, "hit": 0.446, "t": -0.34, "per_bar": -4e-05}, "2": {"n": 9058, "mean": -0.0001, "hit": 0.448, "t": -0.39, "per_bar": -3e-05}, "3": {"n": 9058, "mean": 0.0001, "hit": 0.451, "t": 0.42, "per_bar": 3e-05}, "5": {"n": 9058, "mean": 0.0005, "hit": 0.464, "t": 2.0, "per_bar": 9e-05}, "10": {"n": 9058, "mean": 0.0007, "hit": 0.471, "t": 2.0, "per_bar": 7e-05}, "15": {"n": 9058, "mean": 0.0017, "hit": 0.484, "t": 4.3, "per_bar": 0.00011}, "20": {"n": 9058, "mean": 0.0025, "hit": 0.482, "t": 5.37, "per_bar": 0.00012}, "40": {"n": 9058, "mean": 0.0043, "hit": 0.473, "t": 6.61, "per_bar": 0.00011}, "60": {"n": 9058, "mean": 0.0075, "hit": 0.483, "t": 9.21, "per_bar": 0.00013}, "best_holding_bars": 60}`
![hold](charts/H032_donchian_breakout_crypto_major_1h_hold.png)
- Event study short: `{"1": {"n": 11254, "mean": -0.0002, "hit": 0.436, "t": -1.76, "per_bar": -0.00021}, "2": {"n": 11254, "mean": -0.0002, "hit": 0.441, "t": -1.3, "per_bar": -0.0001}, "3": {"n": 11254, "mean": -0.0003, "hit": 0.446, "t": -1.66, "per_bar": -0.0001}, "5": {"n": 11254, "mean": -0.0, "hit": 0.461, "t": -0.22, "per_bar": -1e-05}, "10": {"n": 11252, "mean": 0.0, "hit": 0.472, "t": 0.05, "per_bar": 0.0}, "15": {"n": 11249, "mean": -0.0007, "hit": 0.467, "t": -2.04, "per_bar": -5e-05}, "20": {"n": 11249, "mean": -0.0009, "hit": 0.477, "t": -2.36, "per_bar": -5e-05}, "40": {"n": 11247, "mean": 0.0002, "hit": 0.488, "t": 0.41, "per_bar": 1e-05}, "60": {"n": 11247, "mean": -0.0001, "hit": 0.493, "t": -0.22, "per_bar": -0.0}, "best_holding_bars": 40}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 9058, "mean": 0.0023, "hit": 0.4525, "per_bar": 0.0001, "t": 3.5172}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 9058, "mean": 0.0021, "hit": 0.4523, "per_bar": 0.0001, "t": 3.2259}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 9058, "mean": 0.0016, "hit": 0.4536, "per_bar": 0.0, "t": 2.6604}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 9058, "mean": 0.0012, "hit": 0.4504, "per_bar": 0.0, "t": 1.848}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 9058, "mean": 0.001, "hit": 0.4502, "per_bar": 0.0, "t": 1.57}]`
![exit](charts/H032_donchian_breakout_crypto_major_1h_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.492, "cagr": 0.1103, "max_dd": -0.3657}, "vol_target_0.1": {"sharpe": 0.595, "cagr": 0.0688, "max_dd": -0.1367}, "vol_target_0.15": {"sharpe": 0.696, "cagr": 0.1131, "max_dd": -0.168}, "vol_target_0.2": {"sharpe": 0.746, "cagr": 0.1513, "max_dd": -0.1874}, "dd_brake_0.1": {"sharpe": 0.349, "cagr": 0.0554, "max_dd": -0.2858}, "dd_brake_0.2": {"sharpe": 0.416, "cagr": 0.079, "max_dd": -0.3202}, "equity_ma_1461": {"sharpe": 0.221, "cagr": 0.0243, "max_dd": -0.3653}, "equity_ma_4383": {"sharpe": 0.179, "cagr": 0.0113, "max_dd": -0.3689}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -27.6%, Sharpe -0.332, maks. düşüş -89.3%, MC P(≤−%50) 48.5%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| luna_2022 | +18.6% | -28.3% |
| ftx_2022 | -19.3% | -30.5% |
| aug_2024 | +8.6% | -21.8% |
| oct_2025 | -7.8% | -14.7% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/4 · -0.355 · -32% / (0.1, 0.2): 4/4 · -0.579 · -41% / (0.12, 0.25): 4/4 · -0.625 · -45% |
| Volatilite hedefi | ✅ geçti | 0.25: 4/4 · -0.12 · -68% / 0.35: 4/4 · -0.219 · -80% / 0.5: 3/4 · -0.212 · -87% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 2/4 · -0.26 · -76% / 60: 2/4 · -0.426 · -78% / 90: 2/4 · -0.171 · -60% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 2/4 · -0.391 · -90% / 0.05: 1/4 · -0.394 · -90% / 0.07: 0/4 · -0.333 · -90% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 4/4 · -0.025 · -85% / 0.1: 3/4 · -0.082 · -85% / 0.15: 2/4 · -0.246 · -88% |

## Walk-forward windows
- 2025-01-12 08:00:00 → 2025-03-14 04:00:00: IS 1.519 / OOS -0.909 — `donchian_breakout|entry=100,exit=20|f=none|x=signal_only|size=atr_risk0.005`
- 2025-03-14 05:00:00 → 2025-05-14 01:00:00: IS 1.082 / OOS -0.386 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only|size=atr_risk0.01`
- 2025-05-14 02:00:00 → 2025-07-13 22:00:00: IS 1.421 / OOS -0.875 — `donchian_breakout|entry=100,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2025-07-13 23:00:00 → 2025-09-12 19:00:00: IS 1.335 / OOS 1.594 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only|size=atr_risk0.01`
- 2025-09-12 20:00:00 → 2025-11-12 16:00:00: IS 1.667 / OOS 0.564 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only`
- 2025-11-12 17:00:00 → 2026-01-12 13:00:00: IS 1.15 / OOS -3.844 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-01-12 14:00:00 → 2026-03-14 10:00:00: IS 0.48 / OOS -0.52 — `donchian_breakout|entry=100,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-03-14 11:00:00 → 2026-05-14 07:00:00: IS 0.688 / OOS -2.907 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-05-14 08:00:00 → 2026-07-14 04:00:00: IS 0.192 / OOS 2.015 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-07-14 05:00:00 → 2026-09-13 01:00:00: IS 0.671 / OOS 1.075 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-09-13 02:00:00 → 2026-11-12 22:00:00: IS 0.611 / OOS -2.386 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-11-12 23:00:00 → 2026-12-02 09:00:00: IS 0.377 / OOS 2.298 — `donchian_breakout|entry=20,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.2: Sharpe 0.195
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.195
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.005: Sharpe 0.106
- donchian_breakout|entry=55,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.095
- donchian_breakout|entry=55,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.2: Sharpe 0.095
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.02: Sharpe 0.057
- donchian_breakout|entry=55,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.005: Sharpe 0.043
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.01: Sharpe 0.037
- donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.2: Sharpe 0.032
- donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.032

## Current targets / signals
```json
{
 "positions": {
  "ADA/USDT": -0.25,
  "AVAX/USDT": -0.25,
  "LINK/USDT": -0.25
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "XRP/USDT"
 ],
 "entry_short_next_open": [
  "XRP/USDT"
 ]
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).