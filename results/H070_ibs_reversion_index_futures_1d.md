# H070 — ibs_reversion on index_futures [1d]  🟡 WATCH

- Kind: rule · Source: Internal Bar Strength
- For system: `research_only`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 5 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0001, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 36 (failed: 0)
- Final variant: `ibs_reversion|lo=0.3,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02`

## Verdict reasons
- OOS Sharpe (excess of T-bill) 0.44494613943763084 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H070_ibs_reversion_index_futures_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | 0.0497 | 0.1315 |
| vol | 0.0785 | 0.1764 |
| sharpe | 0.658 | 0.7889486441626933 |
| sharpe_excess_rf | 0.445 | None |
| sortino | 0.66 | 1.106 |
| max_dd | -0.1668 | -0.3329 |
| max_dd_bars | 706 | 530 |
| calmar | 0.298 | 0.395 |
| ulcer | 0.049 | 0.07 |
| var95 | -0.0067 | -0.0166 |
| cvar95 | -0.0123 | -0.0264 |
| omega | 1.195 | 1.157 |
| tail_ratio | 1.137 | 0.983 |
| skew | 0.42 | -0.487 |
| kurtosis | 18.383 | 11.749 |
| hit_rate | 0.325 | 0.543 |
| turnover_ann | 45.01 | None |

- **Gate Sharpe (excess of T-bill): 0.44494613943763084**
- Deflated Sharpe: **0.9698399201737299** · PBO: **0.3110386079390973** · Reality Check p: **0.998003992015968**
- PSR 0.995 · Info ratio -0.598 · Beta 0.255 · Up/Down capture 0.294/0.282
- Sharpe with 2× costs: 0.42838318940499176 · Walk-forward efficiency: 0.908
- Bootstrap: {'p_sharpe_pos': 0.998, 'cagr_p05': 0.0216, 'maxdd_p05': -0.2629, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.44, '2013': 2.22, '2014': 0.45, '2015': 0.65, '2016': -0.22, '2017': 2.52, '2018': -1.11, '2019': 0.29, '2020': 2.72, '2021': 1.55, '2022': 0.05, '2023': 1.11, '2024': 0.75, '2025': 0.59, '2026': 0.99}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H070_ibs_reversion_index_futures_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.3, "ann_ret": 0.0837, "bars": 3172}, "bear": {"sharpe": -0.94, "ann_ret": -0.1215, "bars": 587}, "calm": {"sharpe": 1.19, "ann_ret": 0.0682, "bars": 2032}, "stressed": {"sharpe": 0.33, "ann_ret": 0.0321, "bars": 1727}, "vix_lt_20": {"sharpe": 2.05, "ann_ret": 0.1125, "bars": 2817}, "vix_20_30": {"sharpe": -0.84, "ann_ret": -0.0945, "bars": 783}, "vix_ge_30": {"sharpe": -1.82, "ann_ret": -0.3077, "bars": 159}, "curve_inverted": {"sharpe": 1.09, "ann_ret": 0.0894, "bars": 615}, "curve_normal": {"sharpe": 0.57, "ann_ret": 0.0442, "bars": 3144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00037, "1": 0.00032, "2": 0.00011, "3": 0.00022, "4": 2e-05}, "month": {"1": 2e-05, "2": 0.00013, "3": 0.00021, "4": 0.00014, "5": 0.00037, "6": 0.00024, "7": 0.00054, "8": 1e-05, "9": 0.00023, "10": 0.00025, "11": 0.00043, "12": -0.00011}}`

## Trades (OOS)
`{"n_trades": 1617, "trades_per_year": 108.3, "win_rate": 0.693, "avg_trade": 0.0033, "median_trade": 0.0053, "avg_win": 0.0113, "avg_loss": -0.015, "profit_factor": 1.712, "payoff": 0.758, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.288, "max_consec_losses": 11, "avg_bars": 2.9, "avg_bars_win": 2.2, "avg_bars_loss": 4.6, "avg_mfe": 0.0113, "avg_mae": -0.0163, "edge_ratio": 0.695, "exit_reasons": {"signal": 1617}, "long_short": {"1": {"count": 1617, "mean": 0.0033}}}`

## Robustness
- **delay**: `{"sharpe": 0.496, "sharpe_delayed_1bar": 0.185, "retained": 0.373}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.494, "neighbour_median": 0.574, "share_positive": 1.0, "stability": 1.162}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.46, "sharpe_median": 0.486}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.1371, "random_median_ann": 0.1015, "random_p95_ann": 0.1355, "trades_actual": 2942, "p_value": 0.04}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0805, "maxdd_p95": -0.1195, "final_p05": 3.1821, "final_median": 3.1821, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.4747, "terminal_median": 0.2519, "maxdd_p05": -0.5214, "probability_drawdown_below_50pct": 0.067, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2012-01-10 00:00:00", "to": "2015-10-05 00:00:00", "n": 940, "block_return": 0.19975213338093026, "remaining_return": 0.7207202265061431}, {"from": "2015-10-06 00:00:00", "to": "2019-07-03 00:00:00", "n": 940, "block_return": -0.022832818156956432, "remaining_return": 1.1126761121967979}, {"from": "2019-07-05 00:00:00", "to": "2023-03-28 00:00:00", "n": 940, "block_return": 0.3509951662183495, "remaining_return": 0.5280867129089386}, {"from": "2023-03-29 00:00:00", "to": "2026-12-18 00:00:00", "n": 939, "block_return": 0.3034296495500759, "remaining_return": 0.5838505464526415}], "positive_remaining": 4, "worst_remaining_return": 0.5280867129089386, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 4639, "mean": 0.0007, "hit": 0.538, "t": 4.27, "per_bar": 0.00071}, "2": {"n": 4639, "mean": 0.0013, "hit": 0.56, "t": 5.44, "per_bar": 0.00066}, "3": {"n": 4639, "mean": 0.0017, "hit": 0.559, "t": 5.49, "per_bar": 0.00055}, "5": {"n": 4629, "mean": 0.0023, "hit": 0.566, "t": 6.05, "per_bar": 0.00046}, "10": {"n": 4623, "mean": 0.0043, "hit": 0.578, "t": 8.15, "per_bar": 0.00043}, "15": {"n": 4619, "mean": 0.0075, "hit": 0.609, "t": 11.8, "per_bar": 0.0005}, "20": {"n": 4619, "mean": 0.0091, "hit": 0.626, "t": 12.38, "per_bar": 0.00045}, "40": {"n": 4603, "mean": 0.0176, "hit": 0.668, "t": 16.82, "per_bar": 0.00044}, "60": {"n": 4577, "mean": 0.0267, "hit": 0.665, "t": 21.21, "per_bar": 0.00044}, "best_holding_bars": 60}`
![hold](charts/H070_ibs_reversion_index_futures_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.1, "max_hold": 40, "n": 4639, "mean": 0.0166, "hit": 0.6667, "per_bar": 0.0004, "t": 16.6709}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 4639, "mean": 0.0171, "hit": 0.6631, "per_bar": 0.0004, "t": 16.4481}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 4639, "mean": 0.0167, "hit": 0.6624, "per_bar": 0.0004, "t": 16.0056}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 4639, "mean": 0.0166, "hit": 0.6624, "per_bar": 0.0004, "t": 15.9843}, {"stop": 0.12, "target": 0.1, "max_hold": 40, "n": 4639, "mean": 0.015, "hit": 0.6585, "per_bar": 0.0004, "t": 15.5265}]`
![exit](charts/H070_ibs_reversion_index_futures_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.658, "cagr": 0.0497, "max_dd": -0.1668}, "vol_target_0.1": {"sharpe": 0.679, "cagr": 0.0658, "max_dd": -0.2285}, "vol_target_0.15": {"sharpe": 0.663, "cagr": 0.0802, "max_dd": -0.2857}, "vol_target_0.2": {"sharpe": 0.649, "cagr": 0.0865, "max_dd": -0.3105}, "dd_brake_0.1": {"sharpe": 0.652, "cagr": 0.0453, "max_dd": -0.157}, "dd_brake_0.2": {"sharpe": 0.658, "cagr": 0.0497, "max_dd": -0.1668}, "equity_ma_41": {"sharpe": 0.479, "cagr": 0.0239, "max_dd": -0.1598}, "equity_ma_125": {"sharpe": 0.629, "cagr": 0.0355, "max_dd": -0.1156}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.6%, Sharpe 0.496, maks. düşüş -23.0%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -6.2% | -7.4% |
| euro_2011 | -6.0% | -6.3% |
| gold_crash_2013 | +3.6% | -2.4% |
| covid_2020 | -7.9% | -10.7% |
| rates_2022 | -3.2% | -13.1% |
| tariff_apr_2025 | -0.5% | -0.7% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.393 · -18% / (0.1, 0.2): 4/6 · 0.4 · -21% / (0.12, 0.25): 2/6 · 0.434 · -21% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 4/6 · 0.414 · -23% / 0.15: 2/6 · 0.445 · -24% / 0.25: 1/6 · 0.495 · -23% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 0.113 · -25% / 60: 5/6 · 0.036 · -24% / 90: 5/6 · 0.213 · -19% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/6 · 0.475 · -25% / 0.05: 0/6 · 0.486 · -23% / 0.07: 0/6 · 0.496 · -23% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.43 · -29% / 0.06: 0/6 · 0.492 · -23% / 0.08: 0/6 · 0.494 · -23% |

## Walk-forward windows
- 2021-06-22 00:00:00 → 2021-12-16 00:00:00: IS 1.082 / OOS 1.088 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2021-12-17 00:00:00 → 2022-06-16 00:00:00: IS 1.405 / OOS -2.006 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2022-06-17 00:00:00 → 2022-12-14 00:00:00: IS 0.706 / OOS 2.209 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2022-12-15 00:00:00 → 2023-06-15 00:00:00: IS 0.987 / OOS 1.583 — `ibs_reversion|lo=0.1,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2023-06-16 00:00:00 → 2023-12-12 00:00:00: IS 1.094 / OOS 0.231 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2023-12-13 00:00:00 → 2024-06-12 00:00:00: IS 0.723 / OOS 2.239 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.01`
- 2024-06-13 00:00:00 → 2024-12-10 00:00:00: IS 0.773 / OOS -0.026 — `ibs_reversion|lo=0.1,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2024-12-11 00:00:00 → 2025-06-11 00:00:00: IS 0.738 / OOS -0.609 — `ibs_reversion|lo=0.1,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2025-06-12 00:00:00 → 2025-12-08 00:00:00: IS 0.798 / OOS 1.182 — `ibs_reversion|lo=0.2,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.005`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 0.925 / OOS 2.534 — `ibs_reversion|lo=0.2,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2026-06-10 00:00:00 → 2026-12-07 00:00:00: IS 1.063 / OOS 0.201 — `ibs_reversion|lo=0.3,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2026-12-08 00:00:00 → 2026-12-18 00:00:00: IS 1.05 / OOS -0.029 — `ibs_reversion|lo=0.3,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02`

## Best variants (full sample, reference only)
- ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02: Sharpe 0.629
- ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.01: Sharpe 0.592
- ibs_reversion|lo=0.3,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02: Sharpe 0.592
- ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only: Sharpe 0.582
- ibs_reversion|lo=0.2,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02: Sharpe 0.574
- ibs_reversion|lo=0.3,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.01: Sharpe 0.549
- ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.005: Sharpe 0.548
- ibs_reversion|lo=0.2,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.01: Sharpe 0.547
- ibs_reversion|lo=0.3,hi=0.8|f=vix_term_contango|x=signal_only: Sharpe 0.537
- ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=vol0.2: Sharpe 0.533

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [
  "RTY=F"
 ],
 "exit_long_next_open": [
  "ES=F",
  "NQ=F",
  "YM=F",
  "NKD=F"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).