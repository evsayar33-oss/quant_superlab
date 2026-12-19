# H029 — supertrend_flip on bist30 [1w]  ❌ REJECT

- Kind: rule · Source: Supertrend (ATR bands)
- For system: `bist_orderflow_quant`
- Data: 2010-01-01 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 52.2 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 60 (failed: 0)
- Final variant: `supertrend_flip|cfg=(10, 2.0)|f=usdtry_calm|x=signal_only`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.07118381668493494 < 0.5
- OOS MaxDD -0.6412 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H029_supertrend_flip_bist30_1w_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.94 | 12.94 |
| cagr | 0.2273 | 0.381 |
| vol | 0.216 | 0.2674 |
| sharpe | 1.058 | 1.3444618096710788 |
| sharpe_excess_rf | 0.969 | None |
| sortino | 1.517 | 2.163 |
| max_dd | -0.3209 | -0.3033 |
| max_dd_bars | 125 | 74 |
| calmar | 0.708 | 1.256 |
| ulcer | 0.1247 | 0.0821 |
| var95 | -0.0374 | -0.052 |
| cvar95 | -0.0648 | -0.0761 |
| omega | 1.557 | 1.644 |
| tail_ratio | 1.443 | 1.222 |
| skew | -0.093 | -0.063 |
| kurtosis | 5.301 | 2.612 |
| hit_rate | 0.533 | 0.595 |
| turnover_ann | 2.89 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.07118381668493494**
- Deflated Sharpe: **0.928194792904828** · PBO: **0.25502990755845567** · Reality Check p: **1.0**
- PSR 1.0 · Info ratio -0.878 · Beta 0.671 · Up/Down capture 0.668/0.689
- Sharpe with 2× costs: 1.0311562925500404 · Walk-forward efficiency: 0.726
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.106, 'maxdd_p05': -0.4779, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 2.05, '2015': -0.03, '2016': -0.09, '2017': 3.34, '2018': -0.95, '2019': 0.86, '2020': 1.25, '2021': 1.54, '2022': 3.71, '2023': 0.92, '2024': 1.42, '2025': -0.81, '2026': 0.0}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR -0.0387 · Sharpe -0.002 · excess-rf Sharpe -0.071 · MaxDD -0.6412

![monthly](charts/H029_supertrend_flip_bist30_1w_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.83, "ann_ret": 0.4154, "bars": 492}, "bear": {"sharpe": -1.65, "ann_ret": -0.2712, "bars": 184}, "calm": {"sharpe": 2.12, "ann_ret": 0.3512, "bars": 358}, "stressed": {"sharpe": 0.35, "ann_ret": 0.0904, "bars": 318}, "vix_lt_20": {"sharpe": 1.12, "ann_ret": 0.225, "bars": 487}, "vix_20_30": {"sharpe": 1.27, "ann_ret": 0.3175, "bars": 158}, "vix_ge_30": {"sharpe": -0.66, "ann_ret": -0.1701, "bars": 31}, "curve_inverted": {"sharpe": 1.06, "ann_ret": 0.3109, "bars": 125}, "curve_normal": {"sharpe": 1.08, "ann_ret": 0.2098, "bars": 551}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"4": 0.00437}, "month": {"1": 0.00831, "2": -0.0002, "3": -0.00315, "4": 0.00813, "5": -0.0018, "6": 0.00735, "7": 0.00845, "8": 0.00183, "9": 0.00094, "10": 0.00218, "11": 0.01161, "12": 0.00907}}`

## Trades (OOS)
`{"n_trades": 77, "trades_per_year": 6.0, "win_rate": 0.247, "avg_trade": -0.0512, "median_trade": -0.1338, "avg_win": 0.2753, "avg_loss": -0.1582, "profit_factor": 0.57, "payoff": 1.74, "expectancy_r": null, "sqn": null, "kelly_fraction": -0.186, "max_consec_losses": 11, "avg_bars": 16.4, "avg_bars_win": 30.6, "avg_bars_loss": 11.7, "avg_mfe": 0.2435, "avg_mae": -0.1434, "edge_ratio": 1.699, "exit_reasons": {"signal": 77}, "long_short": {"1": {"count": 77, "mean": -0.0512}}}`

## Robustness
- **delay**: `{"sharpe": 0.482, "sharpe_delayed_1bar": 0.578, "retained": 1.199}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.475, "neighbour_median": 0.515, "share_positive": 1.0, "stability": 1.084}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.403, "sharpe_median": 0.471}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.172, "random_median_ann": 0.2613, "random_p95_ann": 0.3511, "trades_actual": 177, "p_value": 1.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.043, "maxdd_p95": -0.0673, "final_p05": 0.7547, "final_median": 0.7547, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 1.9909, "terminal_median": 10.5065, "maxdd_p05": -0.4708, "probability_drawdown_below_50pct": 0.031, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2014-01-03 00:00:00", "to": "2017-03-24 00:00:00", "n": 169, "block_return": 0.4507795100052209, "remaining_return": 8.757820733888726}, {"from": "2017-03-31 00:00:00", "to": "2020-06-19 00:00:00", "n": 169, "block_return": 0.26818432669222786, "remaining_return": 10.162767182239003}, {"from": "2020-06-26 00:00:00", "to": "2023-09-15 00:00:00", "n": 169, "block_return": 6.866003215623329, "remaining_return": 0.7997000503270277}, {"from": "2023-09-22 00:00:00", "to": "2026-12-11 00:00:00", "n": 169, "block_return": -0.02182550662963482, "remaining_return": 13.472311922848132}], "positive_remaining": 4, "worst_remaining_return": 0.7997000503270277, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 208, "mean": -0.0006, "hit": 0.534, "t": -0.17, "per_bar": -0.00057}, "2": {"n": 208, "mean": 0.0051, "hit": 0.529, "t": 1.33, "per_bar": 0.00253}, "3": {"n": 208, "mean": 0.0084, "hit": 0.505, "t": 1.43, "per_bar": 0.0028}, "5": {"n": 208, "mean": 0.027, "hit": 0.567, "t": 3.54, "per_bar": 0.0054}, "10": {"n": 208, "mean": 0.0359, "hit": 0.596, "t": 3.13, "per_bar": 0.00359}, "15": {"n": 208, "mean": 0.0495, "hit": 0.5, "t": 3.28, "per_bar": 0.0033}, "20": {"n": 208, "mean": 0.068, "hit": 0.553, "t": 3.74, "per_bar": 0.0034}, "40": {"n": 208, "mean": 0.2051, "hit": 0.639, "t": 6.95, "per_bar": 0.00513}, "60": {"n": 208, "mean": 0.3864, "hit": 0.683, "t": 6.58, "per_bar": 0.00644}, "best_holding_bars": 40}`
![hold](charts/H029_supertrend_flip_bist30_1w_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 208, "mean": 0.2011, "hit": 0.6346, "per_bar": 0.005, "t": 6.8301}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 208, "mean": 0.0497, "hit": 0.8365, "per_bar": 0.0033, "t": 6.3783}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 208, "mean": 0.0859, "hit": 0.6587, "per_bar": 0.0029, "t": 6.368}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 208, "mean": 0.0652, "hit": 0.7548, "per_bar": 0.0031, "t": 6.351}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 208, "mean": 0.1051, "hit": 0.3942, "per_bar": 0.0044, "t": 3.9375}]`
![exit](charts/H029_supertrend_flip_bist30_1w_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.058, "cagr": 0.2273, "max_dd": -0.3209}, "vol_target_0.1": {"sharpe": 1.049, "cagr": 0.1239, "max_dd": -0.146}, "vol_target_0.15": {"sharpe": 1.019, "cagr": 0.1744, "max_dd": -0.2102}, "vol_target_0.2": {"sharpe": 1.029, "cagr": 0.2259, "max_dd": -0.2598}, "dd_brake_0.1": {"sharpe": 0.963, "cagr": 0.186, "max_dd": -0.2752}, "dd_brake_0.2": {"sharpe": 1.067, "cagr": 0.2232, "max_dd": -0.2616}, "equity_ma_8": {"sharpe": 0.93, "cagr": 0.1664, "max_dd": -0.2198}, "equity_ma_26": {"sharpe": 0.858, "cagr": 0.1603, "max_dd": -0.2861}, "best_by_calmar": "vol_target_0.2"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +2.3%, Sharpe 0.482, maks. düşüş -14.0%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -8.6% | -8.6% |
| lira_aug_2018 | +0.0% | 0.0% |
| covid_2020 | -5.6% | -5.6% |
| agbal_mar_2021 | -0.5% | -0.5% |
| lira_dec_2021 | +0.8% | -1.0% |
| earthquake_2023 | -0.5% | -0.6% |
| imamoglu_mar_2025 | -1.3% | -1.6% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 1/7 · 0.355 · -15% / (0.1, 0.2): 0/7 · 0.42 · -16% / (0.12, 0.25): 0/7 · 0.436 · -14% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 1/7 · 0.479 · -14% / 0.15: 1/7 · 0.478 · -14% / 0.25: 0/7 · 0.482 · -14% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 2/7 · -0.09 · -21% / 60: 3/7 · 0.154 · -16% / 90: 3/7 · 0.24 · -15% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/7 · 0.482 · -14% / 0.05: 0/7 · 0.482 · -14% / 0.07: 0/7 · 0.482 · -14% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/7 · 0.148 · -25% / 0.06: 1/7 · 0.362 · -15% / 0.08: 1/7 · 0.425 · -16% |

## Walk-forward windows
- 2020-12-25 00:00:00 → 2021-06-18 00:00:00: IS 0.957 / OOS 1.862 — `supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2021-06-25 00:00:00 → 2021-12-17 00:00:00: IS 1.278 / OOS 2.939 — `supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2021-12-24 00:00:00 → 2022-06-17 00:00:00: IS 1.94 / OOS 1.112 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2022-06-24 00:00:00 → 2022-12-16 00:00:00: IS 1.925 / OOS 4.321 — `supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2022-12-23 00:00:00 → 2023-06-16 00:00:00: IS 2.536 / OOS 0.48 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2023-06-23 00:00:00 → 2023-12-15 00:00:00: IS 2.506 / OOS 2.885 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2023-12-22 00:00:00 → 2024-06-14 00:00:00: IS 2.252 / OOS 2.358 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only`
- 2024-06-21 00:00:00 → 2024-12-13 00:00:00: IS 2.846 / OOS -0.678 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2024-12-20 00:00:00 → 2025-06-13 00:00:00: IS 2.212 / OOS -1.139 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.02`
- 2025-06-20 00:00:00 → 2025-12-12 00:00:00: IS 1.684 / OOS 0.028 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only`
- 2025-12-19 00:00:00 → 2026-06-12 00:00:00: IS 1.266 / OOS -1.417 — `supertrend_flip|cfg=(10, 2.0)|f=usdtry_calm|x=signal_only|size=vol0.1`
- 2026-06-19 00:00:00 → 2026-12-11 00:00:00: IS 1.932 / OOS 0.0 — `supertrend_flip|cfg=(10, 2.0)|f=usdtry_calm|x=signal_only`

## Best variants (full sample, reference only)
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=atr_risk0.02: Sharpe 1.112
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=atr_risk0.01: Sharpe 1.091
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.02: Sharpe 1.09
- supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=atr_risk0.02: Sharpe 1.078
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only: Sharpe 1.063
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only: Sharpe 1.057
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.01: Sharpe 1.05
- supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=atr_risk0.01: Sharpe 1.038
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.024
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.024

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