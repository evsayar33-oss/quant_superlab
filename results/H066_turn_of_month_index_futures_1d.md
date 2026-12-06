# H066 — turn_of_month on index_futures [1d]  ❌ REJECT

- Kind: rule · Source: Ariel (1987) 'A monthly effect in stock returns'; Lakonishok & Smidt (1988): gains cluster around the turn of the month
- For system: `research_only`
- Data: 2000-09-18 00:00:00 → 2026-12-04 00:00:00 · 5 assets · 252.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0001, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 72 (failed: 0)
- Final variant: `turn_of_month|pre=1,post=3|f=none|x=signal_only`

## Verdict reasons
- DSR 0.485 < 0.9 (luck not excluded after 72 trials)
- OOS Sharpe (excess of T-bill) -0.048 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H066_turn_of_month_index_futures_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 22.18 | 22.18 |
| cagr | 0.011 | 0.0944 |
| vol | 0.0766 | 0.1937 |
| sharpe | 0.181 | 0.563 |
| sharpe_excess_rf | -0.048 | None |
| sortino | -0.067 | 0.791 |
| max_dd | -0.2068 | -0.5558 |
| max_dd_bars | 2038 | 1372 |
| calmar | 0.053 | 0.17 |
| ulcer | 0.0807 | 0.1404 |
| var95 | -0.0053 | -0.0178 |
| cvar95 | -0.0125 | -0.0293 |
| omega | 1.07 | 1.113 |
| tail_ratio | 1.197 | 0.949 |
| skew | -0.471 | -0.089 |
| kurtosis | 36.017 | 13.685 |
| hit_rate | 0.133 | 0.544 |
| turnover_ann | 20.96 | None |

- **Gate Sharpe (excess of T-bill): -0.048**
- Deflated Sharpe: **0.485** · PBO: **0.52** · Reality Check p: **1.0**
- PSR 0.803 · Info ratio -0.548 · Beta 0.177 · Up/Down capture 0.195/0.202
- Sharpe with 2× costs: 0.072 · Walk-forward efficiency: 0.269
- Bootstrap: {'p_sharpe_pos': 0.851, 'cagr_p05': -0.011, 'maxdd_p05': -0.3887, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2004': 2.65, '2005': 0.73, '2006': 1.6, '2007': 0.09, '2008': -0.28, '2009': -0.43, '2010': 0.5, '2011': -0.4, '2012': 0.87, '2013': 1.5, '2014': -0.36, '2015': -0.31, '2016': -0.89, '2017': 1.85, '2018': -1.23, '2019': -0.13, '2020': 0.54, '2021': 0.85, '2022': 0.15, '2023': 1.46, '2024': -1.31, '2025': -1.12, '2026': 0.9}

![monthly](charts/H066_turn_of_month_index_futures_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.61, "ann_ret": 0.0367, "bars": 4378}, "bear": {"sharpe": -0.57, "ann_ret": -0.0675, "bars": 1228}, "calm": {"sharpe": 0.29, "ann_ret": 0.0158, "bars": 2916}, "stressed": {"sharpe": 0.12, "ann_ret": 0.0119, "bars": 2690}, "vix_lt_20": {"sharpe": 0.96, "ann_ret": 0.0497, "bars": 3819}, "vix_20_30": {"sharpe": -0.28, "ann_ret": -0.025, "bars": 1337}, "vix_ge_30": {"sharpe": -1.05, "ann_ret": -0.1744, "bars": 450}, "curve_inverted": {"sharpe": -0.18, "ann_ret": -0.0122, "bars": 813}, "curve_normal": {"sharpe": 0.23, "ann_ret": 0.0183, "bars": 4793}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 5e-05, "1": 0.0, "2": 0.00027, "3": 0.0001, "4": -0.00015}, "month": {"1": -9e-05, "2": 5e-05, "3": -0.00015, "4": 0.0001, "5": 6e-05, "6": 0.00029, "7": 0.00014, "8": 0.00011, "9": -0.00037, "10": 7e-05, "11": 0.00072, "12": -0.00028}}`

## Trades (OOS)
`{"n_trades": 1097, "trades_per_year": 49.5, "win_rate": 0.581, "avg_trade": 0.0028, "median_trade": 0.0038, "avg_win": 0.0178, "avg_loss": -0.0179, "profit_factor": 1.376, "payoff": 0.994, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.159, "max_consec_losses": 20, "avg_bars": 4.8, "avg_bars_win": 4.8, "avg_bars_loss": 4.7, "avg_mfe": 0.0187, "avg_mae": -0.0187, "edge_ratio": 1.002, "exit_reasons": {"signal": 1097}, "long_short": {"1": {"count": 1097, "mean": 0.0028}}}`

## Robustness
- **delay**: `{"sharpe": 0.141, "sharpe_delayed_1bar": 0.096, "retained": 0.685}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.141, "neighbour_median": 0.044, "share_positive": 1.0, "stability": 0.311}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.119, "sharpe_median": 0.142}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.0627, "random_median_ann": 0.0916, "random_p95_ann": 0.1199, "trades_actual": 1310, "p_value": 1.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.1032, "maxdd_p95": -0.1539, "final_p05": 0.5484, "final_median": 0.5484, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.5653, "terminal_median": -0.1294, "maxdd_p05": -0.6213, "probability_drawdown_below_50pct": 0.187, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1315, "mean": -0.0006, "hit": 0.456, "t": -2.02, "per_bar": -0.00063}, "2": {"n": 1315, "mean": 0.0008, "hit": 0.55, "t": 1.51, "per_bar": 0.00039}, "3": {"n": 1315, "mean": 0.0014, "hit": 0.556, "t": 2.35, "per_bar": 0.00047}, "5": {"n": 1315, "mean": 0.0014, "hit": 0.573, "t": 1.79, "per_bar": 0.00029}, "10": {"n": 1310, "mean": 0.0027, "hit": 0.571, "t": 2.45, "per_bar": 0.00027}, "15": {"n": 1310, "mean": 0.0036, "hit": 0.606, "t": 2.66, "per_bar": 0.00024}, "20": {"n": 1310, "mean": 0.0061, "hit": 0.607, "t": 4.1, "per_bar": 0.0003}, "40": {"n": 1305, "mean": 0.0128, "hit": 0.621, "t": 5.93, "per_bar": 0.00032}, "60": {"n": 1300, "mean": 0.0197, "hit": 0.642, "t": 7.84, "per_bar": 0.00033}, "best_holding_bars": 60}`
![hold](charts/H066_turn_of_month_index_futures_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 1315, "mean": 0.0117, "hit": 0.6167, "per_bar": 0.0003, "t": 5.4697}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1315, "mean": 0.0116, "hit": 0.6167, "per_bar": 0.0003, "t": 5.4607}, {"stop": NaN, "target": 0.03, "max_hold": 40, "n": 1315, "mean": 0.0071, "hit": 0.7673, "per_bar": 0.0003, "t": 5.4024}, {"stop": NaN, "target": 0.05, "max_hold": 40, "n": 1315, "mean": 0.0086, "hit": 0.6798, "per_bar": 0.0003, "t": 5.2834}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1315, "mean": 0.0109, "hit": 0.6175, "per_bar": 0.0003, "t": 5.2773}]`
![exit](charts/H066_turn_of_month_index_futures_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.181, "cagr": 0.011, "max_dd": -0.2068}, "vol_target_0.1": {"sharpe": 0.066, "cagr": 0.0015, "max_dd": -0.379}, "vol_target_0.15": {"sharpe": 0.115, "cagr": 0.0065, "max_dd": -0.4046}, "vol_target_0.2": {"sharpe": 0.169, "cagr": 0.0138, "max_dd": -0.3698}, "dd_brake_0.1": {"sharpe": 0.063, "cagr": 0.002, "max_dd": -0.2722}, "dd_brake_0.2": {"sharpe": 0.156, "cagr": 0.009, "max_dd": -0.2275}, "equity_ma_42": {"sharpe": -0.229, "cagr": -0.0131, "max_dd": -0.2948}, "equity_ma_126": {"sharpe": -0.071, "cagr": -0.0049, "max_dd": -0.2341}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +0.8%, Sharpe 0.141, maks. düşüş -20.6%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -8.0% | -11.7% |
| euro_2011 | -6.7% | -7.8% |
| gold_crash_2013 | -1.4% | -2.9% |
| covid_2020 | +4.2% | -2.1% |
| rates_2022 | +1.8% | -4.0% |
| tariff_apr_2025 | -4.8% | -5.6% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · -0.15 · -35% / (0.1, 0.2): 3/6 · -0.017 · -25% / (0.12, 0.25): 3/6 · 0.066 · -17% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/6 · 0.169 · -19% / 0.15: 3/6 · 0.142 · -19% / 0.25: 0/6 · 0.137 · -21% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/6 · -0.113 · -29% / 60: 4/6 · -0.069 · -25% / 90: 4/6 · -0.101 · -28% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · 0.118 · -23% / 0.05: 1/6 · 0.108 · -23% / 0.07: 0/6 · 0.141 · -21% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.081 · -25% / 0.06: 0/6 · 0.103 · -22% / 0.08: 0/6 · 0.123 · -21% |

## Walk-forward windows
- 2021-03-08 00:00:00 → 2021-09-02 00:00:00: IS 0.97 / OOS 2.064 — `turn_of_month|pre=2,post=4|f=none|x=signal_only|size=atr_risk0.02`
- 2021-09-03 00:00:00 → 2022-03-04 00:00:00: IS 0.843 / OOS 0.811 — `turn_of_month|pre=2,post=4|f=none|x=signal_only|size=atr_risk0.02`
- 2022-03-07 00:00:00 → 2022-09-02 00:00:00: IS 0.881 / OOS -0.303 — `turn_of_month|pre=2,post=4|f=none|x=signal_only|size=atr_risk0.02`
- 2022-09-06 00:00:00 → 2023-03-07 00:00:00: IS 0.807 / OOS 0.87 — `turn_of_month|pre=2,post=3|f=none|x=signal_only|size=atr_risk0.01`
- 2023-03-08 00:00:00 → 2023-09-06 00:00:00: IS 1.222 / OOS 1.301 — `turn_of_month|pre=2,post=2|f=none|x=signal_only|size=atr_risk0.01`
- 2023-09-07 00:00:00 → 2024-03-06 00:00:00: IS 1.217 / OOS 0.359 — `turn_of_month|pre=2,post=2|f=none|x=signal_only`
- 2024-03-07 00:00:00 → 2024-09-05 00:00:00: IS 1.261 / OOS -1.044 — `turn_of_month|pre=2,post=1|f=none|x=signal_only|size=vol0.1`
- 2024-09-06 00:00:00 → 2025-03-07 00:00:00: IS 0.796 / OOS -2.303 — `turn_of_month|pre=2,post=1|f=none|x=signal_only|size=vol0.1`
- 2025-03-10 00:00:00 → 2025-09-05 00:00:00: IS 0.429 / OOS -2.01 — `turn_of_month|pre=3,post=1|f=none|x=signal_only|size=vol0.1`
- 2025-09-08 00:00:00 → 2026-03-09 00:00:00: IS 0.133 / OOS 0.419 — `turn_of_month|pre=3,post=1|f=none|x=signal_only`
- 2026-03-10 00:00:00 → 2026-09-08 00:00:00: IS 0.027 / OOS 0.806 — `turn_of_month|pre=3,post=1|f=none|x=signal_only|size=vol0.1`
- 2026-09-09 00:00:00 → 2026-12-04 00:00:00: IS 0.247 / OOS 1.38 — `turn_of_month|pre=1,post=3|f=none|x=signal_only`

## Best variants (full sample, reference only)
- turn_of_month|pre=3,post=3|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.326
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.3
- turn_of_month|pre=3,post=3|f=none|x=signal_only|size=vol0.2: Sharpe 0.295
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=vol0.2: Sharpe 0.29
- turn_of_month|pre=3,post=3|f=none|x=signal_only|size=atr_risk0.02: Sharpe 0.288
- turn_of_month|pre=3,post=3|f=none|x=signal_only: Sharpe 0.273
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=vol0.1: Sharpe 0.266
- turn_of_month|pre=3,post=2|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.264
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.263
- turn_of_month|pre=3,post=3|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.259

## Current targets / signals
```json
{
 "positions": {
  "ES=F": 0.2,
  "NQ=F": 0.2,
  "YM=F": 0.2,
  "RTY=F": 0.2,
  "NKD=F": 0.2
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "ES=F",
  "NQ=F",
  "YM=F",
  "RTY=F",
  "NKD=F"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).