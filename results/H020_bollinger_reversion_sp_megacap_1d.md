# H020 — bollinger_reversion on sp_megacap [1d]  ❌ REJECT

- Kind: rule · Source: Bollinger (2001)
- For system: `sp500_shock_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 30 assets · 251.7 bars/year · survivorship mask: True
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 109 (failed: 0)
- Final variant: `bollinger_reversion|n=30,k=2.5|f=low_vol|x=signal_only|size=atr_risk0.02`

## Verdict reasons
- DSR 0.3730320585429595 < 0.9 (luck not excluded after 109 trials)
- OOS Sharpe (excess of T-bill) 0.12146524580197518 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H020_bollinger_reversion_sp_megacap_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.91 | 12.91 |
| cagr | 0.0261 | 0.1956 |
| vol | 0.0831 | 0.1624 |
| sharpe | 0.352 | 1.181772814604082 |
| sharpe_excess_rf | 0.121 | None |
| sortino | 0.174 | 1.7 |
| max_dd | -0.2196 | -0.279 |
| max_dd_bars | 619 | 314 |
| calmar | 0.119 | 0.701 |
| ulcer | 0.0289 | 0.0443 |
| var95 | -0.0031 | -0.0148 |
| cvar95 | -0.01 | -0.0242 |
| omega | 1.174 | 1.254 |
| tail_ratio | 1.282 | 0.966 |
| skew | -0.418 | -0.29 |
| kurtosis | 148.097 | 15.305 |
| hit_rate | 0.317 | 0.562 |
| turnover_ann | 7.11 | None |

- **Gate Sharpe (excess of T-bill): 0.12146524580197518**
- Deflated Sharpe: **0.3730320585429595** · PBO: **0.5856443719412724** · Reality Check p: **1.0**
- PSR 0.894 · Info ratio -1.207 · Beta 0.287 · Up/Down capture 0.161/0.163
- Sharpe with 2× costs: 0.3091318598478249 · Walk-forward efficiency: 0.248
- Bootstrap: {'p_sharpe_pos': 0.987, 'cagr_p05': 0.0029, 'maxdd_p05': -0.2868, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 2.1, '2015': 2.7, '2016': -0.18, '2017': 1.11, '2018': 0.01, '2019': 0.4, '2020': 0.08, '2021': 0.49, '2022': -0.42, '2023': 0.55, '2024': 1.65, '2025': 0.86, '2026': 1.13}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H020_bollinger_reversion_sp_megacap_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.9, "ann_ret": 0.0444, "bars": 2727}, "bear": {"sharpe": -0.29, "ann_ret": -0.0497, "bars": 523}, "calm": {"sharpe": 0.61, "ann_ret": 0.0314, "bars": 1688}, "stressed": {"sharpe": 0.25, "ann_ret": 0.0269, "bars": 1562}, "vix_lt_20": {"sharpe": 1.72, "ann_ret": 0.0691, "bars": 2353}, "vix_20_30": {"sharpe": -0.97, "ann_ret": -0.0538, "bars": 738}, "vix_ge_30": {"sharpe": -0.54, "ann_ret": -0.1748, "bars": 159}, "curve_inverted": {"sharpe": 0.49, "ann_ret": 0.0185, "bars": 614}, "curve_normal": {"sharpe": 0.35, "ann_ret": 0.0318, "bars": 2636}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 7e-05, "1": 0.00042, "2": -5e-05, "3": -0.0, "4": 0.00013}, "month": {"1": 0.00017, "2": 0.00028, "3": -0.00014, "4": 0.00035, "5": 2e-05, "6": 0.00019, "7": 8e-05, "8": 0.0001, "9": -0.00013, "10": 0.00026, "11": 0.00016, "12": 9e-05}}`

## Trades (OOS)
`{"n_trades": 546, "trades_per_year": 42.3, "win_rate": 0.694, "avg_trade": 0.0066, "median_trade": 0.012, "avg_win": 0.0248, "avg_loss": -0.0349, "profit_factor": 1.614, "payoff": 0.711, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.264, "max_consec_losses": 10, "avg_bars": 9.2, "avg_bars_win": 6.4, "avg_bars_loss": 15.8, "avg_mfe": 0.0241, "avg_mae": -0.044, "edge_ratio": 0.547, "exit_reasons": {"signal": 546}, "long_short": {"1": {"count": 546, "mean": 0.0066}}}`

## Robustness
- **delay**: `{"sharpe": 0.902, "sharpe_delayed_1bar": 0.801, "retained": 0.888}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.879, "neighbour_median": 0.807, "share_positive": 1.0, "stability": 0.918}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.753, "sharpe_median": 0.841}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.4218, "random_median_ann": 0.2363, "random_p95_ann": 0.3916, "trades_actual": 205, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0609, "maxdd_p95": -0.0898, "final_p05": 1.9773, "final_median": 1.9773, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.1478, "terminal_median": 0.2651, "maxdd_p05": -0.3463, "probability_drawdown_below_50pct": 0.005, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2014-01-14 00:00:00", "to": "2017-04-05 00:00:00", "n": 813, "block_return": 0.09292709623390669, "remaining_return": 0.2763204011649565}, {"from": "2017-04-06 00:00:00", "to": "2020-06-29 00:00:00", "n": 813, "block_return": 0.05017220815500293, "remaining_return": 0.32828229415820076}, {"from": "2020-06-30 00:00:00", "to": "2023-09-20 00:00:00", "n": 812, "block_return": 0.0680990275796962, "remaining_return": 0.305988596460199}, {"from": "2023-09-21 00:00:00", "to": "2026-12-15 00:00:00", "n": 812, "block_return": 0.1378569608079449, "remaining_return": 0.22592311508015253}], "positive_remaining": 4, "worst_remaining_return": 0.22592311508015253, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 289, "mean": -0.0, "hit": 0.526, "t": -0.02, "per_bar": -2e-05}, "2": {"n": 288, "mean": 0.0015, "hit": 0.545, "t": 1.13, "per_bar": 0.00073}, "3": {"n": 288, "mean": 0.0028, "hit": 0.514, "t": 1.75, "per_bar": 0.00093}, "5": {"n": 288, "mean": 0.0074, "hit": 0.583, "t": 3.56, "per_bar": 0.00149}, "10": {"n": 288, "mean": 0.0157, "hit": 0.601, "t": 5.6, "per_bar": 0.00157}, "15": {"n": 288, "mean": 0.02, "hit": 0.615, "t": 5.86, "per_bar": 0.00134}, "20": {"n": 288, "mean": 0.026, "hit": 0.67, "t": 5.96, "per_bar": 0.0013}, "40": {"n": 287, "mean": 0.0362, "hit": 0.672, "t": 5.72, "per_bar": 0.00091}, "60": {"n": 287, "mean": 0.064, "hit": 0.753, "t": 8.8, "per_bar": 0.00107}, "best_holding_bars": 60}`
![hold](charts/H020_bollinger_reversion_sp_megacap_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": 0.12, "target": 0.05, "max_hold": 40, "n": 289, "mean": 0.021, "hit": 0.7682, "per_bar": 0.001, "t": 7.3308}, {"stop": 0.12, "target": 0.15, "max_hold": 40, "n": 289, "mean": 0.0333, "hit": 0.6713, "per_bar": 0.0009, "t": 7.307}, {"stop": 0.12, "target": 0.1, "max_hold": 40, "n": 289, "mean": 0.0291, "hit": 0.6817, "per_bar": 0.0009, "t": 7.2924}, {"stop": 0.08, "target": 0.05, "max_hold": 40, "n": 289, "mean": 0.0189, "hit": 0.7439, "per_bar": 0.0009, "t": 6.7243}, {"stop": 0.12, "target": 0.03, "max_hold": 40, "n": 289, "mean": 0.0143, "hit": 0.8408, "per_bar": 0.0009, "t": 6.6232}]`
![exit](charts/H020_bollinger_reversion_sp_megacap_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.352, "cagr": 0.0261, "max_dd": -0.2196}, "vol_target_0.1": {"sharpe": 0.521, "cagr": 0.039, "max_dd": -0.12}, "vol_target_0.15": {"sharpe": 0.477, "cagr": 0.0422, "max_dd": -0.1541}, "vol_target_0.2": {"sharpe": 0.443, "cagr": 0.0424, "max_dd": -0.2029}, "dd_brake_0.1": {"sharpe": 0.282, "cagr": 0.0176, "max_dd": -0.2331}, "dd_brake_0.2": {"sharpe": 0.324, "cagr": 0.0231, "max_dd": -0.2196}, "equity_ma_41": {"sharpe": -0.042, "cagr": -0.002, "max_dd": -0.182}, "equity_ma_125": {"sharpe": -0.093, "cagr": -0.0047, "max_dd": -0.2105}, "best_by_calmar": "vol_target_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +6.9%, Sharpe 0.902, maks. düşüş -23.9%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | +0.0% | 0.0% |
| china_2015 | +0.0% | 0.0% |
| q4_2018 | +0.1% | -2.7% |
| covid_2020 | -17.5% | -23.6% |
| bear_2022 | -3.1% | -6.7% |
| tariff_apr_2025 | +0.0% | 0.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 1/6 · 0.892 · -18% / (0.1, 0.2): 1/6 · 0.897 · -19% / (0.12, 0.25): 1/6 · 0.977 · -18% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/6 · 0.989 · -12% / 0.15: 1/6 · 0.964 · -16% / 0.25: 1/6 · 0.937 · -20% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 3/6 · 0.474 · -16% / 60: 3/6 · 0.471 · -19% / 90: 2/6 · 0.631 · -16% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.798 · -31% / 0.05: 0/6 · 0.858 · -28% / 0.07: 0/6 · 0.89 · -25% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · 0.873 · -25% / 0.06: 0/6 · 0.846 · -30% / 0.08: 0/6 · 0.864 · -28% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.983 / OOS 1.262 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.005`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.15 / OOS 0.13 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.01`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 1.045 / OOS -1.098 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.915 / OOS -0.823 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=vol0.1`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 0.613 / OOS 0.24 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 1.107 / OOS 2.343 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 1.033 / OOS 2.234 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 1.218 / OOS 1.727 — `bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=vol0.1`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 1.188 / OOS 0.453 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 1.587 / OOS 2.354 — `bollinger_reversion|n=20,k=2.5|f=trend_sma200|x=signal_only`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 2.068 / OOS 3.406 — `bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=atr_risk0.01`
- 2026-06-18 00:00:00 → 2026-12-15 00:00:00: IS 2.363 / OOS -0.372 — `bollinger_reversion|n=30,k=2.5|f=low_vol|x=signal_only|size=atr_risk0.02`

## Best variants (full sample, reference only)
- bollinger_reversion|n=30,k=2.5|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 0.996
- bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=vol0.1: Sharpe 0.909
- bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=vol0.2: Sharpe 0.909
- bollinger_reversion|n=30,k=2.5|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 0.901
- bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=vol0.2: Sharpe 0.882
- bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=vol0.1: Sharpe 0.882
- bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=atr_risk0.01: Sharpe 0.882
- bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.879
- bollinger_reversion|n=30,k=2.5|f=low_vol|x=signal_only|size=atr_risk0.02: Sharpe 0.879
- bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.005: Sharpe 0.875

## Current targets / signals
```json
{
 "positions": {
  "AAPL": 0.25
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "AMZN",
  "GOOGL",
  "BRK-B",
  "V",
  "PG",
  "AVGO",
  "PEP",
  "ORCL",
  "CSCO",
  "NFLX",
  "META"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).