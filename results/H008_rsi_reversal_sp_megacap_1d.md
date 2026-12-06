# H008 — rsi_reversal on sp_megacap [1d]  ❌ REJECT

- Kind: rule · Source: Wilder (1978) RSI; Connors (2009)
- For system: `us_f1_bot`
- Data: 2010-01-04 00:00:00 → 2026-12-04 00:00:00 · 30 assets · 251.7 bars/year · survivorship mask: True
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 370 (failed: 0)
- Final variant: `rsi_reversal|n=28,lo=35,exit=70|f=trend_sma200|x=signal_only|size=atr_risk0.005`

## Verdict reasons
- DSR 0.185 < 0.9 (luck not excluded after 370 trials)
- OOS Sharpe (excess of T-bill) 0.322 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H008_rsi_reversal_sp_megacap_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.89 | 12.89 |
| cagr | 0.0507 | 0.1999 |
| vol | 0.1147 | 0.1624 |
| sharpe | 0.489 | 1.204 |
| sharpe_excess_rf | 0.322 | None |
| sortino | 0.464 | 1.734 |
| max_dd | -0.3192 | -0.279 |
| max_dd_bars | 422 | 314 |
| calmar | 0.159 | 0.716 |
| ulcer | 0.0365 | 0.0442 |
| var95 | -0.0068 | -0.0148 |
| cvar95 | -0.0164 | -0.0242 |
| omega | 1.181 | 1.26 |
| tail_ratio | 1.202 | 0.968 |
| skew | -0.509 | -0.292 |
| kurtosis | 60.607 | 15.342 |
| hit_rate | 0.358 | 0.563 |
| turnover_ann | 5.02 | None |

- **Gate Sharpe (excess of T-bill): 0.322**
- Deflated Sharpe: **0.185** · PBO: **0.181** · Reality Check p: **0.998**
- PSR 0.958 · Info ratio -1.117 · Beta 0.454 · Up/Down capture 0.328/0.339
- Sharpe with 2× costs: 0.467 · Walk-forward efficiency: 0.285
- Bootstrap: {'p_sharpe_pos': 0.982, 'cagr_p05': 0.006, 'maxdd_p05': -0.4262, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 0.83, '2015': -0.31, '2016': 1.65, '2017': 3.38, '2018': 0.95, '2019': 0.92, '2020': 0.21, '2021': 1.5, '2022': 0.0, '2023': 0.76, '2024': 0.51, '2025': 1.97, '2026': 1.78}

![monthly](charts/H008_rsi_reversal_sp_megacap_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.04, "ann_ret": 0.0839, "bars": 2727}, "bear": {"sharpe": -0.41, "ann_ret": -0.0911, "bars": 516}, "calm": {"sharpe": 0.87, "ann_ret": 0.0486, "bars": 1688}, "stressed": {"sharpe": 0.41, "ann_ret": 0.0642, "bars": 1555}, "vix_lt_20": {"sharpe": 1.8, "ann_ret": 0.1109, "bars": 2353}, "vix_20_30": {"sharpe": -0.35, "ann_ret": -0.0368, "bars": 731}, "vix_ge_30": {"sharpe": -0.82, "ann_ret": -0.3278, "bars": 159}, "curve_inverted": {"sharpe": -0.12, "ann_ret": -0.0052, "bars": 614}, "curve_normal": {"sharpe": 0.56, "ann_ret": 0.0704, "bars": 2629}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00028, "1": 0.00061, "2": 0.00016, "3": 6e-05, "4": 1e-05}, "month": {"1": -4e-05, "2": 0.00022, "3": -0.00012, "4": 0.00067, "5": 6e-05, "6": 0.00021, "7": 0.00045, "8": 0.00035, "9": 7e-05, "10": -0.00038, "11": 0.00111, "12": 0.00013}}`

## Trades (OOS)
`{"n_trades": 292, "trades_per_year": 22.7, "win_rate": 0.842, "avg_trade": 0.0302, "median_trade": 0.0248, "avg_win": 0.0422, "avg_loss": -0.0343, "profit_factor": 6.58, "payoff": 1.23, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.714, "max_consec_losses": 4, "avg_bars": 17.6, "avg_bars_win": 14.5, "avg_bars_loss": 33.9, "avg_mfe": 0.0423, "avg_mae": -0.0399, "edge_ratio": 1.061, "exit_reasons": {"signal": 292}, "long_short": {"1": {"count": 292, "mean": 0.0302}}}`

## Robustness
- **delay**: `{"sharpe": 0.714, "sharpe_delayed_1bar": 0.746, "retained": 1.045}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.688, "neighbour_median": 0.9, "share_positive": 1.0, "stability": 1.308}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.532, "sharpe_median": 0.725}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.2645, "random_median_ann": 0.2034, "random_p95_ann": 0.2478, "trades_actual": 27, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0125, "maxdd_p95": -0.0125, "final_p05": 1.241, "final_median": 1.241, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.1084, "terminal_median": 0.6345, "maxdd_p05": -0.4501, "probability_drawdown_below_50pct": 0.02, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 31, "mean": -0.0103, "hit": 0.323, "t": -3.08, "per_bar": -0.01033}, "2": {"n": 31, "mean": 0.0015, "hit": 0.645, "t": 0.32, "per_bar": 0.00074}, "3": {"n": 31, "mean": 0.0019, "hit": 0.613, "t": 0.32, "per_bar": 0.00065}, "5": {"n": 31, "mean": -0.0002, "hit": 0.613, "t": -0.02, "per_bar": -5e-05}, "10": {"n": 31, "mean": 0.0036, "hit": 0.645, "t": 0.22, "per_bar": 0.00036}, "15": {"n": 31, "mean": -0.003, "hit": 0.645, "t": -0.14, "per_bar": -0.0002}, "20": {"n": 31, "mean": 0.0242, "hit": 0.645, "t": 1.5, "per_bar": 0.00121}, "40": {"n": 31, "mean": 0.0468, "hit": 0.677, "t": 2.2, "per_bar": 0.00117}, "60": {"n": 31, "mean": 0.0568, "hit": 0.806, "t": 3.12, "per_bar": 0.00095}, "best_holding_bars": 60}`
![hold](charts/H008_rsi_reversal_sp_megacap_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.15, "max_hold": 40, "n": 31, "mean": 0.0434, "hit": 0.6774, "per_bar": 0.0012, "t": 2.3313}, {"stop": NaN, "target": 0.05, "max_hold": 40, "n": 31, "mean": 0.0237, "hit": 0.8065, "per_bar": 0.0014, "t": 2.2501}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 31, "mean": 0.0458, "hit": 0.6774, "per_bar": 0.0011, "t": 2.1916}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 31, "mean": 0.0428, "hit": 0.6774, "per_bar": 0.0011, "t": 2.1725}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 31, "mean": 0.0302, "hit": 0.6774, "per_bar": 0.0011, "t": 1.8947}]`
![exit](charts/H008_rsi_reversal_sp_megacap_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.489, "cagr": 0.0507, "max_dd": -0.3192}, "vol_target_0.1": {"sharpe": 0.735, "cagr": 0.059, "max_dd": -0.2401}, "vol_target_0.15": {"sharpe": 0.655, "cagr": 0.0683, "max_dd": -0.3131}, "vol_target_0.2": {"sharpe": 0.601, "cagr": 0.0728, "max_dd": -0.3657}, "dd_brake_0.1": {"sharpe": 0.503, "cagr": 0.04, "max_dd": -0.2529}, "dd_brake_0.2": {"sharpe": 0.426, "cagr": 0.0396, "max_dd": -0.3225}, "equity_ma_41": {"sharpe": 0.524, "cagr": 0.0292, "max_dd": -0.1699}, "equity_ma_125": {"sharpe": 0.71, "cagr": 0.039, "max_dd": -0.1538}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +5.3%, Sharpe 0.714, maks. düşüş -23.1%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | -2.8% | -6.1% |
| china_2015 | -0.5% | -1.0% |
| q4_2018 | -1.8% | -1.9% |
| covid_2020 | -15.5% | -21.2% |
| bear_2022 | -6.0% | -6.8% |
| tariff_apr_2025 | -0.2% | -1.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/6 · 0.866 · -16% / (0.1, 0.2): 1/6 · 0.782 · -19% / (0.12, 0.25): 1/6 · 0.78 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/6 · 1.01 · -10% / 0.15: 1/6 · 0.943 · -13% / 0.25: 1/6 · 0.832 · -17% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.531 · -8% / 60: 4/6 · 0.619 · -9% / 90: 5/6 · 0.626 · -10% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.672 · -25% / 0.05: 0/6 · 0.598 · -36% / 0.07: 0/6 · 0.677 · -27% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 2/6 · 0.654 · -28% / 0.06: 0/6 · 0.588 · -35% / 0.08: 0/6 · 0.631 · -33% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 1.192 / OOS 2.106 — `rsi_reversal|n=9,lo=10,exit=60|f=regime_bench200|x=signal_only|size=atr_risk0.005`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.461 / OOS 0.0 — `rsi_reversal|n=9,lo=10,exit=60|f=regime_bench200|x=signal_only|size=atr_risk0.005`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 1.461 / OOS 0.0 — `rsi_reversal|n=9,lo=10,exit=60|f=regime_bench200|x=signal_only|size=atr_risk0.005`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 1.01 / OOS 0.0 — `rsi_reversal|n=9,lo=10,exit=70|f=regime_bench200|x=signal_only`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 1.01 / OOS 1.068 — `rsi_reversal|n=9,lo=10,exit=70|f=regime_bench200|x=signal_only`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 1.591 / OOS 0.0 — `rsi_reversal|n=21,lo=30,exit=60|f=trend_sma200|x=signal_only|size=vol0.1`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 1.997 / OOS 0.0 — `rsi_reversal|n=28,lo=35,exit=60|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 1.997 / OOS 0.0 — `rsi_reversal|n=28,lo=35,exit=60|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 1.647 / OOS 2.665 — `rsi_reversal|n=5,lo=10,exit=70|f=trend_sma200|x=signal_only|size=atr_risk0.02`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 2.164 / OOS 0.972 — `rsi_reversal|n=21,lo=25,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.005`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 2.0 / OOS 1.246 — `rsi_reversal|n=9,lo=35,exit=70|f=regime_bench200|x=signal_only|size=vol0.1`
- 2026-06-18 00:00:00 → 2026-12-04 00:00:00: IS 2.179 / OOS 3.033 — `rsi_reversal|n=28,lo=35,exit=70|f=trend_sma200|x=signal_only|size=atr_risk0.005`

## Best variants (full sample, reference only)
- rsi_reversal|n=7,lo=30,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.02: Sharpe 1.055
- rsi_reversal|n=7,lo=30,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.01: Sharpe 1.051
- rsi_reversal|n=14,lo=35,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.02: Sharpe 1.035
- rsi_reversal|n=7,lo=30,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.005: Sharpe 1.017
- rsi_reversal|n=9,lo=35,exit=60|f=regime_bench200|x=signal_only|size=atr_risk0.01: Sharpe 1.015
- rsi_reversal|n=9,lo=35,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.005: Sharpe 1.004
- rsi_reversal|n=14,lo=35,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.01: Sharpe 1.001
- rsi_reversal|n=9,lo=35,exit=70|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 1.0
- rsi_reversal|n=21,lo=35,exit=70|f=regime_bench200|x=signal_only|size=vol0.2: Sharpe 0.995
- rsi_reversal|n=21,lo=35,exit=70|f=regime_bench200|x=signal_only|size=vol0.1: Sharpe 0.995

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