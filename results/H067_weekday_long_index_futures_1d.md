# H067 — weekday_long on index_futures [1d]  ❌ REJECT

- Kind: rule · Source: French (1980) 'Stock returns and the weekend effect'; Gibbons & Hess (1981): returns differ by weekday
- For system: `research_only`
- Data: 2000-09-18 00:00:00 → 2026-12-02 00:00:00 · 5 assets · 252.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0001, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 30 (failed: 0)
- Final variant: `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- DSR 0.011 < 0.9 (luck not excluded after 30 trials)
- OOS Sharpe (excess of T-bill) -0.31 < 0.5
- bootstrap P(SR>0) 0.459 < 0.85
- only 52% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H067_weekday_long_index_futures_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 22.18 | 22.18 |
| cagr | -0.0033 | 0.0948 |
| vol | 0.0614 | 0.1937 |
| sharpe | -0.024 | 0.565 |
| sharpe_excess_rf | -0.31 | None |
| sortino | -0.438 | 0.794 |
| max_dd | -0.3541 | -0.5558 |
| max_dd_bars | 5543 | 1372 |
| calmar | -0.009 | 0.171 |
| ulcer | 0.1848 | 0.1404 |
| var95 | -0.0043 | -0.0178 |
| cvar95 | -0.01 | -0.0293 |
| omega | 0.992 | 1.114 |
| tail_ratio | 1.105 | 0.949 |
| skew | 0.042 | -0.089 |
| kurtosis | 35.367 | 13.689 |
| hit_rate | 0.173 | 0.544 |
| turnover_ann | 85.55 | None |

- **Gate Sharpe (excess of T-bill): -0.31**
- Deflated Sharpe: **0.011** · PBO: **0.31** · Reality Check p: **1.0**
- PSR 0.455 · Info ratio -0.62 · Beta 0.124 · Up/Down capture 0.142/0.16
- Sharpe with 2× costs: -0.58 · Walk-forward efficiency: -0.051
- Bootstrap: {'p_sharpe_pos': 0.459, 'cagr_p05': -0.0244, 'maxdd_p05': -0.5009, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2004': 0.94, '2005': -1.68, '2006': -1.54, '2007': 1.4, '2008': -1.8, '2009': 0.29, '2010': -1.03, '2011': 0.96, '2012': -1.05, '2013': 0.54, '2014': 0.89, '2015': -1.41, '2016': -0.19, '2017': -0.06, '2018': 0.08, '2019': 0.29, '2020': -0.19, '2021': -1.1, '2022': -1.14, '2023': 2.2, '2024': 0.46, '2025': 1.34, '2026': 2.44}

![monthly](charts/H067_weekday_long_index_futures_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.37, "ann_ret": 0.0182, "bars": 4377}, "bear": {"sharpe": -0.78, "ann_ret": -0.0717, "bars": 1227}, "calm": {"sharpe": -0.19, "ann_ret": -0.0084, "bars": 2916}, "stressed": {"sharpe": 0.08, "ann_ret": 0.006, "bars": 2688}, "vix_lt_20": {"sharpe": 0.67, "ann_ret": 0.0289, "bars": 3818}, "vix_20_30": {"sharpe": -0.6, "ann_ret": -0.0448, "bars": 1336}, "vix_ge_30": {"sharpe": -1.07, "ann_ret": -0.1303, "bars": 450}, "curve_inverted": {"sharpe": 0.75, "ann_ret": 0.0331, "bars": 813}, "curve_normal": {"sharpe": -0.11, "ann_ret": -0.0073, "bars": 4791}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0002, "1": -1e-05, "2": -3e-05, "3": -0.00015, "4": -2e-05}, "month": {"1": 0.00012, "2": 0.00028, "3": -0.00024, "4": -0.0001, "5": -0.00019, "6": -0.00015, "7": 0.00017, "8": 5e-05, "9": -0.00013, "10": 8e-05, "11": -7e-05, "12": 0.00014}}`

## Trades (OOS)
`{"n_trades": 4941, "trades_per_year": 222.8, "win_rate": 0.537, "avg_trade": 0.0006, "median_trade": 0.0008, "avg_win": 0.0085, "avg_loss": -0.0085, "profit_factor": 1.154, "payoff": 0.996, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.072, "max_consec_losses": 23, "avg_bars": 1.0, "avg_bars_win": 1.0, "avg_bars_loss": 1.0, "avg_mfe": 0.0082, "avg_mae": -0.0083, "edge_ratio": 0.996, "exit_reasons": {"signal": 4941}, "long_short": {"1": {"count": 4941, "mean": 0.0006}}}`

## Robustness
- **delay**: `{"sharpe": -0.015, "sharpe_delayed_1bar": -0.181, "retained": null}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": -0.015, "neighbour_median": -0.365, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.048, "sharpe_median": -0.024}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.0056, "random_median_ann": 0.0286, "random_p95_ann": 0.0515, "trades_actual": 5211, "p_value": 1.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0708, "maxdd_p95": -0.1053, "final_p05": 1.3654, "final_median": 1.3654, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.9613, "terminal_median": -0.6572, "maxdd_p05": -0.9619, "probability_drawdown_below_50pct": 0.673, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 5224, "mean": 0.0007, "hit": 0.548, "t": 3.77, "per_bar": 0.00071}, "2": {"n": 5224, "mean": 0.0016, "hit": 0.556, "t": 6.65, "per_bar": 0.00081}, "3": {"n": 5224, "mean": 0.0019, "hit": 0.562, "t": 6.41, "per_bar": 0.00065}, "5": {"n": 5219, "mean": 0.0022, "hit": 0.562, "t": 5.48, "per_bar": 0.00043}, "10": {"n": 5214, "mean": 0.0038, "hit": 0.585, "t": 7.14, "per_bar": 0.00038}, "15": {"n": 5209, "mean": 0.0055, "hit": 0.604, "t": 8.25, "per_bar": 0.00037}, "20": {"n": 5204, "mean": 0.0072, "hit": 0.618, "t": 9.39, "per_bar": 0.00036}, "40": {"n": 5184, "mean": 0.0156, "hit": 0.637, "t": 14.91, "per_bar": 0.00039}, "60": {"n": 5164, "mean": 0.0226, "hit": 0.651, "t": 17.64, "per_bar": 0.00038}, "best_holding_bars": 60}`
![hold](charts/H067_weekday_long_index_futures_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.15, "max_hold": 40, "n": 5224, "mean": 0.0143, "hit": 0.6323, "per_bar": 0.0004, "t": 14.2171}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 5224, "mean": 0.0146, "hit": 0.6306, "per_bar": 0.0004, "t": 14.0319}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 5224, "mean": 0.0144, "hit": 0.6306, "per_bar": 0.0004, "t": 14.0211}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 5224, "mean": 0.0133, "hit": 0.6382, "per_bar": 0.0004, "t": 13.9661}, {"stop": NaN, "target": 0.05, "max_hold": 40, "n": 5224, "mean": 0.0106, "hit": 0.6941, "per_bar": 0.0004, "t": 13.3468}]`
![exit](charts/H067_weekday_long_index_futures_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.024, "cagr": -0.0033, "max_dd": -0.3541}, "vol_target_0.1": {"sharpe": -0.034, "cagr": -0.0081, "max_dd": -0.573}, "vol_target_0.15": {"sharpe": -0.055, "cagr": -0.0124, "max_dd": -0.6286}, "vol_target_0.2": {"sharpe": -0.043, "cagr": -0.012, "max_dd": -0.6276}, "dd_brake_0.1": {"sharpe": -0.142, "cagr": -0.0057, "max_dd": -0.2744}, "dd_brake_0.2": {"sharpe": -0.102, "cagr": -0.0066, "max_dd": -0.3275}, "equity_ma_42": {"sharpe": 0.032, "cagr": 0.0005, "max_dd": -0.2058}, "equity_ma_126": {"sharpe": 0.21, "cagr": 0.0074, "max_dd": -0.1455}, "best_by_calmar": "equity_ma_126"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -0.3%, Sharpe -0.015, maks. düşüş -50.4%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -13.8% | -13.8% |
| euro_2011 | -3.0% | -3.9% |
| gold_crash_2013 | -0.6% | -2.4% |
| covid_2020 | -7.2% | -9.6% |
| rates_2022 | -6.3% | -9.1% |
| tariff_apr_2025 | +2.0% | 0.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/6 · -0.277 · -12% / (0.1, 0.2): 5/6 · -0.339 · -18% / (0.12, 0.25): 5/6 · -0.385 · -23% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/6 · -0.032 · -50% / 0.15: 1/6 · -0.019 · -50% / 0.25: 1/6 · -0.017 · -50% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/6 · -0.334 · -45% / 60: 5/6 · -0.046 · -38% / 90: 5/6 · -0.065 · -40% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/6 · -0.019 · -51% / 0.05: 0/6 · -0.019 · -51% / 0.07: 0/6 · -0.015 · -50% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · -0.039 · -51% / 0.06: 1/6 · -0.019 · -51% / 0.08: 0/6 · -0.019 · -51% |

## Walk-forward windows
- 2021-03-08 00:00:00 → 2021-09-02 00:00:00: IS 0.597 / OOS -2.729 — `weekday_long|day=1|f=none|x=signal_only`
- 2021-09-03 00:00:00 → 2022-03-04 00:00:00: IS 0.381 / OOS -0.794 — `weekday_long|day=1|f=none|x=signal_only`
- 2022-03-07 00:00:00 → 2022-09-02 00:00:00: IS 0.75 / OOS -2.868 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`
- 2022-09-06 00:00:00 → 2023-03-07 00:00:00: IS 0.454 / OOS 1.337 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`
- 2023-03-08 00:00:00 → 2023-09-06 00:00:00: IS 0.475 / OOS 3.266 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`
- 2023-09-07 00:00:00 → 2024-03-06 00:00:00: IS 0.515 / OOS 1.627 — `weekday_long|day=0|f=none|x=signal_only|size=vol0.1`
- 2024-03-07 00:00:00 → 2024-09-05 00:00:00: IS 0.416 / OOS -0.488 — `weekday_long|day=0|f=none|x=signal_only|size=vol0.1`
- 2024-09-06 00:00:00 → 2025-03-07 00:00:00: IS 0.314 / OOS 0.449 — `weekday_long|day=0|f=none|x=signal_only|size=vol0.1`
- 2025-03-10 00:00:00 → 2025-09-05 00:00:00: IS 0.372 / OOS 1.194 — `weekday_long|day=0|f=none|x=signal_only|size=vol0.1`
- 2025-09-08 00:00:00 → 2026-03-09 00:00:00: IS 1.227 / OOS 2.823 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`
- 2026-03-10 00:00:00 → 2026-09-08 00:00:00: IS 1.5 / OOS 2.364 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.005`
- 2026-09-09 00:00:00 → 2026-12-02 00:00:00: IS 1.588 / OOS 2.39 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- weekday_long|day=0|f=none|x=signal_only: Sharpe 0.003
- weekday_long|day=0|f=none|x=signal_only|size=vol0.2: Sharpe -0.006
- weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01: Sharpe -0.015
- weekday_long|day=0|f=none|x=signal_only|size=vol0.1: Sharpe -0.02
- weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.005: Sharpe -0.033
- weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.061
- weekday_long|day=2|f=none|x=signal_only|size=vol0.2: Sharpe -0.11
- weekday_long|day=2|f=none|x=signal_only|size=atr_risk0.01: Sharpe -0.122
- weekday_long|day=1|f=none|x=signal_only: Sharpe -0.124
- weekday_long|day=2|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.125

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