# H029 — supertrend_flip on bist30 [1w]  ❌ REJECT

- Kind: rule · Source: Supertrend (ATR bands)
- For system: `bist_orderflow_quant`
- Data: 2010-01-01 00:00:00 → 2026-12-04 00:00:00 · 29 assets · 52.2 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 60 (failed: 0)
- Final variant: `supertrend_flip|cfg=(10, 2.0)|f=usdtry_calm|x=signal_only`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.094 < 0.5
- OOS MaxDD -0.6378 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H029_supertrend_flip_bist30_1w_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.92 | 12.92 |
| cagr | 0.2207 | 0.387 |
| vol | 0.2138 | 0.2674 |
| sharpe | 1.042 | 1.361 |
| sharpe_excess_rf | 0.952 | None |
| sortino | 1.493 | 2.19 |
| max_dd | -0.3209 | -0.3033 |
| max_dd_bars | 124 | 74 |
| calmar | 0.688 | 1.276 |
| ulcer | 0.1237 | 0.0815 |
| var95 | -0.0368 | -0.0521 |
| cvar95 | -0.0647 | -0.0761 |
| omega | 1.559 | 1.654 |
| tail_ratio | 1.468 | 1.223 |
| skew | -0.074 | -0.069 |
| kurtosis | 5.612 | 2.62 |
| hit_rate | 0.538 | 0.597 |
| turnover_ann | 3.06 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.094**
- Deflated Sharpe: **0.933** · PBO: **0.203** · Reality Check p: **1.0**
- PSR 1.0 · Info ratio -0.936 · Beta 0.661 · Up/Down capture 0.647/0.67
- Sharpe with 2× costs: 1.013 · Walk-forward efficiency: 0.708
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.1061, 'maxdd_p05': -0.4705, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 2.19, '2015': 0.04, '2016': -0.1, '2017': 3.34, '2018': -0.95, '2019': 0.86, '2020': 1.25, '2021': 1.54, '2022': 3.71, '2023': 0.92, '2024': 1.42, '2025': -0.81, '2026': 0.0}
- In USD: CAGR -0.0437 · Sharpe -0.024 · excess-rf Sharpe -0.094 · MaxDD -0.6378

![monthly](charts/H029_supertrend_flip_bist30_1w_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.81, "ann_ret": 0.4062, "bars": 492}, "bear": {"sharpe": -1.65, "ann_ret": -0.2706, "bars": 183}, "calm": {"sharpe": 2.05, "ann_ret": 0.3347, "bars": 357}, "stressed": {"sharpe": 0.38, "ann_ret": 0.0969, "bars": 318}, "vix_lt_20": {"sharpe": 1.08, "ann_ret": 0.2136, "bars": 488}, "vix_20_30": {"sharpe": 1.31, "ann_ret": 0.329, "bars": 156}, "vix_ge_30": {"sharpe": -0.66, "ann_ret": -0.1701, "bars": 31}, "curve_inverted": {"sharpe": 1.06, "ann_ret": 0.3109, "bars": 125}, "curve_normal": {"sharpe": 1.06, "ann_ret": 0.2026, "bars": 550}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"4": 0.00426}, "month": {"1": 0.00815, "2": -0.00027, "3": -0.00309, "4": 0.00813, "5": -0.00172, "6": 0.00743, "7": 0.00713, "8": 0.0025, "9": 0.00162, "10": 0.00083, "11": 0.01121, "12": 0.00963}}`

## Trades (OOS)
`{"n_trades": 74, "trades_per_year": 5.7, "win_rate": 0.216, "avg_trade": -0.0661, "median_trade": -0.1404, "avg_win": 0.2675, "avg_loss": -0.1582, "profit_factor": 0.467, "payoff": 1.691, "expectancy_r": null, "sqn": null, "kelly_fraction": -0.247, "max_consec_losses": 11, "avg_bars": 14.0, "avg_bars_win": 22.4, "avg_bars_loss": 11.7, "avg_mfe": 0.2217, "avg_mae": -0.1458, "edge_ratio": 1.521, "exit_reasons": {"signal": 74}, "long_short": {"1": {"count": 74, "mean": -0.0661}}}`

## Robustness
- **delay**: `{"sharpe": 0.483, "sharpe_delayed_1bar": 0.579, "retained": 1.199}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.475, "neighbour_median": 0.515, "share_positive": 1.0, "stability": 1.084}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.417, "sharpe_median": 0.481}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.172, "random_median_ann": 0.2614, "random_p95_ann": 0.3362, "trades_actual": 177, "p_value": 1.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.043, "maxdd_p95": -0.0673, "final_p05": 0.7547, "final_median": 0.7547, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 1.9241, "terminal_median": 9.3943, "maxdd_p05": -0.4679, "probability_drawdown_below_50pct": 0.033, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 208, "mean": -0.0006, "hit": 0.538, "t": -0.17, "per_bar": -0.00057}, "2": {"n": 208, "mean": 0.0051, "hit": 0.529, "t": 1.33, "per_bar": 0.00253}, "3": {"n": 208, "mean": 0.0084, "hit": 0.5, "t": 1.43, "per_bar": 0.0028}, "5": {"n": 208, "mean": 0.027, "hit": 0.562, "t": 3.54, "per_bar": 0.0054}, "10": {"n": 208, "mean": 0.0359, "hit": 0.596, "t": 3.13, "per_bar": 0.00359}, "15": {"n": 208, "mean": 0.0495, "hit": 0.5, "t": 3.28, "per_bar": 0.0033}, "20": {"n": 208, "mean": 0.068, "hit": 0.553, "t": 3.74, "per_bar": 0.0034}, "40": {"n": 208, "mean": 0.2051, "hit": 0.639, "t": 6.95, "per_bar": 0.00513}, "60": {"n": 208, "mean": 0.3864, "hit": 0.683, "t": 6.58, "per_bar": 0.00644}, "best_holding_bars": 40}`
![hold](charts/H029_supertrend_flip_bist30_1w_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 208, "mean": 0.2011, "hit": 0.6346, "per_bar": 0.005, "t": 6.8301}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 208, "mean": 0.0497, "hit": 0.8365, "per_bar": 0.0033, "t": 6.3783}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 208, "mean": 0.0859, "hit": 0.6587, "per_bar": 0.0029, "t": 6.368}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 208, "mean": 0.0652, "hit": 0.7548, "per_bar": 0.0031, "t": 6.351}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 208, "mean": 0.1051, "hit": 0.3942, "per_bar": 0.0044, "t": 3.9375}]`
![exit](charts/H029_supertrend_flip_bist30_1w_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.042, "cagr": 0.2207, "max_dd": -0.3209}, "vol_target_0.1": {"sharpe": 1.014, "cagr": 0.1208, "max_dd": -0.146}, "vol_target_0.15": {"sharpe": 0.991, "cagr": 0.1692, "max_dd": -0.2134}, "vol_target_0.2": {"sharpe": 1.005, "cagr": 0.2183, "max_dd": -0.2598}, "dd_brake_0.1": {"sharpe": 0.948, "cagr": 0.1804, "max_dd": -0.2752}, "dd_brake_0.2": {"sharpe": 1.05, "cagr": 0.2167, "max_dd": -0.2616}, "equity_ma_8": {"sharpe": 0.93, "cagr": 0.1648, "max_dd": -0.2144}, "equity_ma_26": {"sharpe": 0.872, "cagr": 0.1615, "max_dd": -0.2694}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +2.3%, Sharpe 0.483, maks. düşüş -14.0%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -8.6% | -8.2% |
| lira_aug_2018 | +0.0% | 0.0% |
| covid_2020 | -5.6% | -3.9% |
| agbal_mar_2021 | -0.5% | -0.4% |
| lira_dec_2021 | +0.8% | -1.0% |
| earthquake_2023 | -0.5% | -0.6% |
| imamoglu_mar_2025 | -1.3% | -0.1% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 1/7 · 0.356 · -15% / (0.1, 0.2): 0/7 · 0.42 · -16% / (0.12, 0.25): 0/7 · 0.436 · -14% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 1/7 · 0.48 · -14% / 0.15: 1/7 · 0.478 · -14% / 0.25: 0/7 · 0.483 · -14% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 2/7 · -0.09 · -21% / 60: 3/7 · 0.154 · -16% / 90: 3/7 · 0.24 · -15% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/7 · 0.483 · -14% / 0.05: 0/7 · 0.483 · -14% / 0.07: 0/7 · 0.483 · -14% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/7 · 0.148 · -25% / 0.06: 1/7 · 0.362 · -15% / 0.08: 1/7 · 0.425 · -16% |

## Walk-forward windows
- 2020-12-25 00:00:00 → 2021-06-18 00:00:00: IS 0.957 / OOS 1.862 — `supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2021-06-25 00:00:00 → 2021-12-17 00:00:00: IS 1.278 / OOS 2.939 — `supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2021-12-24 00:00:00 → 2022-06-17 00:00:00: IS 1.94 / OOS 1.112 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2022-06-24 00:00:00 → 2022-12-16 00:00:00: IS 1.925 / OOS 4.321 — `supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2022-12-23 00:00:00 → 2023-06-16 00:00:00: IS 2.536 / OOS 0.48 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2023-06-23 00:00:00 → 2023-12-15 00:00:00: IS 2.506 / OOS 2.885 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2023-12-22 00:00:00 → 2024-06-14 00:00:00: IS 2.253 / OOS 2.358 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only`
- 2024-06-21 00:00:00 → 2024-12-13 00:00:00: IS 2.846 / OOS -0.678 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2024-12-20 00:00:00 → 2025-06-13 00:00:00: IS 2.212 / OOS -1.139 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2025-06-20 00:00:00 → 2025-12-12 00:00:00: IS 1.684 / OOS 0.028 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only`
- 2025-12-19 00:00:00 → 2026-06-12 00:00:00: IS 1.266 / OOS -1.417 — `supertrend_flip|cfg=(10, 2.0)|f=usdtry_calm|x=signal_only|size=vol0.1`
- 2026-06-19 00:00:00 → 2026-12-04 00:00:00: IS 1.932 / OOS 0.0 — `supertrend_flip|cfg=(10, 2.0)|f=usdtry_calm|x=signal_only`

## Best variants (full sample, reference only)
- supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=atr_risk0.02: Sharpe 1.115
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=atr_risk0.02: Sharpe 1.111
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=atr_risk0.01: Sharpe 1.097
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.02: Sharpe 1.087
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only: Sharpe 1.067
- supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=atr_risk0.01: Sharpe 1.065
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only: Sharpe 1.062
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.01: Sharpe 1.052
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.02: Sharpe 1.026
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.025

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