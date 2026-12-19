# H067 — weekday_long on index_futures [1d]  ❌ REJECT

- Kind: rule · Source: French (1980) 'Stock returns and the weekend effect'; Gibbons & Hess (1981): returns differ by weekday
- For system: `research_only`
- Data: 2000-09-18 00:00:00 → 2026-12-18 00:00:00 · 5 assets · 252.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0001, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 30 (failed: 0)
- Final variant: `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- DSR 0.006041444778759739 < 0.9 (luck not excluded after 30 trials)
- OOS Sharpe (excess of T-bill) -0.32900185186312647 < 0.5
- bootstrap P(SR>0) 0.431 < 0.85
- only 52% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H067_weekday_long_index_futures_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 22.22 | 22.22 |
| cagr | -0.0045 | 0.0938 |
| vol | 0.0615 | 0.1939 |
| sharpe | -0.043 | 0.5594145641360366 |
| sharpe_excess_rf | -0.329 | None |
| sortino | -0.464 | 0.786 |
| max_dd | -0.3541 | -0.5558 |
| max_dd_bars | 5555 | 1372 |
| calmar | -0.013 | 0.169 |
| ulcer | 0.1847 | 0.1404 |
| var95 | -0.0043 | -0.0178 |
| cvar95 | -0.01 | -0.0293 |
| omega | 0.985 | 1.112 |
| tail_ratio | 1.101 | 0.948 |
| skew | 0.03 | -0.089 |
| kurtosis | 35.164 | 13.624 |
| hit_rate | 0.173 | 0.544 |
| turnover_ann | 85.56 | None |

- **Gate Sharpe (excess of T-bill): -0.32900185186312647**
- Deflated Sharpe: **0.006041444778759739** · PBO: **0.3262642740619902** · Reality Check p: **1.0**
- PSR 0.421 · Info ratio -0.621 · Beta 0.124 · Up/Down capture 0.142/0.161
- Sharpe with 2× costs: -0.598369377046583 · Walk-forward efficiency: -0.09
- Bootstrap: {'p_sharpe_pos': 0.431, 'cagr_p05': -0.0272, 'maxdd_p05': -0.5223, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2004': 0.94, '2005': -1.68, '2006': -1.54, '2007': 1.4, '2008': -1.8, '2009': 0.29, '2010': -1.03, '2011': 0.96, '2012': -1.05, '2013': 0.54, '2014': 0.89, '2015': -1.41, '2016': -0.19, '2017': -0.06, '2018': 0.08, '2019': 0.29, '2020': -0.19, '2021': -1.1, '2022': -1.14, '2023': 2.2, '2024': 0.46, '2025': 1.34, '2026': 1.9}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H067_weekday_long_index_futures_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.37, "ann_ret": 0.0182, "bars": 4378}, "bear": {"sharpe": -0.84, "ann_ret": -0.0763, "bars": 1238}, "calm": {"sharpe": -0.19, "ann_ret": -0.0084, "bars": 2916}, "stressed": {"sharpe": 0.05, "ann_ret": 0.0036, "bars": 2700}, "vix_lt_20": {"sharpe": 0.67, "ann_ret": 0.0289, "bars": 3820}, "vix_20_30": {"sharpe": -0.66, "ann_ret": -0.0493, "bars": 1346}, "vix_ge_30": {"sharpe": -1.07, "ann_ret": -0.1303, "bars": 450}, "curve_inverted": {"sharpe": 0.75, "ann_ret": 0.0331, "bars": 813}, "curve_normal": {"sharpe": -0.14, "ann_ret": -0.0087, "bars": 4803}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00017, "1": -1e-05, "2": -3e-05, "3": -0.00015, "4": -2e-05}, "month": {"1": 0.00012, "2": 0.00028, "3": -0.00024, "4": -0.0001, "5": -0.00019, "6": -0.00015, "7": 0.00017, "8": 5e-05, "9": -0.00013, "10": 8e-05, "11": -7e-05, "12": 9e-05}}`

## Trades (OOS)
`{"n_trades": 4951, "trades_per_year": 222.8, "win_rate": 0.536, "avg_trade": 0.0006, "median_trade": 0.0008, "avg_win": 0.0085, "avg_loss": -0.0085, "profit_factor": 1.147, "payoff": 0.994, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.068, "max_consec_losses": 23, "avg_bars": 1.0, "avg_bars_win": 1.0, "avg_bars_loss": 1.0, "avg_mfe": 0.0082, "avg_mae": -0.0083, "edge_ratio": 0.994, "exit_reasons": {"signal": 4951}, "long_short": {"1": {"count": 4951, "mean": 0.0006}}}`

## Robustness
- **delay**: `{"sharpe": -0.03, "sharpe_delayed_1bar": -0.188, "retained": null}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": -0.03, "neighbour_median": -0.368, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.051, "sharpe_median": -0.025}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.0113, "random_median_ann": 0.0233, "random_p95_ann": 0.0529, "trades_actual": 5221, "p_value": 1.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0726, "maxdd_p95": -0.1081, "final_p05": 1.309, "final_median": 1.309, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.963, "terminal_median": -0.658, "maxdd_p05": -0.9635, "probability_drawdown_below_50pct": 0.709, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2004-09-15 00:00:00", "to": "2010-03-24 00:00:00", "n": 1404, "block_return": -0.0829106411358998, "remaining_return": -0.013570787395545049}, {"from": "2010-03-25 00:00:00", "to": "2015-10-20 00:00:00", "n": 1404, "block_return": -0.0637125826182397, "remaining_return": -0.03379697584531265}, {"from": "2015-10-21 00:00:00", "to": "2021-05-21 00:00:00", "n": 1404, "block_return": -0.08530758391223044, "remaining_return": -0.01098585902626152}, {"from": "2021-05-24 00:00:00", "to": "2026-12-18 00:00:00", "n": 1404, "block_return": 0.15181216192314076, "remaining_return": -0.21459091676737763}], "positive_remaining": 0, "worst_remaining_return": -0.21459091676737763, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 5234, "mean": 0.0007, "hit": 0.547, "t": 3.63, "per_bar": 0.00068}, "2": {"n": 5234, "mean": 0.0016, "hit": 0.555, "t": 6.51, "per_bar": 0.00079}, "3": {"n": 5234, "mean": 0.0019, "hit": 0.561, "t": 6.36, "per_bar": 0.00064}, "5": {"n": 5234, "mean": 0.0021, "hit": 0.562, "t": 5.46, "per_bar": 0.00043}, "10": {"n": 5229, "mean": 0.0038, "hit": 0.584, "t": 7.15, "per_bar": 0.00038}, "15": {"n": 5224, "mean": 0.0055, "hit": 0.603, "t": 8.2, "per_bar": 0.00036}, "20": {"n": 5214, "mean": 0.0071, "hit": 0.617, "t": 9.29, "per_bar": 0.00036}, "40": {"n": 5194, "mean": 0.0154, "hit": 0.636, "t": 14.73, "per_bar": 0.00038}, "60": {"n": 5174, "mean": 0.0224, "hit": 0.649, "t": 17.5, "per_bar": 0.00037}, "best_holding_bars": 60}`
![hold](charts/H067_weekday_long_index_futures_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.15, "max_hold": 40, "n": 5234, "mean": 0.0141, "hit": 0.6313, "per_bar": 0.0004, "t": 14.0426}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 5234, "mean": 0.0144, "hit": 0.6295, "per_bar": 0.0004, "t": 13.8643}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 5234, "mean": 0.0143, "hit": 0.6295, "per_bar": 0.0004, "t": 13.8518}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 5234, "mean": 0.0131, "hit": 0.6372, "per_bar": 0.0004, "t": 13.7796}, {"stop": NaN, "target": 0.05, "max_hold": 40, "n": 5234, "mean": 0.0104, "hit": 0.6932, "per_bar": 0.0004, "t": 13.1542}]`
![exit](charts/H067_weekday_long_index_futures_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.043, "cagr": -0.0045, "max_dd": -0.3541}, "vol_target_0.1": {"sharpe": -0.045, "cagr": -0.0091, "max_dd": -0.573}, "vol_target_0.15": {"sharpe": -0.069, "cagr": -0.014, "max_dd": -0.6286}, "vol_target_0.2": {"sharpe": -0.061, "cagr": -0.0141, "max_dd": -0.6276}, "dd_brake_0.1": {"sharpe": -0.166, "cagr": -0.0065, "max_dd": -0.2744}, "dd_brake_0.2": {"sharpe": -0.124, "cagr": -0.0078, "max_dd": -0.3275}, "equity_ma_42": {"sharpe": 0.0, "cagr": -0.0008, "max_dd": -0.2058}, "equity_ma_126": {"sharpe": 0.179, "cagr": 0.0063, "max_dd": -0.1454}, "best_by_calmar": "equity_ma_126"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -0.4%, Sharpe -0.03, maks. düşüş -50.4%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -13.8% | -13.8% |
| euro_2011 | -3.0% | -5.2% |
| gold_crash_2013 | -0.6% | -2.4% |
| covid_2020 | -7.2% | -9.6% |
| rates_2022 | -6.3% | -9.3% |
| tariff_apr_2025 | +2.0% | 0.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/6 · -0.276 · -12% / (0.1, 0.2): 5/6 · -0.361 · -19% / (0.12, 0.25): 5/6 · -0.406 · -23% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/6 · -0.042 · -50% / 0.15: 1/6 · -0.034 · -50% / 0.25: 1/6 · -0.032 · -50% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · -0.357 · -45% / 60: 5/6 · -0.07 · -38% / 90: 5/6 · -0.087 · -40% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/6 · -0.034 · -51% / 0.05: 0/6 · -0.035 · -51% / 0.07: 0/6 · -0.03 · -50% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · -0.054 · -51% / 0.06: 1/6 · -0.034 · -51% / 0.08: 0/6 · -0.034 · -51% |

## Walk-forward windows
- 2021-03-08 00:00:00 → 2021-09-02 00:00:00: IS 0.597 / OOS -2.729 — `weekday_long|day=1|f=none|x=signal_only`
- 2021-09-03 00:00:00 → 2022-03-04 00:00:00: IS 0.381 / OOS -0.794 — `weekday_long|day=1|f=none|x=signal_only`
- 2022-03-07 00:00:00 → 2022-09-02 00:00:00: IS 0.751 / OOS -2.868 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`
- 2022-09-06 00:00:00 → 2023-03-07 00:00:00: IS 0.454 / OOS 1.337 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`
- 2023-03-08 00:00:00 → 2023-09-06 00:00:00: IS 0.475 / OOS 3.267 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`
- 2023-09-07 00:00:00 → 2024-03-06 00:00:00: IS 0.515 / OOS 1.627 — `weekday_long|day=0|f=none|x=signal_only|size=vol0.1`
- 2024-03-07 00:00:00 → 2024-09-05 00:00:00: IS 0.416 / OOS -0.488 — `weekday_long|day=0|f=none|x=signal_only|size=vol0.1`
- 2024-09-06 00:00:00 → 2025-03-07 00:00:00: IS 0.314 / OOS 0.449 — `weekday_long|day=0|f=none|x=signal_only|size=vol0.1`
- 2025-03-10 00:00:00 → 2025-09-05 00:00:00: IS 0.373 / OOS 1.194 — `weekday_long|day=0|f=none|x=signal_only|size=vol0.1`
- 2025-09-08 00:00:00 → 2026-03-09 00:00:00: IS 1.227 / OOS 2.824 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`
- 2026-03-10 00:00:00 → 2026-09-08 00:00:00: IS 1.5 / OOS 2.365 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.005`
- 2026-09-09 00:00:00 → 2026-12-18 00:00:00: IS 1.588 / OOS 1.204 — `weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- weekday_long|day=0|f=none|x=signal_only: Sharpe -0.011
- weekday_long|day=0|f=none|x=signal_only|size=vol0.2: Sharpe -0.02
- weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.01: Sharpe -0.03
- weekday_long|day=0|f=none|x=signal_only|size=vol0.1: Sharpe -0.032
- weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.005: Sharpe -0.045
- weekday_long|day=0|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.074
- weekday_long|day=2|f=none|x=signal_only|size=vol0.2: Sharpe -0.1
- weekday_long|day=2|f=none|x=signal_only|size=atr_risk0.01: Sharpe -0.111
- weekday_long|day=2|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.114
- weekday_long|day=1|f=none|x=signal_only: Sharpe -0.13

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