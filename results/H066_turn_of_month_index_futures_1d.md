# H066 — turn_of_month on index_futures [1d]  ❌ REJECT

- Kind: rule · Source: Ariel (1987) 'A monthly effect in stock returns'; Lakonishok & Smidt (1988): gains cluster around the turn of the month
- For system: `research_only`
- Data: 2000-09-18 00:00:00 → 2026-12-18 00:00:00 · 5 assets · 252.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0001, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 72 (failed: 0)
- Final variant: `turn_of_month|pre=1,post=3|f=none|x=signal_only`

## Verdict reasons
- DSR 0.4421870517486713 < 0.9 (luck not excluded after 72 trials)
- OOS Sharpe (excess of T-bill) -0.0373275622739154 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H066_turn_of_month_index_futures_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 22.22 | 22.22 |
| cagr | 0.0119 | 0.0938 |
| vol | 0.0765 | 0.1939 |
| sharpe | 0.193 | 0.5594145641360366 |
| sharpe_excess_rf | -0.037 | None |
| sortino | -0.052 | 0.786 |
| max_dd | -0.2068 | -0.5558 |
| max_dd_bars | 2038 | 1372 |
| calmar | 0.058 | 0.169 |
| ulcer | 0.0806 | 0.1404 |
| var95 | -0.0052 | -0.0178 |
| cvar95 | -0.0124 | -0.0293 |
| omega | 1.074 | 1.112 |
| tail_ratio | 1.202 | 0.948 |
| skew | -0.468 | -0.089 |
| kurtosis | 36.208 | 13.624 |
| hit_rate | 0.133 | 0.544 |
| turnover_ann | 21.01 | None |

- **Gate Sharpe (excess of T-bill): -0.0373275622739154**
- Deflated Sharpe: **0.4421870517486713** · PBO: **0.4719956498096792** · Reality Check p: **0.998003992015968**
- PSR 0.818 · Info ratio -0.539 · Beta 0.176 · Up/Down capture 0.195/0.201
- Sharpe with 2× costs: 0.08305739869759035 · Walk-forward efficiency: 0.287
- Bootstrap: {'p_sharpe_pos': 0.872, 'cagr_p05': -0.0104, 'maxdd_p05': -0.4003, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2004': 2.65, '2005': 0.73, '2006': 1.6, '2007': 0.09, '2008': -0.28, '2009': -0.43, '2010': 0.5, '2011': -0.4, '2012': 0.87, '2013': 1.5, '2014': -0.36, '2015': -0.31, '2016': -0.89, '2017': 1.85, '2018': -1.23, '2019': -0.13, '2020': 0.54, '2021': 0.85, '2022': 0.15, '2023': 1.46, '2024': -1.31, '2025': -1.12, '2026': 1.34}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H066_turn_of_month_index_futures_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.61, "ann_ret": 0.0367, "bars": 4378}, "bear": {"sharpe": -0.54, "ann_ret": -0.0629, "bars": 1238}, "calm": {"sharpe": 0.29, "ann_ret": 0.0158, "bars": 2916}, "stressed": {"sharpe": 0.14, "ann_ret": 0.0137, "bars": 2700}, "vix_lt_20": {"sharpe": 0.97, "ann_ret": 0.05, "bars": 3820}, "vix_20_30": {"sharpe": -0.25, "ann_ret": -0.0219, "bars": 1346}, "vix_ge_30": {"sharpe": -1.05, "ann_ret": -0.1744, "bars": 450}, "curve_inverted": {"sharpe": -0.18, "ann_ret": -0.0122, "bars": 813}, "curve_normal": {"sharpe": 0.25, "ann_ret": 0.0193, "bars": 4803}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 5e-05, "1": 0.0, "2": 0.00027, "3": 0.0001, "4": -0.00013}, "month": {"1": -9e-05, "2": 5e-05, "3": -0.00015, "4": 0.0001, "5": 6e-05, "6": 0.00029, "7": 0.00014, "8": 0.00011, "9": -0.00037, "10": 7e-05, "11": 0.00072, "12": -0.00023}}`

## Trades (OOS)
`{"n_trades": 1102, "trades_per_year": 49.6, "win_rate": 0.583, "avg_trade": 0.0029, "median_trade": 0.0039, "avg_win": 0.0178, "avg_loss": -0.0179, "profit_factor": 1.39, "payoff": 0.996, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.163, "max_consec_losses": 20, "avg_bars": 4.8, "avg_bars_win": 4.8, "avg_bars_loss": 4.7, "avg_mfe": 0.0187, "avg_mae": -0.0186, "edge_ratio": 1.008, "exit_reasons": {"signal": 1102}, "long_short": {"1": {"count": 1102, "mean": 0.0029}}}`

## Robustness
- **delay**: `{"sharpe": 0.151, "sharpe_delayed_1bar": 0.096, "retained": 0.636}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.151, "neighbour_median": 0.057, "share_positive": 1.0, "stability": 0.375}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.137, "sharpe_median": 0.15}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.0675, "random_median_ann": 0.1012, "random_p95_ann": 0.1185, "trades_actual": 1315, "p_value": 1.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.103, "maxdd_p95": -0.1619, "final_p05": 0.5836, "final_median": 0.5836, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.5706, "terminal_median": -0.1309, "maxdd_p05": -0.6225, "probability_drawdown_below_50pct": 0.202, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2004-09-15 00:00:00", "to": "2010-03-24 00:00:00", "n": 1404, "block_return": 0.07490135098038081, "remaining_return": 0.2100227353480196}, {"from": "2010-03-25 00:00:00", "to": "2015-10-20 00:00:00", "n": 1404, "block_return": 0.037579797520505616, "remaining_return": 0.2535470293954497}, {"from": "2015-10-21 00:00:00", "to": "2021-05-21 00:00:00", "n": 1404, "block_return": 0.03615952267068221, "remaining_return": 0.25526527960689627}, {"from": "2021-05-24 00:00:00", "to": "2026-12-18 00:00:00", "n": 1404, "block_return": 0.12549974426160485, "remaining_return": 0.15562449442924536}], "positive_remaining": 4, "worst_remaining_return": 0.15562449442924536, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1320, "mean": -0.0006, "hit": 0.457, "t": -1.96, "per_bar": -0.00061}, "2": {"n": 1315, "mean": 0.0008, "hit": 0.55, "t": 1.51, "per_bar": 0.00039}, "3": {"n": 1315, "mean": 0.0014, "hit": 0.556, "t": 2.35, "per_bar": 0.00047}, "5": {"n": 1315, "mean": 0.0014, "hit": 0.573, "t": 1.79, "per_bar": 0.00029}, "10": {"n": 1315, "mean": 0.0026, "hit": 0.569, "t": 2.35, "per_bar": 0.00026}, "15": {"n": 1315, "mean": 0.0036, "hit": 0.605, "t": 2.65, "per_bar": 0.00024}, "20": {"n": 1310, "mean": 0.0061, "hit": 0.607, "t": 4.1, "per_bar": 0.0003}, "40": {"n": 1305, "mean": 0.0128, "hit": 0.621, "t": 5.93, "per_bar": 0.00032}, "60": {"n": 1300, "mean": 0.0197, "hit": 0.642, "t": 7.84, "per_bar": 0.00033}, "best_holding_bars": 60}`
![hold](charts/H066_turn_of_month_index_futures_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 1320, "mean": 0.0116, "hit": 0.6167, "per_bar": 0.0003, "t": 5.4431}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1320, "mean": 0.0116, "hit": 0.6167, "per_bar": 0.0003, "t": 5.434}, {"stop": NaN, "target": 0.03, "max_hold": 40, "n": 1320, "mean": 0.007, "hit": 0.7667, "per_bar": 0.0003, "t": 5.3344}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1320, "mean": 0.0108, "hit": 0.6174, "per_bar": 0.0003, "t": 5.2498}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 1320, "mean": 0.0103, "hit": 0.6242, "per_bar": 0.0003, "t": 5.2387}]`
![exit](charts/H066_turn_of_month_index_futures_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.193, "cagr": 0.0119, "max_dd": -0.2068}, "vol_target_0.1": {"sharpe": 0.081, "cagr": 0.003, "max_dd": -0.379}, "vol_target_0.15": {"sharpe": 0.129, "cagr": 0.0083, "max_dd": -0.4046}, "vol_target_0.2": {"sharpe": 0.182, "cagr": 0.0156, "max_dd": -0.3698}, "dd_brake_0.1": {"sharpe": 0.077, "cagr": 0.0029, "max_dd": -0.2722}, "dd_brake_0.2": {"sharpe": 0.168, "cagr": 0.0099, "max_dd": -0.2275}, "equity_ma_42": {"sharpe": -0.212, "cagr": -0.0122, "max_dd": -0.2948}, "equity_ma_126": {"sharpe": -0.054, "cagr": -0.004, "max_dd": -0.2341}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +0.8%, Sharpe 0.151, maks. düşüş -20.6%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -8.0% | -12.0% |
| euro_2011 | -6.7% | -8.1% |
| gold_crash_2013 | -1.4% | -2.9% |
| covid_2020 | +4.2% | -2.1% |
| rates_2022 | +1.8% | -4.0% |
| tariff_apr_2025 | -4.8% | -5.6% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · -0.135 · -35% / (0.1, 0.2): 3/6 · -0.003 · -25% / (0.12, 0.25): 3/6 · 0.079 · -17% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/6 · 0.181 · -19% / 0.15: 3/6 · 0.153 · -19% / 0.25: 0/6 · 0.148 · -21% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/6 · -0.097 · -29% / 60: 4/6 · -0.053 · -25% / 90: 4/6 · -0.085 · -28% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · 0.129 · -23% / 0.05: 1/6 · 0.119 · -23% / 0.07: 0/6 · 0.151 · -21% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.091 · -25% / 0.06: 0/6 · 0.114 · -22% / 0.08: 0/6 · 0.133 · -21% |

## Walk-forward windows
- 2021-03-08 00:00:00 → 2021-09-02 00:00:00: IS 0.97 / OOS 2.065 — `turn_of_month|pre=2,post=4|f=none|x=signal_only|size=atr_risk0.02`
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
- 2026-09-09 00:00:00 → 2026-12-18 00:00:00: IS 0.247 / OOS 2.719 — `turn_of_month|pre=1,post=3|f=none|x=signal_only`

## Best variants (full sample, reference only)
- turn_of_month|pre=3,post=3|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.35
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.328
- turn_of_month|pre=3,post=3|f=none|x=signal_only|size=vol0.2: Sharpe 0.317
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=vol0.2: Sharpe 0.316
- turn_of_month|pre=3,post=3|f=none|x=signal_only|size=atr_risk0.02: Sharpe 0.312
- turn_of_month|pre=3,post=3|f=none|x=signal_only: Sharpe 0.299
- turn_of_month|pre=3,post=2|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.289
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=vol0.1: Sharpe 0.287
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.284
- turn_of_month|pre=2,post=3|f=none|x=signal_only: Sharpe 0.281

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