# H066 — turn_of_month on index_futures [1d]  ❌ REJECT

- Kind: rule · Source: Ariel (1987) 'A monthly effect in stock returns'; Lakonishok & Smidt (1988): gains cluster around the turn of the month
- For system: `research_only`
- Data: 2000-09-18 00:00:00 → 2026-12-02 00:00:00 · 5 assets · 252.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0001, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 72 (failed: 0)
- Final variant: `turn_of_month|pre=1,post=3|f=none|x=signal_only`

## Verdict reasons
- DSR 0.498 < 0.9 (luck not excluded after 72 trials)
- OOS Sharpe (excess of T-bill) -0.043 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H066_turn_of_month_index_futures_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 22.18 | 22.18 |
| cagr | 0.0114 | 0.0948 |
| vol | 0.0765 | 0.1937 |
| sharpe | 0.186 | 0.565 |
| sharpe_excess_rf | -0.043 | None |
| sortino | -0.061 | 0.794 |
| max_dd | -0.2068 | -0.5558 |
| max_dd_bars | 2038 | 1372 |
| calmar | 0.055 | 0.171 |
| ulcer | 0.0807 | 0.1404 |
| var95 | -0.0053 | -0.0178 |
| cvar95 | -0.0124 | -0.0293 |
| omega | 1.071 | 1.114 |
| tail_ratio | 1.201 | 0.949 |
| skew | -0.467 | -0.089 |
| kurtosis | 36.134 | 13.689 |
| hit_rate | 0.133 | 0.544 |
| turnover_ann | 20.96 | None |

- **Gate Sharpe (excess of T-bill): -0.043**
- Deflated Sharpe: **0.498** · PBO: **0.535** · Reality Check p: **0.998**
- PSR 0.809 · Info ratio -0.548 · Beta 0.177 · Up/Down capture 0.195/0.202
- Sharpe with 2× costs: 0.077 · Walk-forward efficiency: 0.276
- Bootstrap: {'p_sharpe_pos': 0.864, 'cagr_p05': -0.0104, 'maxdd_p05': -0.393, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2004': 2.65, '2005': 0.73, '2006': 1.6, '2007': 0.09, '2008': -0.28, '2009': -0.43, '2010': 0.5, '2011': -0.4, '2012': 0.87, '2013': 1.5, '2014': -0.36, '2015': -0.31, '2016': -0.89, '2017': 1.85, '2018': -1.23, '2019': -0.13, '2020': 0.54, '2021': 0.85, '2022': 0.15, '2023': 1.46, '2024': -1.31, '2025': -1.12, '2026': 1.12}

![monthly](charts/H066_turn_of_month_index_futures_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.6, "ann_ret": 0.0363, "bars": 4377}, "bear": {"sharpe": -0.55, "ann_ret": -0.0642, "bars": 1227}, "calm": {"sharpe": 0.29, "ann_ret": 0.0158, "bars": 2916}, "stressed": {"sharpe": 0.13, "ann_ret": 0.0126, "bars": 2688}, "vix_lt_20": {"sharpe": 0.95, "ann_ret": 0.0492, "bars": 3818}, "vix_20_30": {"sharpe": -0.25, "ann_ret": -0.022, "bars": 1336}, "vix_ge_30": {"sharpe": -1.05, "ann_ret": -0.1744, "bars": 450}, "curve_inverted": {"sharpe": -0.18, "ann_ret": -0.0122, "bars": 813}, "curve_normal": {"sharpe": 0.24, "ann_ret": 0.0187, "bars": 4791}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 5e-05, "1": 0.0, "2": 0.00027, "3": 9e-05, "4": -0.00013}, "month": {"1": -9e-05, "2": 5e-05, "3": -0.00015, "4": 0.0001, "5": 6e-05, "6": 0.00029, "7": 0.00014, "8": 0.00011, "9": -0.00037, "10": 7e-05, "11": 0.00072, "12": -0.00026}}`

## Trades (OOS)
`{"n_trades": 1097, "trades_per_year": 49.5, "win_rate": 0.581, "avg_trade": 0.0028, "median_trade": 0.0038, "avg_win": 0.0178, "avg_loss": -0.0179, "profit_factor": 1.376, "payoff": 0.994, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.159, "max_consec_losses": 20, "avg_bars": 4.8, "avg_bars_win": 4.8, "avg_bars_loss": 4.7, "avg_mfe": 0.0187, "avg_mae": -0.0187, "edge_ratio": 1.002, "exit_reasons": {"signal": 1097}, "long_short": {"1": {"count": 1097, "mean": 0.0028}}}`

## Robustness
- **delay**: `{"sharpe": 0.145, "sharpe_delayed_1bar": 0.1, "retained": 0.692}`
- **neighbourhood**: `{"neighbours": 5, "best_sharpe": 0.145, "neighbour_median": 0.052, "share_positive": 1.0, "stability": 0.362}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.12, "sharpe_median": 0.138}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.0647, "random_median_ann": 0.0934, "random_p95_ann": 0.1151, "trades_actual": 1310, "p_value": 0.92}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.1032, "maxdd_p95": -0.1539, "final_p05": 0.5484, "final_median": 0.5484, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.5816, "terminal_median": -0.1182, "maxdd_p05": -0.6239, "probability_drawdown_below_50pct": 0.192, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1315, "mean": -0.0006, "hit": 0.456, "t": -2.02, "per_bar": -0.00063}, "2": {"n": 1315, "mean": 0.0008, "hit": 0.55, "t": 1.51, "per_bar": 0.00039}, "3": {"n": 1315, "mean": 0.0014, "hit": 0.556, "t": 2.32, "per_bar": 0.00047}, "5": {"n": 1310, "mean": 0.0014, "hit": 0.573, "t": 1.76, "per_bar": 0.00028}, "10": {"n": 1310, "mean": 0.0027, "hit": 0.571, "t": 2.45, "per_bar": 0.00027}, "15": {"n": 1310, "mean": 0.0036, "hit": 0.606, "t": 2.66, "per_bar": 0.00024}, "20": {"n": 1310, "mean": 0.0061, "hit": 0.607, "t": 4.1, "per_bar": 0.0003}, "40": {"n": 1305, "mean": 0.0128, "hit": 0.621, "t": 5.93, "per_bar": 0.00032}, "60": {"n": 1300, "mean": 0.0197, "hit": 0.642, "t": 7.84, "per_bar": 0.00033}, "best_holding_bars": 60}`
![hold](charts/H066_turn_of_month_index_futures_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 1315, "mean": 0.0118, "hit": 0.6183, "per_bar": 0.0003, "t": 5.4995}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1315, "mean": 0.0117, "hit": 0.6183, "per_bar": 0.0003, "t": 5.4907}, {"stop": NaN, "target": 0.03, "max_hold": 40, "n": 1315, "mean": 0.0071, "hit": 0.7688, "per_bar": 0.0003, "t": 5.431}, {"stop": NaN, "target": 0.05, "max_hold": 40, "n": 1315, "mean": 0.0087, "hit": 0.6814, "per_bar": 0.0003, "t": 5.3097}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1315, "mean": 0.011, "hit": 0.619, "per_bar": 0.0003, "t": 5.3083}]`
![exit](charts/H066_turn_of_month_index_futures_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.186, "cagr": 0.0114, "max_dd": -0.2068}, "vol_target_0.1": {"sharpe": 0.072, "cagr": 0.0021, "max_dd": -0.379}, "vol_target_0.15": {"sharpe": 0.121, "cagr": 0.0073, "max_dd": -0.4046}, "vol_target_0.2": {"sharpe": 0.174, "cagr": 0.0146, "max_dd": -0.3698}, "dd_brake_0.1": {"sharpe": 0.069, "cagr": 0.0024, "max_dd": -0.2722}, "dd_brake_0.2": {"sharpe": 0.161, "cagr": 0.0094, "max_dd": -0.2275}, "equity_ma_42": {"sharpe": -0.223, "cagr": -0.0127, "max_dd": -0.2948}, "equity_ma_126": {"sharpe": -0.064, "cagr": -0.0046, "max_dd": -0.2341}, "best_by_calmar": "none"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +0.8%, Sharpe 0.145, maks. düşüş -20.6%, MC P(≤−%50) 0.0%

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
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · -0.144 · -35% / (0.1, 0.2): 3/6 · -0.011 · -25% / (0.12, 0.25): 3/6 · 0.071 · -17% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/6 · 0.174 · -19% / 0.15: 3/6 · 0.147 · -19% / 0.25: 0/6 · 0.141 · -21% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/6 · -0.107 · -29% / 60: 4/6 · -0.063 · -25% / 90: 4/6 · -0.095 · -28% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/6 · 0.122 · -23% / 0.05: 1/6 · 0.113 · -23% / 0.07: 0/6 · 0.145 · -21% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.085 · -25% / 0.06: 0/6 · 0.107 · -22% / 0.08: 0/6 · 0.127 · -21% |

## Walk-forward windows
- 2021-03-08 00:00:00 → 2021-09-02 00:00:00: IS 0.97 / OOS 2.064 — `turn_of_month|pre=2,post=4|f=none|x=signal_only|size=atr_risk0.02`
- 2021-09-03 00:00:00 → 2022-03-04 00:00:00: IS 0.843 / OOS 0.811 — `turn_of_month|pre=2,post=4|f=none|x=signal_only|size=atr_risk0.02`
- 2022-03-07 00:00:00 → 2022-09-02 00:00:00: IS 0.881 / OOS -0.303 — `turn_of_month|pre=2,post=4|f=none|x=signal_only|size=atr_risk0.02`
- 2022-09-06 00:00:00 → 2023-03-07 00:00:00: IS 0.807 / OOS 0.87 — `turn_of_month|pre=2,post=3|f=none|x=signal_only|size=atr_risk0.01`
- 2023-03-08 00:00:00 → 2023-09-06 00:00:00: IS 1.222 / OOS 1.301 — `turn_of_month|pre=2,post=2|f=none|x=signal_only|size=atr_risk0.01`
- 2023-09-07 00:00:00 → 2024-03-06 00:00:00: IS 1.217 / OOS 0.359 — `turn_of_month|pre=2,post=2|f=none|x=signal_only`
- 2024-03-07 00:00:00 → 2024-09-05 00:00:00: IS 1.26 / OOS -1.044 — `turn_of_month|pre=2,post=1|f=none|x=signal_only|size=vol0.1`
- 2024-09-06 00:00:00 → 2025-03-07 00:00:00: IS 0.796 / OOS -2.303 — `turn_of_month|pre=2,post=1|f=none|x=signal_only|size=vol0.1`
- 2025-03-10 00:00:00 → 2025-09-05 00:00:00: IS 0.429 / OOS -2.01 — `turn_of_month|pre=3,post=1|f=none|x=signal_only|size=vol0.1`
- 2025-09-08 00:00:00 → 2026-03-09 00:00:00: IS 0.133 / OOS 0.419 — `turn_of_month|pre=3,post=1|f=none|x=signal_only`
- 2026-03-10 00:00:00 → 2026-09-08 00:00:00: IS 0.027 / OOS 0.806 — `turn_of_month|pre=3,post=1|f=none|x=signal_only|size=vol0.1`
- 2026-09-09 00:00:00 → 2026-12-02 00:00:00: IS 0.247 / OOS 2.154 — `turn_of_month|pre=1,post=3|f=none|x=signal_only`

## Best variants (full sample, reference only)
- turn_of_month|pre=3,post=3|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.329
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.304
- turn_of_month|pre=3,post=3|f=none|x=signal_only|size=vol0.2: Sharpe 0.298
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=vol0.2: Sharpe 0.295
- turn_of_month|pre=3,post=3|f=none|x=signal_only|size=atr_risk0.02: Sharpe 0.291
- turn_of_month|pre=3,post=3|f=none|x=signal_only: Sharpe 0.277
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=vol0.1: Sharpe 0.269
- turn_of_month|pre=3,post=2|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.268
- turn_of_month|pre=3,post=1|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.266
- turn_of_month|pre=2,post=3|f=none|x=signal_only: Sharpe 0.263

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