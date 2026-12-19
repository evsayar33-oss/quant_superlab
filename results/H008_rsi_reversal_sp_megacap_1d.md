# H008 — rsi_reversal on sp_megacap [1d]  🟡 WATCH

- Kind: rule · Source: Wilder (1978) RSI; Connors (2009)
- For system: `us_f1_bot`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 30 assets · 251.7 bars/year · survivorship mask: True
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 370 (failed: 0)
- Final variant: `rsi_reversal|n=28,lo=35,exit=70|f=trend_sma200|x=signal_only|size=atr_risk0.005`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 370 trials)
- OOS Sharpe (excess of T-bill) 0.3194199276493445 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H008_rsi_reversal_sp_megacap_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.91 | 12.91 |
| cagr | 0.0504 | 0.1956 |
| vol | 0.1146 | 0.1624 |
| sharpe | 0.487 | 1.181772811404372 |
| sharpe_excess_rf | 0.319 | None |
| sortino | 0.459 | 1.7 |
| max_dd | -0.3192 | -0.279 |
| max_dd_bars | 422 | 314 |
| calmar | 0.158 | 0.701 |
| ulcer | 0.0365 | 0.0443 |
| var95 | -0.0068 | -0.0148 |
| cvar95 | -0.0164 | -0.0242 |
| omega | 1.18 | 1.254 |
| tail_ratio | 1.204 | 0.966 |
| skew | -0.509 | -0.29 |
| kurtosis | 60.739 | 15.305 |
| hit_rate | 0.358 | 0.562 |
| turnover_ann | 5.01 | None |

- **Gate Sharpe (excess of T-bill): 0.3194199276493445**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.957 · Info ratio -1.091 · Beta 0.454 · Up/Down capture 0.328/0.337
- Sharpe with 2× costs: 0.46471837240663105 · Walk-forward efficiency: 0.284
- Bootstrap: {'p_sharpe_pos': 0.992, 'cagr_p05': 0.0065, 'maxdd_p05': -0.4171, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 0.83, '2015': -0.31, '2016': 1.65, '2017': 3.38, '2018': 0.95, '2019': 0.92, '2020': 0.21, '2021': 1.5, '2022': 0.0, '2023': 0.76, '2024': 0.51, '2025': 1.97, '2026': 1.6}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H008_rsi_reversal_sp_megacap_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.04, "ann_ret": 0.0839, "bars": 2727}, "bear": {"sharpe": -0.42, "ann_ret": -0.0912, "bars": 523}, "calm": {"sharpe": 0.87, "ann_ret": 0.0486, "bars": 1688}, "stressed": {"sharpe": 0.41, "ann_ret": 0.0635, "bars": 1562}, "vix_lt_20": {"sharpe": 1.8, "ann_ret": 0.1109, "bars": 2353}, "vix_20_30": {"sharpe": -0.36, "ann_ret": -0.0374, "bars": 738}, "vix_ge_30": {"sharpe": -0.82, "ann_ret": -0.3279, "bars": 159}, "curve_inverted": {"sharpe": -0.12, "ann_ret": -0.0052, "bars": 614}, "curve_normal": {"sharpe": 0.56, "ann_ret": 0.07, "bars": 2636}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00028, "1": 0.0006, "2": 0.00016, "3": 5e-05, "4": 1e-05}, "month": {"1": -4e-05, "2": 0.00022, "3": -0.00012, "4": 0.00067, "5": 6e-05, "6": 0.00021, "7": 0.00045, "8": 0.00035, "9": 7e-05, "10": -0.00038, "11": 0.00111, "12": 0.00011}}`

## Trades (OOS)
`{"n_trades": 292, "trades_per_year": 22.6, "win_rate": 0.842, "avg_trade": 0.0302, "median_trade": 0.0248, "avg_win": 0.0422, "avg_loss": -0.0343, "profit_factor": 6.58, "payoff": 1.23, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.714, "max_consec_losses": 4, "avg_bars": 17.6, "avg_bars_win": 14.5, "avg_bars_loss": 33.9, "avg_mfe": 0.0423, "avg_mae": -0.0399, "edge_ratio": 1.061, "exit_reasons": {"signal": 292}, "long_short": {"1": {"count": 292, "mean": 0.0302}}}`

## Robustness
- **delay**: `{"sharpe": 0.712, "sharpe_delayed_1bar": 0.744, "retained": 1.045}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.686, "neighbour_median": 0.891, "share_positive": 1.0, "stability": 1.3}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.683, "sharpe_median": 0.726}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.2639, "random_median_ann": 0.1989, "random_p95_ann": 0.2748, "trades_actual": 27, "p_value": 0.08}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0125, "maxdd_p95": -0.0125, "final_p05": 1.241, "final_median": 1.241, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.0772, "terminal_median": 0.6375, "maxdd_p05": -0.4405, "probability_drawdown_below_50pct": 0.022, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2014-01-14 00:00:00", "to": "2017-04-05 00:00:00", "n": 813, "block_return": 0.2635489059572762, "remaining_return": 0.49312957421666237}, {"from": "2017-04-06 00:00:00", "to": "2020-06-29 00:00:00", "n": 813, "block_return": 0.1620534126936425, "remaining_return": 0.6235417575003512}, {"from": "2020-06-30 00:00:00", "to": "2023-09-20 00:00:00", "n": 812, "block_return": 0.12374484349083835, "remaining_return": 0.6788884513082073}, {"from": "2023-09-21 00:00:00", "to": "2026-12-15 00:00:00", "n": 812, "block_return": 0.14341449964638095, "remaining_return": 0.6500072725484866}], "positive_remaining": 4, "worst_remaining_return": 0.49312957421666237, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 31, "mean": -0.0103, "hit": 0.29, "t": -3.08, "per_bar": -0.01033}, "2": {"n": 31, "mean": 0.0015, "hit": 0.645, "t": 0.32, "per_bar": 0.00074}, "3": {"n": 31, "mean": 0.0019, "hit": 0.613, "t": 0.32, "per_bar": 0.00065}, "5": {"n": 31, "mean": -0.0002, "hit": 0.613, "t": -0.02, "per_bar": -5e-05}, "10": {"n": 31, "mean": 0.0036, "hit": 0.645, "t": 0.22, "per_bar": 0.00036}, "15": {"n": 31, "mean": -0.003, "hit": 0.645, "t": -0.14, "per_bar": -0.0002}, "20": {"n": 31, "mean": 0.0242, "hit": 0.645, "t": 1.5, "per_bar": 0.00121}, "40": {"n": 31, "mean": 0.0468, "hit": 0.677, "t": 2.2, "per_bar": 0.00117}, "60": {"n": 31, "mean": 0.0568, "hit": 0.806, "t": 3.12, "per_bar": 0.00095}, "best_holding_bars": 60}`
![hold](charts/H008_rsi_reversal_sp_megacap_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.15, "max_hold": 40, "n": 31, "mean": 0.0434, "hit": 0.6774, "per_bar": 0.0012, "t": 2.3313}, {"stop": NaN, "target": 0.05, "max_hold": 40, "n": 31, "mean": 0.0237, "hit": 0.8065, "per_bar": 0.0014, "t": 2.2501}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 31, "mean": 0.0458, "hit": 0.6774, "per_bar": 0.0011, "t": 2.1916}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 31, "mean": 0.0428, "hit": 0.6774, "per_bar": 0.0011, "t": 2.1725}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 31, "mean": 0.0302, "hit": 0.6774, "per_bar": 0.0011, "t": 1.8947}]`
![exit](charts/H008_rsi_reversal_sp_megacap_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.487, "cagr": 0.0504, "max_dd": -0.3192}, "vol_target_0.1": {"sharpe": 0.729, "cagr": 0.0584, "max_dd": -0.2401}, "vol_target_0.15": {"sharpe": 0.65, "cagr": 0.0677, "max_dd": -0.3131}, "vol_target_0.2": {"sharpe": 0.597, "cagr": 0.0722, "max_dd": -0.3657}, "dd_brake_0.1": {"sharpe": 0.499, "cagr": 0.0396, "max_dd": -0.2529}, "dd_brake_0.2": {"sharpe": 0.423, "cagr": 0.0393, "max_dd": -0.3225}, "equity_ma_41": {"sharpe": 0.519, "cagr": 0.0289, "max_dd": -0.1699}, "equity_ma_125": {"sharpe": 0.705, "cagr": 0.0387, "max_dd": -0.1538}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +5.3%, Sharpe 0.712, maks. düşüş -23.1%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | -2.8% | -6.1% |
| china_2015 | -0.5% | -1.0% |
| q4_2018 | -1.8% | -1.9% |
| covid_2020 | -15.5% | -21.2% |
| bear_2022 | -6.0% | -6.9% |
| tariff_apr_2025 | -0.2% | -1.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/6 · 0.863 · -16% / (0.1, 0.2): 1/6 · 0.78 · -19% / (0.12, 0.25): 1/6 · 0.778 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/6 · 1.007 · -10% / 0.15: 1/6 · 0.941 · -13% / 0.25: 1/6 · 0.829 · -17% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.528 · -8% / 60: 4/6 · 0.613 · -9% / 90: 5/6 · 0.624 · -10% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.67 · -25% / 0.05: 0/6 · 0.596 · -36% / 0.07: 0/6 · 0.675 · -27% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 2/6 · 0.652 · -28% / 0.06: 0/6 · 0.586 · -35% / 0.08: 0/6 · 0.629 · -33% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 1.192 / OOS 2.106 — `rsi_reversal|n=9,lo=10,exit=60|f=regime_bench200|x=signal_only|size=atr_risk0.005`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.462 / OOS 0.0 — `rsi_reversal|n=9,lo=10,exit=60|f=regime_bench200|x=signal_only|size=atr_risk0.005`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 1.462 / OOS 0.0 — `rsi_reversal|n=9,lo=10,exit=60|f=regime_bench200|x=signal_only|size=atr_risk0.005`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 1.01 / OOS 0.0 — `rsi_reversal|n=9,lo=10,exit=70|f=regime_bench200|x=signal_only`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 1.01 / OOS 1.068 — `rsi_reversal|n=9,lo=10,exit=70|f=regime_bench200|x=signal_only`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 1.591 / OOS 0.0 — `rsi_reversal|n=21,lo=30,exit=60|f=trend_sma200|x=signal_only|size=vol0.1`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 1.997 / OOS 0.0 — `rsi_reversal|n=28,lo=35,exit=60|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 1.997 / OOS 0.0 — `rsi_reversal|n=28,lo=35,exit=60|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 1.647 / OOS 2.666 — `rsi_reversal|n=5,lo=10,exit=70|f=trend_sma200|x=signal_only|size=atr_risk0.02`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 2.164 / OOS 0.972 — `rsi_reversal|n=21,lo=25,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.005`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 2.0 / OOS 1.246 — `rsi_reversal|n=9,lo=35,exit=70|f=regime_bench200|x=signal_only|size=vol0.1`
- 2026-06-18 00:00:00 → 2026-12-15 00:00:00: IS 2.179 / OOS 2.476 — `rsi_reversal|n=28,lo=35,exit=70|f=trend_sma200|x=signal_only|size=atr_risk0.005`

## Best variants (full sample, reference only)
- rsi_reversal|n=7,lo=30,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.02: Sharpe 1.068
- rsi_reversal|n=7,lo=30,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.01: Sharpe 1.055
- rsi_reversal|n=14,lo=35,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.02: Sharpe 1.041
- rsi_reversal|n=9,lo=35,exit=60|f=regime_bench200|x=signal_only|size=atr_risk0.01: Sharpe 1.014
- rsi_reversal|n=14,lo=35,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.01: Sharpe 1.009
- rsi_reversal|n=7,lo=30,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.005: Sharpe 1.009
- rsi_reversal|n=9,lo=35,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.005: Sharpe 1.004
- rsi_reversal|n=21,lo=35,exit=70|f=regime_bench200|x=signal_only|size=vol0.1: Sharpe 0.999
- rsi_reversal|n=21,lo=35,exit=70|f=regime_bench200|x=signal_only|size=vol0.2: Sharpe 0.999
- rsi_reversal|n=9,lo=35,exit=70|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.993

## Current targets / signals
```json
{
 "positions": {
  "MA": 0.0672
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).