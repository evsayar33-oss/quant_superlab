# H014 — donchian_breakout on bist30 [1d]  🟡 WATCH

- Kind: rule · Source: Turtle / Donchian
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 74 (failed: 0)
- Final variant: `donchian_breakout|entry=40,exit=10|f=volume_confirm|x=signal_only|size=atr_risk0.005`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) 0.23557846343275232 < 0.5
- OOS MaxDD -0.5826 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H014_donchian_breakout_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | 0.3629 | 0.4244 |
| vol | 0.2296 | 0.2647 |
| sharpe | 1.464 | 1.469785473458522 |
| sharpe_excess_rf | 1.367 | None |
| sortino | 1.976 | 2.167 |
| max_dd | -0.318 | -0.3222 |
| max_dd_bars | 383 | 371 |
| calmar | 1.141 | 1.317 |
| ulcer | 0.0972 | 0.0891 |
| var95 | -0.0182 | -0.0241 |
| cvar95 | -0.0355 | -0.0377 |
| omega | 1.348 | 1.299 |
| tail_ratio | 1.312 | 1.085 |
| skew | -0.574 | -0.045 |
| kurtosis | 9.065 | 8.843 |
| hit_rate | 0.514 | 0.537 |
| turnover_ann | 6.98 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.23557846343275232**
- Deflated Sharpe: **0.9999380810601534** · PBO: **0.33007069059271343** · Reality Check p: **0.9740518962075848**
- PSR 1.0 · Info ratio -0.299 · Beta 0.655 · Up/Down capture 0.663/0.603
- Sharpe with 2× costs: 1.403481872566648 · Walk-forward efficiency: 0.902
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.1928, 'maxdd_p05': -0.4564, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.5, '2017': 3.79, '2018': -0.8, '2019': 1.37, '2020': 1.81, '2021': 1.96, '2022': 4.06, '2023': 0.38, '2024': 1.44, '2025': 0.02, '2026': -0.32}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR 0.0497 · Sharpe 0.315 · excess-rf Sharpe 0.236 · MaxDD -0.5826

![monthly](charts/H014_donchian_breakout_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.15, "ann_ret": 0.5371, "bars": 2075}, "bear": {"sharpe": -1.59, "ann_ret": -0.2392, "bars": 724}, "calm": {"sharpe": 2.54, "ann_ret": 0.448, "bars": 1462}, "stressed": {"sharpe": 0.77, "ann_ret": 0.2142, "bars": 1337}, "vix_lt_20": {"sharpe": 1.66, "ann_ret": 0.3275, "bars": 1950}, "vix_20_30": {"sharpe": 1.61, "ann_ret": 0.4468, "bars": 695}, "vix_ge_30": {"sharpe": -0.15, "ann_ret": -0.0504, "bars": 154}, "curve_inverted": {"sharpe": 0.9, "ann_ret": 0.2398, "bars": 613}, "curve_normal": {"sharpe": 1.67, "ann_ret": 0.3634, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00236, "1": 0.00045, "2": 0.00077, "3": 0.00175, "4": 0.00123}, "month": {"1": 0.00219, "2": 0.00194, "3": -0.00038, "4": 0.00134, "5": 0.00013, "6": 0.00204, "7": 0.00177, "8": 0.00165, "9": -0.00064, "10": 0.00044, "11": 0.00268, "12": 0.0026}}`

## Trades (OOS)
`{"n_trades": 431, "trades_per_year": 39.4, "win_rate": 0.425, "avg_trade": 0.0413, "median_trade": -0.0315, "avg_win": 0.2216, "avg_loss": -0.0918, "profit_factor": 1.781, "payoff": 2.414, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.186, "max_consec_losses": 14, "avg_bars": 39.5, "avg_bars_win": 63.7, "avg_bars_loss": 21.6, "avg_mfe": 0.2294, "avg_mae": -0.0794, "edge_ratio": 2.889, "exit_reasons": {"signal": 431}, "long_short": {"1": {"count": 431, "mean": 0.0413}}}`

## Robustness
- **delay**: `{"sharpe": 1.055, "sharpe_delayed_1bar": 1.07, "retained": 1.014}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 1.049, "neighbour_median": 1.003, "share_positive": 1.0, "stability": 0.955}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.01, "sharpe_median": 1.064}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.3465, "random_median_ann": 0.2906, "random_p95_ann": 0.3526, "trades_actual": 829, "p_value": 0.08}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0835, "maxdd_p95": -0.123, "final_p05": 18.847, "final_median": 18.847, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 4.0701, "terminal_median": 20.0707, "maxdd_p05": -0.5096, "probability_drawdown_below_50pct": 0.062, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2015-12-16 00:00:00", "to": "2018-08-21 00:00:00", "n": 700, "block_return": 0.8912970645736477, "remaining_return": 14.590213955565831}, {"from": "2018-08-22 00:00:00", "to": "2021-05-18 00:00:00", "n": 700, "block_return": 1.4706014969656502, "remaining_return": 10.934634511656624}, {"from": "2021-05-20 00:00:00", "to": "2024-03-01 00:00:00", "n": 700, "block_return": 5.431462690005328, "remaining_return": 3.584606536870439}, {"from": "2024-03-04 00:00:00", "to": "2026-12-18 00:00:00", "n": 699, "block_return": -0.01884048342453566, "remaining_return": 29.0519185638138}], "positive_remaining": 4, "worst_remaining_return": 3.584606536870439, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 5030, "mean": -0.0006, "hit": 0.391, "t": -1.62, "per_bar": -0.00058}, "2": {"n": 5030, "mean": 0.0014, "hit": 0.486, "t": 2.66, "per_bar": 0.00071}, "3": {"n": 5030, "mean": 0.0033, "hit": 0.521, "t": 4.79, "per_bar": 0.00108}, "5": {"n": 5029, "mean": 0.0069, "hit": 0.539, "t": 7.68, "per_bar": 0.00138}, "10": {"n": 5027, "mean": 0.0163, "hit": 0.558, "t": 12.54, "per_bar": 0.00163}, "15": {"n": 5027, "mean": 0.0267, "hit": 0.578, "t": 16.89, "per_bar": 0.00178}, "20": {"n": 5027, "mean": 0.0366, "hit": 0.589, "t": 20.17, "per_bar": 0.00183}, "40": {"n": 5018, "mean": 0.07, "hit": 0.616, "t": 25.08, "per_bar": 0.00175}, "60": {"n": 5018, "mean": 0.0975, "hit": 0.626, "t": 28.03, "per_bar": 0.00162}, "best_holding_bars": 60}`
![hold](charts/H014_donchian_breakout_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 5030, "mean": 0.0522, "hit": 0.6165, "per_bar": 0.0015, "t": 25.2629}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 5030, "mean": 0.0658, "hit": 0.6085, "per_bar": 0.0016, "t": 23.6235}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 5030, "mean": 0.038, "hit": 0.6441, "per_bar": 0.0012, "t": 22.5408}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 5030, "mean": 0.0434, "hit": 0.5688, "per_bar": 0.0015, "t": 21.5876}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 5030, "mean": 0.0555, "hit": 0.5571, "per_bar": 0.0017, "t": 20.2948}]`
![exit](charts/H014_donchian_breakout_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.464, "cagr": 0.3629, "max_dd": -0.318}, "vol_target_0.1": {"sharpe": 1.513, "cagr": 0.1736, "max_dd": -0.1783}, "vol_target_0.15": {"sharpe": 1.535, "cagr": 0.2662, "max_dd": -0.2577}, "vol_target_0.2": {"sharpe": 1.531, "cagr": 0.3521, "max_dd": -0.3274}, "dd_brake_0.1": {"sharpe": 1.436, "cagr": 0.307, "max_dd": -0.2471}, "dd_brake_0.2": {"sharpe": 1.448, "cagr": 0.3453, "max_dd": -0.3249}, "equity_ma_42": {"sharpe": 1.554, "cagr": 0.3335, "max_dd": -0.3194}, "equity_ma_128": {"sharpe": 1.429, "cagr": 0.3223, "max_dd": -0.2458}, "best_by_calmar": "equity_ma_128"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +15.8%, Sharpe 1.055, maks. düşüş -26.7%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -6.2% | -9.8% |
| lira_aug_2018 | +1.1% | -3.9% |
| covid_2020 | -8.0% | -8.0% |
| agbal_mar_2021 | -8.9% | -9.3% |
| lira_dec_2021 | +14.7% | -16.8% |
| earthquake_2023 | +2.4% | -1.5% |
| imamoglu_mar_2025 | -10.5% | -11.7% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/7 · 0.954 · -20% / (0.1, 0.2): 5/7 · 0.884 · -22% / (0.12, 0.25): 5/7 · 0.915 · -25% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/7 · 0.914 · -22% / 0.15: 5/7 · 1.003 · -24% / 0.25: 2/7 · 1.069 · -25% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · 0.945 · -26% / 60: 5/7 · 1.103 · -20% / 90: 5/7 · 1.174 · -20% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/7 · 1.027 · -27% / 0.05: 2/7 · 1.074 · -27% / 0.07: 0/7 · 1.055 · -27% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 2/7 · 0.967 · -29% / 0.06: 2/7 · 1.052 · -26% / 0.08: 1/7 · 1.043 · -27% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.328 / OOS 2.621 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.511 / OOS 3.679 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.248 / OOS 1.957 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.497 / OOS 5.222 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.848 / OOS -0.428 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.5 / OOS 2.572 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.563 / OOS 3.191 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.744 / OOS -0.829 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.155 / OOS -0.528 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.961 / OOS 1.137 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.118 / OOS 0.105 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2026-07-16 00:00:00 → 2026-12-18 00:00:00: IS 1.18 / OOS -1.785 — `donchian_breakout|entry=40,exit=10|f=volume_confirm|x=signal_only|size=atr_risk0.005`

## Best variants (full sample, reference only)
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only: Sharpe 1.255
- donchian_breakout|entry=20,exit=20|f=none|x=signal_only: Sharpe 1.243
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.02: Sharpe 1.239
- donchian_breakout|entry=100,exit=20|f=none|x=signal_only|size=atr_risk0.02: Sharpe 1.215
- donchian_breakout|entry=40,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.02: Sharpe 1.209
- donchian_breakout|entry=20,exit=10|f=volume_confirm|x=signal_only: Sharpe 1.187
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only|size=vol0.1: Sharpe 1.182
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only|size=vol0.2: Sharpe 1.182
- donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=vol0.1: Sharpe 1.179
- donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=vol0.2: Sharpe 1.179

## Current targets / signals
```json
{
 "positions": {
  "THYAO.IS": 0.0888,
  "TOASO.IS": 0.0578,
  "PGSUS.IS": 0.0749
 },
 "entry_long_next_open": [
  "PGSUS.IS"
 ],
 "exit_long_next_open": [
  "ARCLK.IS"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).