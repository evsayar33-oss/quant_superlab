# H021 — ibs_reversion on us_sectors [1d]  🟡 WATCH

- Kind: rule · Source: Internal Bar Strength
- For system: `sp500_shock_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 11 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0002, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 57 (failed: 0)
- Final variant: `ibs_reversion|lo=0.3,hi=0.8|f=none|x=signal_only`

## Verdict reasons
- DSR 0.7903817577454927 < 0.9 (luck not excluded after 57 trials)
- OOS Sharpe (excess of T-bill) 0.23709113011210753 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H021_ibs_reversion_us_sectors_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.91 | 12.91 |
| cagr | 0.0372 | 0.112 |
| vol | 0.091 | 0.161 |
| sharpe | 0.448 | 0.7404568164103286 |
| sharpe_excess_rf | 0.237 | None |
| sortino | 0.33 | 1.035 |
| max_dd | -0.2876 | -0.3634 |
| max_dd_bars | 697 | 329 |
| calmar | 0.13 | 0.308 |
| ulcer | 0.0507 | 0.0538 |
| var95 | -0.0065 | -0.0145 |
| cvar95 | -0.0135 | -0.0242 |
| omega | 1.121 | 1.156 |
| tail_ratio | 1.065 | 0.981 |
| skew | -0.602 | -0.565 |
| kurtosis | 70.602 | 19.116 |
| hit_rate | 0.468 | 0.551 |
| turnover_ann | 49.66 | None |

- **Gate Sharpe (excess of T-bill): 0.23709113011210753**
- Deflated Sharpe: **0.7903817577454927** · PBO: **0.21533442088091354** · Reality Check p: **1.0**
- PSR 0.943 · Info ratio -0.705 · Beta 0.42 · Up/Down capture 0.378/0.383
- Sharpe with 2× costs: 0.22916314009632047 · Walk-forward efficiency: 0.479
- Bootstrap: {'p_sharpe_pos': 0.97, 'cagr_p05': 0.0013, 'maxdd_p05': -0.3568, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 0.46, '2015': -0.04, '2016': 0.87, '2017': 1.23, '2018': -0.98, '2019': 0.68, '2020': 0.84, '2021': 2.39, '2022': -0.86, '2023': 0.08, '2024': 0.26, '2025': 0.91, '2026': 0.45}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H021_ibs_reversion_us_sectors_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.13, "ann_ret": 0.0768, "bars": 2727}, "bear": {"sharpe": -0.89, "ann_ret": -0.1474, "bars": 523}, "calm": {"sharpe": 1.1, "ann_ret": 0.0535, "bars": 1688}, "stressed": {"sharpe": 0.22, "ann_ret": 0.027, "bars": 1562}, "vix_lt_20": {"sharpe": 2.06, "ann_ret": 0.1083, "bars": 2353}, "vix_20_30": {"sharpe": -1.1, "ann_ret": -0.1065, "bars": 738}, "vix_ge_30": {"sharpe": -0.95, "ann_ret": -0.2762, "bars": 159}, "curve_inverted": {"sharpe": -0.57, "ann_ret": -0.0466, "bars": 614}, "curve_normal": {"sharpe": 0.66, "ann_ret": 0.0611, "bars": 2636}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -4e-05, "1": 0.00064, "2": -5e-05, "3": 0.00011, "4": 0.00013}, "month": {"1": 4e-05, "2": -0.0002, "3": -8e-05, "4": 0.00075, "5": 0.00034, "6": 0.00025, "7": 0.00035, "8": 7e-05, "9": -0.00015, "10": 0.00016, "11": 0.00051, "12": -0.00013}}`

## Trades (OOS)
`{"n_trades": 2940, "trades_per_year": 227.7, "win_rate": 0.659, "avg_trade": 0.003, "median_trade": 0.0053, "avg_win": 0.0139, "avg_loss": -0.0181, "profit_factor": 1.482, "payoff": 0.769, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.214, "max_consec_losses": 13, "avg_bars": 3.7, "avg_bars_win": 2.9, "avg_bars_loss": 5.3, "avg_mfe": 0.0119, "avg_mae": -0.0175, "edge_ratio": 0.681, "exit_reasons": {"signal": 2940}, "long_short": {"1": {"count": 2940, "mean": 0.003}}}`

## Robustness
- **delay**: `{"sharpe": 0.709, "sharpe_delayed_1bar": 0.719, "retained": 1.015}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.709, "neighbour_median": 0.775, "share_positive": 1.0, "stability": 1.094}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.697, "sharpe_median": 0.711}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.1587, "random_median_ann": 0.1131, "random_p95_ann": 0.1246, "trades_actual": 6069, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0429, "maxdd_p95": -0.0606, "final_p05": 4.1608, "final_median": 4.1608, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.587, "terminal_median": 0.0052, "maxdd_p05": -0.6183, "probability_drawdown_below_50pct": 0.17, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2014-01-14 00:00:00", "to": "2017-04-05 00:00:00", "n": 813, "block_return": 0.09747123245467845, "remaining_return": 0.46111838508015274}, {"from": "2017-04-06 00:00:00", "to": "2020-06-29 00:00:00", "n": 813, "block_return": 0.009002731688564513, "remaining_return": 0.5892280015462303}, {"from": "2020-06-30 00:00:00", "to": "2023-09-20 00:00:00", "n": 812, "block_return": 0.303747966837958, "remaining_return": 0.22994277699641236}, {"from": "2023-09-21 00:00:00", "to": "2026-12-15 00:00:00", "n": 812, "block_return": 0.11070677075487725, "remaining_return": 0.4437072295384342}], "positive_remaining": 4, "worst_remaining_return": 0.22994277699641236, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 12434, "mean": 0.0005, "hit": 0.525, "t": 4.98, "per_bar": 0.0005}, "2": {"n": 12434, "mean": 0.0013, "hit": 0.547, "t": 8.62, "per_bar": 0.00066}, "3": {"n": 12434, "mean": 0.0019, "hit": 0.556, "t": 10.05, "per_bar": 0.00065}, "5": {"n": 12413, "mean": 0.0032, "hit": 0.577, "t": 12.83, "per_bar": 0.00064}, "10": {"n": 12383, "mean": 0.0061, "hit": 0.596, "t": 17.57, "per_bar": 0.00061}, "15": {"n": 12365, "mean": 0.0092, "hit": 0.611, "t": 21.45, "per_bar": 0.00061}, "20": {"n": 12352, "mean": 0.0115, "hit": 0.619, "t": 23.39, "per_bar": 0.00058}, "40": {"n": 12271, "mean": 0.022, "hit": 0.665, "t": 32.93, "per_bar": 0.00055}, "60": {"n": 12211, "mean": 0.0315, "hit": 0.679, "t": 40.13, "per_bar": 0.00052}, "best_holding_bars": 60}`
![hold](charts/H021_ibs_reversion_us_sectors_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.15, "max_hold": 40, "n": 12434, "mean": 0.0203, "hit": 0.658, "per_bar": 0.0005, "t": 32.2156}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 12434, "mean": 0.0188, "hit": 0.6631, "per_bar": 0.0005, "t": 31.8649}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 12434, "mean": 0.0208, "hit": 0.6566, "per_bar": 0.0005, "t": 31.8605}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 12434, "mean": 0.0209, "hit": 0.6564, "per_bar": 0.0005, "t": 31.5952}, {"stop": NaN, "target": 0.05, "max_hold": 40, "n": 12434, "mean": 0.014, "hit": 0.7121, "per_bar": 0.0005, "t": 29.1351}]`
![exit](charts/H021_ibs_reversion_us_sectors_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.448, "cagr": 0.0372, "max_dd": -0.2876}, "vol_target_0.1": {"sharpe": 0.333, "cagr": 0.0307, "max_dd": -0.2866}, "vol_target_0.15": {"sharpe": 0.396, "cagr": 0.045, "max_dd": -0.3565}, "vol_target_0.2": {"sharpe": 0.401, "cagr": 0.0489, "max_dd": -0.4033}, "dd_brake_0.1": {"sharpe": 0.466, "cagr": 0.0328, "max_dd": -0.2438}, "dd_brake_0.2": {"sharpe": 0.447, "cagr": 0.0353, "max_dd": -0.2619}, "equity_ma_41": {"sharpe": 0.427, "cagr": 0.0207, "max_dd": -0.1148}, "equity_ma_125": {"sharpe": 0.365, "cagr": 0.018, "max_dd": -0.1568}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +7.1%, Sharpe 0.709, maks. düşüş -23.9%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | -7.3% | -11.4% |
| china_2015 | -0.5% | -7.1% |
| q4_2018 | -11.3% | -11.3% |
| covid_2020 | -16.6% | -23.9% |
| bear_2022 | -12.0% | -15.1% |
| tariff_apr_2025 | +1.2% | -5.9% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · 0.593 · -16% / (0.1, 0.2): 3/6 · 0.641 · -16% / (0.12, 0.25): 3/6 · 0.705 · -19% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.651 · -14% / 0.15: 3/6 · 0.691 · -15% / 0.25: 1/6 · 0.713 · -19% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.292 · -17% / 60: 6/6 · 0.4 · -12% / 90: 6/6 · 0.35 · -23% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/6 · 0.668 · -26% / 0.05: 0/6 · 0.676 · -26% / 0.07: 0/6 · 0.696 · -26% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.667 · -26% / 0.06: 0/6 · 0.647 · -30% / 0.08: 0/6 · 0.669 · -30% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.858 / OOS 3.194 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.673 / OOS 1.868 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 1.974 / OOS -2.323 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 1.569 / OOS 1.494 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 1.489 / OOS 0.5 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 1.682 / OOS -0.795 — `ibs_reversion|lo=0.1,hi=0.8|f=trend_sma200|x=signal_only`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 1.007 / OOS 2.38 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 0.844 / OOS -0.274 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 0.563 / OOS 0.443 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 0.741 / OOS 1.524 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 0.538 / OOS 1.065 — `ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only`
- 2026-06-18 00:00:00 → 2026-12-15 00:00:00: IS 0.562 / OOS 0.053 — `ibs_reversion|lo=0.3,hi=0.8|f=none|x=signal_only`

## Best variants (full sample, reference only)
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only: Sharpe 0.788
- ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only: Sharpe 0.775
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.764
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only|size=atr_risk0.02: Sharpe 0.753
- ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only: Sharpe 0.742
- ibs_reversion|lo=0.3,hi=0.8|f=none|x=signal_only: Sharpe 0.709
- ibs_reversion|lo=0.3,hi=0.8|f=trend_sma200|x=signal_only: Sharpe 0.709
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.706
- ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.703
- ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.698

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [
  "XLRE"
 ],
 "exit_long_next_open": [
  "XLK",
  "XLE",
  "XLC"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).