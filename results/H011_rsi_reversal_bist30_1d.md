# H011 — rsi_reversal on bist30 [1d]  🟡 WATCH

- Kind: rule · Source: Wilder (1978) RSI; Connors (2009)
- For system: `bist_shock_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 445 (failed: 0)
- Final variant: `rsi_reversal|n=14,lo=30,exit=70|f=trend_sma200|x=signal_only`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 445 trials)
- OOS Sharpe (USD, excess of US T-bill) -1.0160710953415304 < 0.5
- OOS MaxDD -0.8786 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H011_rsi_reversal_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | 0.0764 | 0.4244 |
| vol | 0.0727 | 0.2647 |
| sharpe | 1.049 | 1.469785473458522 |
| sharpe_excess_rf | 0.741 | None |
| sortino | 1.271 | 2.167 |
| max_dd | -0.0656 | -0.3222 |
| max_dd_bars | 414 | 371 |
| calmar | 1.165 | 1.317 |
| ulcer | 0.0136 | 0.0891 |
| var95 | -0.0048 | -0.0241 |
| cvar95 | -0.0097 | -0.0377 |
| omega | 1.409 | 1.299 |
| tail_ratio | 1.295 | 1.085 |
| skew | 2.24 | -0.045 |
| kurtosis | 30.058 | 8.843 |
| hit_rate | 0.23 | 0.537 |
| turnover_ann | 0.92 | None |

- **Gate Sharpe (USD, excess of US T-bill): -1.0160710953415304**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 1.0 · Info ratio -1.313 · Beta 0.133 · Up/Down capture 0.139/0.122
- Sharpe with 2× costs: 1.0227788407493659 · Walk-forward efficiency: 0.603
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.0363, 'maxdd_p05': -0.1303, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': -0.01, '2017': 0.0, '2018': 1.3, '2019': 2.17, '2020': 2.52, '2021': 0.42, '2022': 2.79, '2023': 1.87, '2024': 0.44, '2025': 0.51, '2026': 0.08}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR -0.171 · Sharpe -0.898 · excess-rf Sharpe -1.016 · MaxDD -0.8786

![monthly](charts/H011_rsi_reversal_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.34, "ann_ret": 0.1005, "bars": 2075}, "bear": {"sharpe": 0.1, "ann_ret": 0.0067, "bars": 724}, "calm": {"sharpe": 0.78, "ann_ret": 0.046, "bars": 1462}, "stressed": {"sharpe": 1.29, "ann_ret": 0.1093, "bars": 1337}, "vix_lt_20": {"sharpe": 0.95, "ann_ret": 0.0616, "bars": 1950}, "vix_20_30": {"sharpe": 1.25, "ann_ret": 0.106, "bars": 695}, "vix_ge_30": {"sharpe": 1.24, "ann_ret": 0.127, "bars": 154}, "curve_inverted": {"sharpe": 1.18, "ann_ret": 0.127, "bars": 613}, "curve_normal": {"sharpe": 1.05, "ann_ret": 0.062, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0005, "1": 0.00034, "2": -9e-05, "3": 0.0005, "4": 0.00024}, "month": {"1": 0.0, "2": 0.0001, "3": 6e-05, "4": 0.00034, "5": 0.00033, "6": 0.00078, "7": 0.00072, "8": 0.00042, "9": 0.0002, "10": -0.00043, "11": 0.00109, "12": -0.0}}`

## Trades (OOS)
`{"n_trades": 30, "trades_per_year": 2.7, "win_rate": 0.867, "avg_trade": 0.1986, "median_trade": 0.2113, "avg_win": 0.2366, "avg_loss": -0.0478, "profit_factor": 32.177, "payoff": 4.95, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.84, "max_consec_losses": 4, "avg_bars": 41.2, "avg_bars_win": 44.5, "avg_bars_loss": 20.2, "avg_mfe": 0.2213, "avg_mae": -0.0639, "edge_ratio": 3.465, "exit_reasons": {"signal": 30}, "long_short": {"1": {"count": 30, "mean": 0.1986}}}`

## Robustness
- **delay**: `{"sharpe": 0.899, "sharpe_delayed_1bar": 0.852, "retained": 0.948}`
- **neighbourhood**: `{"neighbours": 10, "best_sharpe": 0.863, "neighbour_median": 0.494, "share_positive": 1.0, "stability": 0.572}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.872, "sharpe_median": 0.912}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.4321, "random_median_ann": 0.2932, "random_p95_ann": 0.3808, "trades_actual": 115, "p_value": 0.04}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0113, "maxdd_p95": -0.0183, "final_p05": 0.6348, "final_median": 0.6348, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 0.3884, "terminal_median": 1.0348, "maxdd_p05": -0.1587, "probability_drawdown_below_50pct": 0.0, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2015-12-16 00:00:00", "to": "2018-08-21 00:00:00", "n": 700, "block_return": 0.004855884200104097, "remaining_return": 1.2242799204277524}, {"from": "2018-08-22 00:00:00", "to": "2021-05-18 00:00:00", "n": 700, "block_return": 0.4692062211355603, "remaining_return": 0.5212845780236731}, {"from": "2021-05-20 00:00:00", "to": "2024-03-01 00:00:00", "n": 700, "block_return": 0.45084751302915205, "remaining_return": 0.5405345813933629}, {"from": "2024-03-04 00:00:00", "to": "2026-12-18 00:00:00", "n": 699, "block_return": 0.043481882579455074, "remaining_return": 1.1419449666197514}], "positive_remaining": 4, "worst_remaining_return": 0.5212845780236731, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 185, "mean": -0.0, "hit": 0.416, "t": -0.02, "per_bar": -5e-05}, "2": {"n": 185, "mean": -0.0019, "hit": 0.449, "t": -0.57, "per_bar": -0.00096}, "3": {"n": 185, "mean": 0.006, "hit": 0.53, "t": 1.59, "per_bar": 0.00199}, "5": {"n": 185, "mean": 0.0065, "hit": 0.541, "t": 1.46, "per_bar": 0.00129}, "10": {"n": 185, "mean": 0.018, "hit": 0.584, "t": 2.98, "per_bar": 0.0018}, "15": {"n": 185, "mean": 0.0212, "hit": 0.649, "t": 2.85, "per_bar": 0.00141}, "20": {"n": 185, "mean": 0.039, "hit": 0.649, "t": 4.58, "per_bar": 0.00195}, "40": {"n": 185, "mean": 0.0727, "hit": 0.611, "t": 5.56, "per_bar": 0.00182}, "60": {"n": 185, "mean": 0.0976, "hit": 0.638, "t": 5.47, "per_bar": 0.00163}, "best_holding_bars": 40}`
![hold](charts/H011_rsi_reversal_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 185, "mean": 0.0687, "hit": 0.5946, "per_bar": 0.0017, "t": 5.2636}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 185, "mean": 0.0518, "hit": 0.5946, "per_bar": 0.0014, "t": 5.0822}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 185, "mean": 0.0413, "hit": 0.627, "per_bar": 0.0014, "t": 4.9608}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 185, "mean": 0.0335, "hit": 0.6919, "per_bar": 0.0013, "t": 4.815}, {"stop": NaN, "target": 0.15, "max_hold": 20, "n": 185, "mean": 0.0304, "hit": 0.6595, "per_bar": 0.0017, "t": 4.222}]`
![exit](charts/H011_rsi_reversal_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.049, "cagr": 0.0764, "max_dd": -0.0656}, "vol_target_0.1": {"sharpe": 0.928, "cagr": 0.0666, "max_dd": -0.1035}, "vol_target_0.15": {"sharpe": 0.945, "cagr": 0.0886, "max_dd": -0.1186}, "vol_target_0.2": {"sharpe": 0.963, "cagr": 0.108, "max_dd": -0.1192}, "dd_brake_0.1": {"sharpe": 1.049, "cagr": 0.0764, "max_dd": -0.0656}, "dd_brake_0.2": {"sharpe": 1.049, "cagr": 0.0764, "max_dd": -0.0656}, "equity_ma_42": {"sharpe": 0.865, "cagr": 0.0521, "max_dd": -0.064}, "equity_ma_128": {"sharpe": 0.729, "cagr": 0.0471, "max_dd": -0.1203}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +3.6%, Sharpe 0.899, maks. düşüş -6.7%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -1.6% | -5.1% |
| lira_aug_2018 | -0.3% | -1.9% |
| covid_2020 | -0.4% | -5.4% |
| agbal_mar_2021 | -0.5% | -0.8% |
| lira_dec_2021 | +0.0% | 0.0% |
| earthquake_2023 | +3.4% | -2.5% |
| imamoglu_mar_2025 | -0.7% | -0.9% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 0/7 · 0.899 · -7% / (0.1, 0.2): 0/7 · 0.899 · -7% / (0.12, 0.25): 0/7 · 0.899 · -7% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 1/7 · 0.858 · -7% / 0.15: 0/7 · 0.88 · -7% / 0.25: 0/7 · 0.899 · -7% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/7 · -0.731 · -32% / 60: 2/7 · -0.499 · -24% / 90: 2/7 · -0.296 · -18% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/7 · 0.899 · -7% / 0.05: 0/7 · 0.899 · -7% / 0.07: 0/7 · 0.899 · -7% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/7 · 0.564 · -9% / 0.06: 1/7 · 0.75 · -7% / 0.08: 1/7 · 0.862 · -7% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.872 / OOS -0.132 — `rsi_reversal|n=21,lo=25,exit=60|f=none|x=signal_only|size=atr_risk0.02`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.839 / OOS 1.139 — `rsi_reversal|n=21,lo=25,exit=60|f=none|x=signal_only|size=atr_risk0.02`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 1.83 / OOS 0.0 — `rsi_reversal|n=28,lo=30,exit=70|f=none|x=signal_only`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.15 / OOS 3.97 — `rsi_reversal|n=14,lo=30,exit=70|f=none|x=signal_only`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 1.934 / OOS 1.661 — `rsi_reversal|n=21,lo=35,exit=70|f=none|x=signal_only`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.21 / OOS 2.063 — `rsi_reversal|n=28,lo=35,exit=70|f=regime_bench200|x=signal_only|size=atr_risk0.01`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.312 / OOS 1.28 — `rsi_reversal|n=21,lo=30,exit=70|f=none|x=signal_only|size=atr_risk0.005`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.379 / OOS 0.364 — `rsi_reversal|n=21,lo=30,exit=70|f=none|x=signal_only|size=atr_risk0.005`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 1.831 / OOS 0.489 — `rsi_reversal|n=14,lo=35,exit=70|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.592 / OOS 0.363 — `rsi_reversal|n=5,lo=10,exit=60|f=trend_sma200|x=signal_only|size=vol0.1`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.578 / OOS -0.259 — `rsi_reversal|n=5,lo=10,exit=60|f=trend_sma200|x=signal_only|size=vol0.1`
- 2026-07-16 00:00:00 → 2026-12-18 00:00:00: IS 1.337 / OOS 0.337 — `rsi_reversal|n=14,lo=30,exit=70|f=trend_sma200|x=signal_only`

## Best variants (full sample, reference only)
- rsi_reversal|n=21,lo=25,exit=70|f=none|x=signal_only|size=atr_risk0.02: Sharpe 1.121
- rsi_reversal|n=21,lo=25,exit=70|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.994
- rsi_reversal|n=14,lo=30,exit=70|f=none|x=signal_only: Sharpe 0.947
- rsi_reversal|n=28,lo=30,exit=70|f=none|x=signal_only|size=vol0.2: Sharpe 0.944
- rsi_reversal|n=28,lo=30,exit=70|f=none|x=signal_only|size=vol0.1: Sharpe 0.944
- rsi_reversal|n=21,lo=30,exit=70|f=none|x=signal_only: Sharpe 0.944
- rsi_reversal|n=21,lo=25,exit=70|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.924
- rsi_reversal|n=14,lo=35,exit=70|f=trend_sma200|x=signal_only: Sharpe 0.923
- rsi_reversal|n=28,lo=30,exit=70|f=none|x=signal_only: Sharpe 0.921
- rsi_reversal|n=21,lo=30,exit=70|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.912

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "PGSUS.IS"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).