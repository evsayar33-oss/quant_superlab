# H070 — ibs_reversion on index_futures [1d]  🟡 WATCH

- Kind: rule · Source: Internal Bar Strength
- For system: `research_only`
- Data: 2008-01-02 00:00:00 → 2026-12-04 00:00:00 · 5 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0001, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 36 (failed: 0)
- Final variant: `ibs_reversion|lo=0.3,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02`

## Verdict reasons
- OOS Sharpe (excess of T-bill) 0.46 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H070_ibs_reversion_index_futures_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0509 | 0.1325 |
| vol | 0.0783 | 0.1761 |
| sharpe | 0.673 | 0.795 |
| sharpe_excess_rf | 0.46 | None |
| sortino | 0.684 | 1.115 |
| max_dd | -0.1668 | -0.3329 |
| max_dd_bars | 706 | 530 |
| calmar | 0.305 | 0.398 |
| ulcer | 0.049 | 0.0698 |
| var95 | -0.0066 | -0.0165 |
| cvar95 | -0.0122 | -0.0263 |
| omega | 1.2 | 1.158 |
| tail_ratio | 1.143 | 0.984 |
| skew | 0.43 | -0.49 |
| kurtosis | 18.56 | 11.844 |
| hit_rate | 0.325 | 0.543 |
| turnover_ann | 44.85 | None |

- **Gate Sharpe (excess of T-bill): 0.46**
- Deflated Sharpe: **0.974** · PBO: **0.294** · Reality Check p: **1.0**
- PSR 0.995 · Info ratio -0.598 · Beta 0.255 · Up/Down capture 0.294/0.281
- Sharpe with 2× costs: 0.443 · Walk-forward efficiency: 0.943
- Bootstrap: {'p_sharpe_pos': 0.998, 'cagr_p05': 0.0219, 'maxdd_p05': -0.259, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.44, '2013': 2.22, '2014': 0.45, '2015': 0.65, '2016': -0.22, '2017': 2.52, '2018': -1.11, '2019': 0.29, '2020': 2.72, '2021': 1.55, '2022': 0.05, '2023': 1.11, '2024': 0.75, '2025': 0.59, '2026': 1.17}

![monthly](charts/H070_ibs_reversion_index_futures_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.3, "ann_ret": 0.0837, "bars": 3172}, "bear": {"sharpe": -0.91, "ann_ret": -0.1177, "bars": 577}, "calm": {"sharpe": 1.19, "ann_ret": 0.0682, "bars": 2032}, "stressed": {"sharpe": 0.35, "ann_ret": 0.0343, "bars": 1717}, "vix_lt_20": {"sharpe": 2.05, "ann_ret": 0.1125, "bars": 2816}, "vix_20_30": {"sharpe": -0.81, "ann_ret": -0.0911, "bars": 774}, "vix_ge_30": {"sharpe": -1.82, "ann_ret": -0.3076, "bars": 159}, "curve_inverted": {"sharpe": 1.09, "ann_ret": 0.0894, "bars": 615}, "curve_normal": {"sharpe": 0.59, "ann_ret": 0.0455, "bars": 3134}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00039, "1": 0.00033, "2": 0.0001, "3": 0.00022, "4": 2e-05}, "month": {"1": 2e-05, "2": 0.00013, "3": 0.00021, "4": 0.00014, "5": 0.00037, "6": 0.00024, "7": 0.00054, "8": 1e-05, "9": 0.00023, "10": 0.00025, "11": 0.00043, "12": -6e-05}}`

## Trades (OOS)
`{"n_trades": 1608, "trades_per_year": 108.0, "win_rate": 0.696, "avg_trade": 0.0033, "median_trade": 0.0054, "avg_win": 0.0113, "avg_loss": -0.015, "profit_factor": 1.725, "payoff": 0.754, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.292, "max_consec_losses": 8, "avg_bars": 2.9, "avg_bars_win": 2.2, "avg_bars_loss": 4.6, "avg_mfe": 0.0113, "avg_mae": -0.0163, "edge_ratio": 0.698, "exit_reasons": {"signal": 1608}, "long_short": {"1": {"count": 1608, "mean": 0.0033}}}`

## Robustness
- **delay**: `{"sharpe": 0.504, "sharpe_delayed_1bar": 0.161, "retained": 0.319}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.503, "neighbour_median": 0.582, "share_positive": 1.0, "stability": 1.158}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.461, "sharpe_median": 0.497}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.1394, "random_median_ann": 0.1206, "random_p95_ann": 0.1489, "trades_actual": 2933, "p_value": 0.2}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0797, "maxdd_p95": -0.1154, "final_p05": 3.2335, "final_median": 3.2335, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.4561, "terminal_median": 0.2861, "maxdd_p05": -0.5134, "probability_drawdown_below_50pct": 0.055, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 4619, "mean": 0.0007, "hit": 0.538, "t": 4.36, "per_bar": 0.00072}, "2": {"n": 4619, "mean": 0.0013, "hit": 0.56, "t": 5.28, "per_bar": 0.00065}, "3": {"n": 4619, "mean": 0.0016, "hit": 0.559, "t": 5.35, "per_bar": 0.00054}, "5": {"n": 4619, "mean": 0.0024, "hit": 0.567, "t": 6.2, "per_bar": 0.00047}, "10": {"n": 4619, "mean": 0.0043, "hit": 0.578, "t": 8.15, "per_bar": 0.00043}, "15": {"n": 4614, "mean": 0.0075, "hit": 0.61, "t": 11.82, "per_bar": 0.0005}, "20": {"n": 4612, "mean": 0.0092, "hit": 0.627, "t": 12.51, "per_bar": 0.00046}, "40": {"n": 4586, "mean": 0.018, "hit": 0.671, "t": 17.15, "per_bar": 0.00045}, "60": {"n": 4568, "mean": 0.0269, "hit": 0.667, "t": 21.35, "per_bar": 0.00045}, "best_holding_bars": 60}`
![hold](charts/H070_ibs_reversion_index_futures_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.1, "max_hold": 40, "n": 4619, "mean": 0.0167, "hit": 0.6668, "per_bar": 0.0004, "t": 16.7507}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 4619, "mean": 0.0172, "hit": 0.6631, "per_bar": 0.0004, "t": 16.5227}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 4619, "mean": 0.0168, "hit": 0.6625, "per_bar": 0.0004, "t": 16.0787}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 4619, "mean": 0.0168, "hit": 0.6625, "per_bar": 0.0004, "t": 16.0577}, {"stop": 0.12, "target": 0.1, "max_hold": 40, "n": 4619, "mean": 0.0151, "hit": 0.6586, "per_bar": 0.0004, "t": 15.5775}]`
![exit](charts/H070_ibs_reversion_index_futures_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.673, "cagr": 0.0509, "max_dd": -0.1668}, "vol_target_0.1": {"sharpe": 0.687, "cagr": 0.0667, "max_dd": -0.2285}, "vol_target_0.15": {"sharpe": 0.672, "cagr": 0.0815, "max_dd": -0.2857}, "vol_target_0.2": {"sharpe": 0.66, "cagr": 0.0882, "max_dd": -0.3105}, "dd_brake_0.1": {"sharpe": 0.668, "cagr": 0.0464, "max_dd": -0.157}, "dd_brake_0.2": {"sharpe": 0.673, "cagr": 0.0509, "max_dd": -0.1668}, "equity_ma_41": {"sharpe": 0.48, "cagr": 0.0239, "max_dd": -0.1598}, "equity_ma_125": {"sharpe": 0.63, "cagr": 0.0356, "max_dd": -0.1156}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.6%, Sharpe 0.504, maks. düşüş -23.0%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -6.2% | -7.4% |
| euro_2011 | -6.0% | -6.0% |
| gold_crash_2013 | +3.6% | -2.4% |
| covid_2020 | -7.9% | -10.7% |
| rates_2022 | -3.2% | -13.1% |
| tariff_apr_2025 | -0.5% | -0.7% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.398 · -18% / (0.1, 0.2): 4/6 · 0.41 · -21% / (0.12, 0.25): 2/6 · 0.444 · -21% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 4/6 · 0.419 · -23% / 0.15: 2/6 · 0.451 · -24% / 0.25: 1/6 · 0.503 · -23% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/6 · 0.113 · -25% / 60: 5/6 · 0.036 · -24% / 90: 5/6 · 0.213 · -19% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/6 · 0.483 · -25% / 0.05: 0/6 · 0.495 · -23% / 0.07: 0/6 · 0.504 · -23% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.438 · -29% / 0.06: 0/6 · 0.5 · -23% / 0.08: 0/6 · 0.502 · -23% |

## Walk-forward windows
- 2020-12-21 00:00:00 → 2021-06-21 00:00:00: IS 0.517 / OOS 2.238 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2021-06-22 00:00:00 → 2021-12-16 00:00:00: IS 1.082 / OOS 1.088 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2021-12-17 00:00:00 → 2022-06-16 00:00:00: IS 1.405 / OOS -2.006 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2022-06-17 00:00:00 → 2022-12-14 00:00:00: IS 0.706 / OOS 2.209 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2022-12-15 00:00:00 → 2023-06-15 00:00:00: IS 0.987 / OOS 1.582 — `ibs_reversion|lo=0.1,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2023-06-16 00:00:00 → 2023-12-12 00:00:00: IS 1.094 / OOS 0.231 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2023-12-13 00:00:00 → 2024-06-12 00:00:00: IS 0.723 / OOS 2.239 — `ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.01`
- 2024-06-13 00:00:00 → 2024-12-10 00:00:00: IS 0.773 / OOS -0.026 — `ibs_reversion|lo=0.1,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2024-12-11 00:00:00 → 2025-06-11 00:00:00: IS 0.738 / OOS -0.609 — `ibs_reversion|lo=0.1,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2025-06-12 00:00:00 → 2025-12-08 00:00:00: IS 0.798 / OOS 1.182 — `ibs_reversion|lo=0.2,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.005`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 0.925 / OOS 2.533 — `ibs_reversion|lo=0.2,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02`
- 2026-06-10 00:00:00 → 2026-12-04 00:00:00: IS 1.063 / OOS 0.406 — `ibs_reversion|lo=0.3,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02`

## Best variants (full sample, reference only)
- ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02: Sharpe 0.632
- ibs_reversion|lo=0.3,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.02: Sharpe 0.596
- ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.01: Sharpe 0.593
- ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only: Sharpe 0.584
- ibs_reversion|lo=0.2,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.02: Sharpe 0.582
- ibs_reversion|lo=0.2,hi=0.7|f=vix_term_contango|x=signal_only|size=atr_risk0.01: Sharpe 0.555
- ibs_reversion|lo=0.3,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.01: Sharpe 0.551
- ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=atr_risk0.005: Sharpe 0.549
- ibs_reversion|lo=0.3,hi=0.8|f=vix_term_contango|x=signal_only: Sharpe 0.54
- ibs_reversion|lo=0.2,hi=0.8|f=vix_term_contango|x=signal_only|size=vol0.2: Sharpe 0.534

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [
  "ES=F",
  "NQ=F",
  "YM=F",
  "NKD=F"
 ],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).