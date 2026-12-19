# H035 — supertrend_flip on metals [1w]  🟡 WATCH

- Kind: rule · Source: Supertrend (ATR bands)
- For system: `metals`
- Data: 2005-01-07 00:00:00 → 2026-12-18 00:00:00 · 5 assets · 52.2 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 55 (failed: 0)
- Final variant: `supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=vol0.1`

## Verdict reasons
- DSR 0.624451502637533 < 0.9 (luck not excluded after 55 trials)
- OOS Sharpe (excess of T-bill) 0.07768149848318498 < 0.5
- bootstrap P(SR>0) 0.811 < 0.85
- only 50% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1
- only 29 genuine fold-closed OOS trades (< 30)

## Walk-forward out-of-sample
![equity](charts/H035_supertrend_flip_metals_1w_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 17.92 | 17.92 |
| cagr | 0.0168 | 0.0825 |
| vol | 0.1029 | 0.221 |
| sharpe | 0.214 | 0.4699172330680853 |
| sharpe_excess_rf | 0.078 | None |
| sortino | 0.106 | 0.685 |
| max_dd | -0.439 | -0.5034 |
| max_dd_bars | 815 | 465 |
| calmar | 0.038 | 0.164 |
| ulcer | 0.304 | 0.2318 |
| var95 | -0.0214 | -0.043 |
| cvar95 | -0.0368 | -0.0684 |
| omega | 1.106 | 1.194 |
| tail_ratio | 1.075 | 1.064 |
| skew | -0.874 | -0.185 |
| kurtosis | 9.518 | 3.729 |
| hit_rate | 0.435 | 0.548 |
| turnover_ann | 1.36 | None |

- **Gate Sharpe (excess of T-bill): 0.07768149848318498**
- Deflated Sharpe: **0.624451502637533** · PBO: **0.210984230560087** · Reality Check p: **0.9041916167664671**
- PSR 0.814 · Info ratio -0.507 · Beta 0.341 · Up/Down capture 0.34/0.365
- Sharpe with 2× costs: 0.204622424726878 · Walk-forward efficiency: 0.498
- Bootstrap: {'p_sharpe_pos': 0.811, 'cagr_p05': -0.021, 'maxdd_p05': -0.532, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2009': 1.86, '2010': 1.26, '2011': -0.55, '2012': -1.51, '2013': -1.4, '2014': 0.77, '2015': -2.88, '2016': -0.06, '2017': 1.01, '2018': -0.67, '2019': 1.24, '2020': 0.31, '2021': 0.07, '2022': -0.32, '2023': -2.16, '2024': 0.1, '2025': 2.4, '2026': -0.34}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H035_supertrend_flip_metals_1w_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.76, "ann_ret": 0.0889, "bars": 612}, "bear": {"sharpe": -1.65, "ann_ret": -0.1043, "bars": 324}, "calm": {"sharpe": 0.59, "ann_ret": 0.0523, "bars": 487}, "stressed": {"sharpe": -0.09, "ann_ret": -0.0109, "bars": 449}, "vix_lt_20": {"sharpe": 0.57, "ann_ret": 0.0526, "bars": 627}, "vix_20_30": {"sharpe": 0.49, "ann_ret": 0.0446, "bars": 236}, "vix_ge_30": {"sharpe": -1.71, "ann_ret": -0.3135, "bars": 73}, "curve_inverted": {"sharpe": 0.06, "ann_ret": 0.0045, "bars": 125}, "curve_normal": {"sharpe": 0.23, "ann_ret": 0.0247, "bars": 811}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"4": 0.00042}, "month": {"1": 0.0007, "2": 1e-05, "3": -0.00188, "4": 0.00174, "5": -0.00342, "6": -0.00028, "7": 0.0028, "8": 0.0013, "9": -0.00118, "10": 0.00108, "11": 0.00115, "12": 0.00307}}`

## Trades (OOS)
`{"n_trades": 29, "trades_per_year": 1.6, "win_rate": 0.138, "avg_trade": -0.0836, "median_trade": -0.109, "avg_win": 0.1031, "avg_loss": -0.1135, "profit_factor": 0.145, "payoff": 0.908, "expectancy_r": null, "sqn": null, "kelly_fraction": -0.811, "max_consec_losses": 16, "avg_bars": 16.6, "avg_bars_win": 21.5, "avg_bars_loss": 15.8, "avg_mfe": 0.1127, "avg_mae": -0.1178, "edge_ratio": 0.957, "exit_reasons": {"signal": 29}, "long_short": {"1": {"count": 29, "mean": -0.0836}}}`

## Robustness
- **delay**: `{"sharpe": 0.602, "sharpe_delayed_1bar": 0.611, "retained": 1.016}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.596, "neighbour_median": 0.397, "share_positive": 1.0, "stability": 0.665}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.578, "sharpe_median": 0.608}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.1539, "random_median_ann": 0.1093, "random_p95_ann": 0.1318, "trades_actual": 55, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0522, "maxdd_p95": -0.0833, "final_p05": 1.337, "final_median": 1.337, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.4062, "terminal_median": 0.2053, "maxdd_p05": -0.5471, "probability_drawdown_below_50pct": 0.104, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2009-01-09 00:00:00", "to": "2013-06-28 00:00:00", "n": 234, "block_return": 0.21897466329895862, "remaining_return": 0.10590401060294198}, {"from": "2013-07-05 00:00:00", "to": "2017-12-22 00:00:00", "n": 234, "block_return": -0.10062860575610492, "remaining_return": 0.49890131884727756}, {"from": "2017-12-29 00:00:00", "to": "2022-06-17 00:00:00", "n": 234, "block_return": 0.0921813423219224, "remaining_return": 0.2342904211307644}, {"from": "2022-06-24 00:00:00", "to": "2026-12-11 00:00:00", "n": 234, "block_return": 0.12585797815679428, "remaining_return": 0.19737035675910836}], "positive_remaining": 4, "worst_remaining_return": 0.10590401060294198, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 55, "mean": -0.0053, "hit": 0.491, "t": -1.1, "per_bar": -0.00529}, "2": {"n": 55, "mean": -0.0055, "hit": 0.455, "t": -0.85, "per_bar": -0.00277}, "3": {"n": 55, "mean": -0.015, "hit": 0.455, "t": -1.63, "per_bar": -0.00501}, "5": {"n": 55, "mean": -0.0196, "hit": 0.382, "t": -1.68, "per_bar": -0.00391}, "10": {"n": 51, "mean": 0.0065, "hit": 0.451, "t": 0.39, "per_bar": 0.00065}, "15": {"n": 55, "mean": 0.0165, "hit": 0.491, "t": 0.77, "per_bar": 0.0011}, "20": {"n": 55, "mean": 0.0423, "hit": 0.545, "t": 1.78, "per_bar": 0.00212}, "40": {"n": 55, "mean": 0.1155, "hit": 0.618, "t": 2.88, "per_bar": 0.00289}, "60": {"n": 54, "mean": 0.1661, "hit": 0.667, "t": 3.66, "per_bar": 0.00277}, "best_holding_bars": 60}`
![hold](charts/H035_supertrend_flip_metals_1w_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 55, "mean": 0.1141, "hit": 0.6182, "per_bar": 0.0029, "t": 2.8681}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 55, "mean": 0.065, "hit": 0.6364, "per_bar": 0.0019, "t": 2.4298}, {"stop": 0.08, "target": NaN, "max_hold": 40, "n": 55, "mean": 0.0859, "hit": 0.3818, "per_bar": 0.004, "t": 2.3925}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 55, "mean": 0.0871, "hit": 0.4727, "per_bar": 0.0033, "t": 2.3192}, {"stop": 0.08, "target": 0.25, "max_hold": 40, "n": 55, "mean": 0.0393, "hit": 0.4182, "per_bar": 0.0024, "t": 1.9523}]`
![exit](charts/H035_supertrend_flip_metals_1w_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.214, "cagr": 0.0168, "max_dd": -0.439}, "vol_target_0.1": {"sharpe": 0.14, "cagr": 0.0092, "max_dd": -0.5057}, "vol_target_0.15": {"sharpe": 0.2, "cagr": 0.0181, "max_dd": -0.5971}, "vol_target_0.2": {"sharpe": 0.226, "cagr": 0.0237, "max_dd": -0.6465}, "dd_brake_0.1": {"sharpe": 0.259, "cagr": 0.0174, "max_dd": -0.3125}, "dd_brake_0.2": {"sharpe": 0.259, "cagr": 0.0178, "max_dd": -0.3317}, "equity_ma_8": {"sharpe": 0.259, "cagr": 0.0174, "max_dd": -0.2574}, "equity_ma_26": {"sharpe": 0.203, "cagr": 0.0137, "max_dd": -0.2473}, "best_by_calmar": "equity_ma_8"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +3.4%, Sharpe 0.602, maks. düşüş -14.6%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -0.9% | -0.9% |
| euro_2011 | -4.3% | -4.8% |
| gold_crash_2013 | -1.0% | -1.0% |
| covid_2020 | -5.9% | -8.2% |
| rates_2022 | -5.3% | -5.3% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 1/5 · 0.529 · -12% / (0.1, 0.2): 0/5 · 0.574 · -13% / (0.12, 0.25): 0/5 · 0.566 · -14% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/5 · 0.658 · -15% / 0.15: 1/5 · 0.643 · -15% / 0.25: 1/5 · 0.608 · -15% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · 0.269 · -15% / 60: 5/5 · 0.423 · -13% / 90: 4/5 · 0.415 · -14% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/5 · 0.602 · -15% / 0.05: 0/5 · 0.602 · -15% / 0.07: 0/5 · 0.602 · -15% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 2/5 · 0.459 · -14% / 0.06: 2/5 · 0.576 · -15% / 0.08: 2/5 · 0.602 · -14% |

## Walk-forward windows
- 2020-12-25 00:00:00 → 2021-06-18 00:00:00: IS 0.74 / OOS 0.066 — `supertrend_flip|cfg=(20, 4.0)|f=curve_normal|x=signal_only|size=vol0.1`
- 2021-06-25 00:00:00 → 2021-12-17 00:00:00: IS 0.823 / OOS -0.371 — `supertrend_flip|cfg=(20, 4.0)|f=curve_normal|x=signal_only|size=vol0.1`
- 2021-12-24 00:00:00 → 2022-06-17 00:00:00: IS 0.767 / OOS -0.644 — `supertrend_flip|cfg=(20, 4.0)|f=curve_normal|x=signal_only|size=vol0.1`
- 2022-06-24 00:00:00 → 2022-12-16 00:00:00: IS 0.663 / OOS -2.404 — `supertrend_flip|cfg=(20, 4.0)|f=curve_normal|x=signal_only|size=vol0.1`
- 2022-12-23 00:00:00 → 2023-06-16 00:00:00: IS 0.5 / OOS -1.654 — `supertrend_flip|cfg=(10, 2.0)|f=curve_normal|x=signal_only`
- 2023-06-23 00:00:00 → 2023-12-15 00:00:00: IS 0.576 / OOS 0.0 — `supertrend_flip|cfg=(20, 4.0)|f=curve_normal|x=signal_only`
- 2023-12-22 00:00:00 → 2024-06-14 00:00:00: IS 0.008 / OOS 0.0 — `supertrend_flip|cfg=(10, 2.0)|f=curve_normal|x=signal_only|size=vol0.1`
- 2024-06-21 00:00:00 → 2024-12-13 00:00:00: IS 0.085 / OOS 0.149 — `supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=vol0.2`
- 2024-12-20 00:00:00 → 2025-06-13 00:00:00: IS 0.142 / OOS 0.807 — `supertrend_flip|cfg=(10, 2.0)|f=curve_normal|x=signal_only|size=vol0.1`
- 2025-06-20 00:00:00 → 2025-12-12 00:00:00: IS 0.639 / OOS 2.917 — `supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=vol0.1`
- 2025-12-19 00:00:00 → 2026-06-12 00:00:00: IS 1.177 / OOS 0.576 — `supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=vol0.1`
- 2026-06-19 00:00:00 → 2026-12-11 00:00:00: IS 1.062 / OOS -0.779 — `supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=vol0.1`

## Best variants (full sample, reference only)
- supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=vol0.1: Sharpe 0.596
- supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only: Sharpe 0.591
- supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=atr_risk0.02: Sharpe 0.585
- supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=vol0.2: Sharpe 0.571
- supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.565
- supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.535
- supertrend_flip|cfg=(14, 3.0)|f=curve_normal|x=signal_only: Sharpe 0.511
- supertrend_flip|cfg=(14, 3.0)|f=curve_normal|x=signal_only|size=atr_risk0.02: Sharpe 0.511
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=atr_risk0.02: Sharpe 0.497
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.496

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