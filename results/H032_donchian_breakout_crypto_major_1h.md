# H032 — donchian_breakout on crypto_major [1h]  ❌ REJECT

- Kind: rule · Source: Turtle / Donchian
- For system: `karma_perp_bot`
- Data: 2022-01-01 00:00:00 → 2026-12-05 13:00:00 · 10 assets · 8766.2 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 56 (failed: 0)
- Final variant: `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`

## Verdict reasons
- OOS too short (2.9y < 3.0y)
- DSR 0.328 < 0.9 (luck not excluded after 56 trials)
- OOS Sharpe (excess of T-bill) 0.317 < 0.5
- bootstrap P(SR>0) 0.783 < 0.85
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H032_donchian_breakout_crypto_major_1h_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 2.9 | 2.9 |
| cagr | 0.0964 | -0.2406 |
| vol | 0.3192 | 0.6753 |
| sharpe | 0.448 | -0.069 |
| sharpe_excess_rf | 0.317 | None |
| sortino | 0.466 | -0.094 |
| max_dd | -0.3657 | -0.82 |
| max_dd_bars | 16092 | 17438 |
| calmar | 0.264 | -0.293 |
| ulcer | 0.2162 | 0.4607 |
| var95 | -0.0031 | -0.0106 |
| cvar95 | -0.008 | -0.0178 |
| omega | 1.028 | 0.998 |
| tail_ratio | 1.029 | 0.969 |
| skew | 1.436 | -0.542 |
| kurtosis | 87.032 | 14.074 |
| hit_rate | 0.327 | 0.51 |
| turnover_ann | 96.37 | None |

- **Gate Sharpe (excess of T-bill): 0.317**
- Deflated Sharpe: **0.328** · PBO: **0.25** · Reality Check p: **0.746**
- PSR 0.778 · Info ratio 0.248 · Beta -0.028 · Up/Down capture 0.006/-0.001
- Sharpe with 2× costs: 0.115 · Walk-forward efficiency: 0.526
- Bootstrap: {'p_sharpe_pos': 0.783, 'cagr_p05': -0.1434, 'maxdd_p05': -0.5542, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2024': 1.09, '2025': 0.03, '2026': 0.23}

![monthly](charts/H032_donchian_breakout_crypto_major_1h_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.43, "ann_ret": 0.1496, "bars": 17667}, "bear": {"sharpe": 0.55, "ann_ret": 0.1275, "bars": 7713}, "calm": {"sharpe": 1.92, "ann_ret": 0.6106, "bars": 11864}, "stressed": {"sharpe": -0.83, "ann_ret": -0.2677, "bars": 13516}, "vix_lt_20": {"sharpe": 0.54, "ann_ret": 0.1748, "bars": 20278}, "vix_20_30": {"sharpe": -0.01, "ann_ret": -0.0027, "bars": 4526}, "vix_ge_30": {"sharpe": 0.38, "ann_ret": 0.1632, "bars": 576}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -4e-05, "1": -9e-05, "2": 2e-05, "3": 5e-05, "4": 0.0001, "5": 3e-05, "6": 3e-05}, "month": {"1": 1e-05, "2": -2e-05, "3": -1e-05, "4": -5e-05, "5": -4e-05, "6": 6e-05, "7": 5e-05, "8": 1e-05, "9": -3e-05, "10": -1e-05, "11": 0.00024, "12": -1e-05}, "hour": {"0": 8e-05, "1": 0.00019, "2": -5e-05, "3": -1e-05, "4": 9e-05, "5": -0.00013, "6": 5e-05, "7": -9e-05, "8": 6e-05, "9": -2e-05, "10": 5e-05, "11": -0.00014, "12": 4e-05, "13": 0.0, "14": -8e-05, "15": -2e-05, "16": 0.00013, "17": 0.0001, "18": 7e-05, "19": -0.00014, "20": -5e-05, "21": -5e-05, "22": 0.00022, "23": 8e-05}}`

## Trades (OOS)
`{"n_trades": 1604, "trades_per_year": 554.0, "win_rate": 0.35, "avg_trade": 0.002, "median_trade": -0.0115, "avg_win": 0.053, "avg_loss": -0.0254, "profit_factor": 1.122, "payoff": 2.086, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.038, "max_consec_losses": 24, "avg_bars": 37.3, "avg_bars_win": 61.9, "avg_bars_loss": 24.1, "avg_mfe": 0.0523, "avg_mae": -0.0246, "edge_ratio": 2.129, "exit_reasons": {"signal": 1604}, "long_short": {"-1": {"count": 892, "mean": -0.0005}, "1": {"count": 712, "mean": 0.0051}}}`

## Robustness
- **delay**: `{"sharpe": 0.175, "sharpe_delayed_1bar": 0.183, "retained": 1.047}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.175, "neighbour_median": 0.103, "share_positive": 0.5, "stability": 0.591}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.04, "sharpe_median": 0.012}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.1512, "random_median_ann": -0.4475, "random_p95_ann": -0.1385, "trades_actual": 3441, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0322, "maxdd_p95": -0.0501, "final_p05": 0.2257, "final_median": 0.2257, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.6731, "terminal_median": -0.1899, "maxdd_p05": -0.7424, "probability_drawdown_below_50pct": 0.478, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 5839, "mean": -0.0, "hit": 0.453, "t": -0.14, "per_bar": -2e-05}, "2": {"n": 5839, "mean": -0.0002, "hit": 0.447, "t": -0.84, "per_bar": -9e-05}, "3": {"n": 5839, "mean": -0.0, "hit": 0.447, "t": -0.06, "per_bar": -0.0}, "5": {"n": 5839, "mean": 0.0006, "hit": 0.469, "t": 1.77, "per_bar": 0.00011}, "10": {"n": 5839, "mean": 0.0012, "hit": 0.474, "t": 2.67, "per_bar": 0.00012}, "15": {"n": 5839, "mean": 0.0031, "hit": 0.493, "t": 5.73, "per_bar": 0.0002}, "20": {"n": 5839, "mean": 0.0041, "hit": 0.493, "t": 6.65, "per_bar": 0.00021}, "40": {"n": 5839, "mean": 0.0063, "hit": 0.473, "t": 7.33, "per_bar": 0.00016}, "60": {"n": 5839, "mean": 0.0105, "hit": 0.495, "t": 9.7, "per_bar": 0.00017}, "best_holding_bars": 60}`
![hold](charts/H032_donchian_breakout_crypto_major_1h_hold.png)
- Event study short: `{"1": {"n": 7388, "mean": -0.0003, "hit": 0.433, "t": -1.8, "per_bar": -0.00028}, "2": {"n": 7385, "mean": -0.0001, "hit": 0.444, "t": -0.45, "per_bar": -5e-05}, "3": {"n": 7385, "mean": -0.0002, "hit": 0.449, "t": -0.79, "per_bar": -6e-05}, "5": {"n": 7385, "mean": 0.0002, "hit": 0.463, "t": 0.57, "per_bar": 3e-05}, "10": {"n": 7385, "mean": 0.001, "hit": 0.476, "t": 2.56, "per_bar": 0.0001}, "15": {"n": 7385, "mean": 0.0002, "hit": 0.467, "t": 0.52, "per_bar": 2e-05}, "20": {"n": 7367, "mean": 0.0001, "hit": 0.476, "t": 0.15, "per_bar": 0.0}, "40": {"n": 7358, "mean": 0.0018, "hit": 0.489, "t": 2.43, "per_bar": 4e-05}, "60": {"n": 7326, "mean": 0.0011, "hit": 0.49, "t": 1.23, "per_bar": 2e-05}, "best_holding_bars": 10}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 5839, "mean": 0.0044, "hit": 0.4537, "per_bar": 0.0001, "t": 5.1761}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 5839, "mean": 0.0041, "hit": 0.4533, "per_bar": 0.0001, "t": 4.7665}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 5839, "mean": 0.0035, "hit": 0.4552, "per_bar": 0.0001, "t": 4.5088}, {"stop": NaN, "target": 0.25, "max_hold": 20, "n": 5839, "mean": 0.0021, "hit": 0.4641, "per_bar": 0.0001, "t": 3.4184}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 5839, "mean": 0.0029, "hit": 0.4504, "per_bar": 0.0001, "t": 3.3274}]`
![exit](charts/H032_donchian_breakout_crypto_major_1h_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.448, "cagr": 0.0964, "max_dd": -0.3657}, "vol_target_0.1": {"sharpe": 0.291, "cagr": 0.0292, "max_dd": -0.2068}, "vol_target_0.15": {"sharpe": 0.414, "cagr": 0.0594, "max_dd": -0.2656}, "vol_target_0.2": {"sharpe": 0.504, "cagr": 0.092, "max_dd": -0.3087}, "dd_brake_0.1": {"sharpe": 0.36, "cagr": 0.0584, "max_dd": -0.2883}, "dd_brake_0.2": {"sharpe": 0.307, "cagr": 0.0475, "max_dd": -0.3509}, "equity_ma_1461": {"sharpe": 0.177, "cagr": 0.0123, "max_dd": -0.3838}, "equity_ma_4383": {"sharpe": 0.1, "cagr": -0.0114, "max_dd": -0.4156}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +0.9%, Sharpe 0.175, maks. düşüş -15.4%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| luna_2022 | +4.2% | -2.2% |
| ftx_2022 | -0.1% | -2.4% |
| aug_2024 | +1.5% | -2.5% |
| oct_2025 | -0.1% | -0.7% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/4 · 0.117 · -12% / (0.1, 0.2): 1/4 · 0.085 · -13% / (0.12, 0.25): 1/4 · 0.061 · -14% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 0/4 · 0.175 · -15% / 0.35: 0/4 · 0.175 · -15% / 0.5: 0/4 · 0.175 · -15% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 0/4 · -1.802 · -42% / 60: 1/4 · -1.198 · -31% / 90: 1/4 · -0.853 · -22% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 0/4 · 0.175 · -15% / 0.05: 0/4 · 0.175 · -15% / 0.07: 0/4 · 0.175 · -15% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 2/4 · 0.17 · -15% / 0.1: 2/4 · 0.108 · -15% / 0.15: 1/4 · 0.225 · -15% |

## Walk-forward windows
- 2025-01-12 08:00:00 → 2025-03-14 04:00:00: IS 1.502 / OOS -0.91 — `donchian_breakout|entry=100,exit=20|f=none|x=signal_only|size=atr_risk0.005`
- 2025-03-14 05:00:00 → 2025-05-14 01:00:00: IS 1.084 / OOS -0.39 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only|size=atr_risk0.01`
- 2025-05-14 02:00:00 → 2025-07-13 22:00:00: IS 1.45 / OOS -0.989 — `donchian_breakout|entry=100,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2025-07-13 23:00:00 → 2025-09-12 19:00:00: IS 1.336 / OOS 1.587 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only|size=atr_risk0.01`
- 2025-09-12 20:00:00 → 2025-11-12 16:00:00: IS 1.654 / OOS 0.497 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only`
- 2025-11-12 17:00:00 → 2026-01-12 13:00:00: IS 1.132 / OOS -3.862 — `donchian_breakout|entry=55,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-01-12 14:00:00 → 2026-03-14 10:00:00: IS 0.447 / OOS -0.614 — `donchian_breakout|entry=100,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-03-14 11:00:00 → 2026-05-14 07:00:00: IS 0.702 / OOS -2.744 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-05-14 08:00:00 → 2026-07-14 04:00:00: IS 0.23 / OOS 0.363 — `donchian_breakout|entry=55,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.005`
- 2026-07-14 05:00:00 → 2026-09-13 01:00:00: IS 0.705 / OOS 0.871 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-09-13 02:00:00 → 2026-11-12 22:00:00: IS 0.621 / OOS -2.447 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2026-11-12 23:00:00 → 2026-12-05 13:00:00: IS 0.328 / OOS 6.874 — `donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1`

## Best variants (full sample, reference only)
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.2: Sharpe 0.323
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.323
- donchian_breakout|entry=55,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.2: Sharpe 0.215
- donchian_breakout|entry=55,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.215
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.005: Sharpe 0.191
- donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.175
- donchian_breakout|entry=40,exit=20|f=htf_week_sma10|x=signal_only|size=vol0.2: Sharpe 0.175
- donchian_breakout|entry=100,exit=20|f=htf_week_sma10|x=signal_only|size=atr_risk0.02: Sharpe 0.14
- donchian_breakout|entry=100,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.1: Sharpe 0.126
- donchian_breakout|entry=100,exit=10|f=htf_week_sma10|x=signal_only|size=vol0.2: Sharpe 0.126

## Current targets / signals
```json
{
 "positions": {
  "BTC/USDT": -0.022,
  "ETH/USDT": -0.019,
  "SOL/USDT": -0.0186,
  "BNB/USDT": -0.0183,
  "XRP/USDT": -0.0221,
  "ADA/USDT": -0.0183,
  "DOGE/USDT": -0.0186,
  "AVAX/USDT": -0.0187,
  "LINK/USDT": -0.0167,
  "DOT/USDT": -0.0149
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).