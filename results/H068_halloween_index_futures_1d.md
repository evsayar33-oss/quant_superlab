# H068 — halloween on index_futures [1d]  🟡 WATCH

- Kind: rule · Source: Bouman & Jacobsen (2002) 'The Halloween indicator, Sell in May and go away': winter months beat summer
- For system: `research_only`
- Data: 2000-09-18 00:00:00 → 2026-12-18 00:00:00 · 5 assets · 252.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0001, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 36 (failed: 0)
- Final variant: `halloween|start=10,end=5|f=none|x=signal_only|size=vol0.1`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 36 trials)
- OOS Sharpe (excess of T-bill) 0.2180597846685184 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H068_halloween_index_futures_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 22.22 | 22.22 |
| cagr | 0.0364 | 0.0938 |
| vol | 0.112 | 0.1939 |
| sharpe | 0.375 | 0.5594145641360366 |
| sharpe_excess_rf | 0.218 | None |
| sortino | 0.302 | 0.786 |
| max_dd | -0.3564 | -0.5558 |
| max_dd_bars | 1475 | 1372 |
| calmar | 0.102 | 0.169 |
| ulcer | 0.0853 | 0.1404 |
| var95 | -0.01 | -0.0178 |
| cvar95 | -0.0173 | -0.0293 |
| omega | 1.103 | 1.112 |
| tail_ratio | 0.969 | 0.948 |
| skew | -0.846 | -0.089 |
| kurtosis | 42.591 | 13.624 |
| hit_rate | 0.314 | 0.544 |
| turnover_ann | 1.63 | None |

- **Gate Sharpe (excess of T-bill): 0.2180597846685184**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.96 · Info ratio -0.485 · Beta 0.417 · Up/Down capture 0.419/0.422
- Sharpe with 2× costs: 0.36954371941985187 · Walk-forward efficiency: 0.41
- Bootstrap: {'p_sharpe_pos': 0.979, 'cagr_p05': 0.0005, 'maxdd_p05': -0.5047, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2004': 2.92, '2005': 0.36, '2006': 0.8, '2007': -0.33, '2008': -0.75, '2009': 0.71, '2010': 0.29, '2011': 0.75, '2012': 0.79, '2013': 2.71, '2014': 0.41, '2015': 1.02, '2016': 0.38, '2017': 2.87, '2018': -0.8, '2019': 1.81, '2020': 0.02, '2021': 0.75, '2022': -0.42, '2023': 1.8, '2024': 1.33, '2025': -0.08, '2026': -0.61}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H068_halloween_index_futures_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.18, "ann_ret": 0.099, "bars": 4378}, "bear": {"sharpe": -0.89, "ann_ret": -0.1595, "bars": 1238}, "calm": {"sharpe": 0.91, "ann_ret": 0.0612, "bars": 2916}, "stressed": {"sharpe": 0.15, "ann_ret": 0.0214, "bars": 2700}, "vix_lt_20": {"sharpe": 2.06, "ann_ret": 0.1561, "bars": 3820}, "vix_20_30": {"sharpe": -1.46, "ann_ret": -0.1775, "bars": 1346}, "vix_ge_30": {"sharpe": -1.08, "ann_ret": -0.2695, "bars": 450}, "curve_inverted": {"sharpe": 0.81, "ann_ret": 0.0867, "bars": 813}, "curve_normal": {"sharpe": 0.31, "ann_ret": 0.0345, "bars": 4803}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00022, "1": 0.00034, "2": 0.0002, "3": -3e-05, "4": 0.0001}, "month": {"1": 0.00015, "2": 0.00015, "3": 3e-05, "4": 0.00029, "5": -2e-05, "6": -0.0, "7": 0.0, "8": 0.0, "9": 0.0, "10": 0.00022, "11": 0.00096, "12": 0.00021}}`

## Trades (OOS)
`{"n_trades": 30, "trades_per_year": 1.4, "win_rate": 0.9, "avg_trade": 0.1443, "median_trade": 0.1386, "avg_win": 0.1625, "avg_loss": -0.0199, "profit_factor": 73.613, "payoff": 8.179, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.888, "max_consec_losses": 1, "avg_bars": 151.7, "avg_bars_win": 151.4, "avg_bars_loss": 153.7, "avg_mfe": 0.2025, "avg_mae": -0.0304, "edge_ratio": 6.669, "exit_reasons": {"signal": 30}, "long_short": {"1": {"count": 30, "mean": 0.1443}}}`

## Robustness
- **delay**: `{"sharpe": 0.56, "sharpe_delayed_1bar": 0.557, "retained": 0.995}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.549, "neighbour_median": 0.51, "share_positive": 1.0, "stability": 0.93}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.544, "sharpe_median": 0.559}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.128, "random_median_ann": 0.099, "random_p95_ann": 0.1173, "trades_actual": 105, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0392, "maxdd_p95": -0.0631, "final_p05": 2.3394, "final_median": 2.3394, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.1808, "terminal_median": 0.8553, "maxdd_p05": -0.5596, "probability_drawdown_below_50pct": 0.108, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2004-09-15 00:00:00", "to": "2010-03-24 00:00:00", "n": 1404, "block_return": 0.05333759387452033, "remaining_return": 1.1000863405143289}, {"from": "2010-03-25 00:00:00", "to": "2015-10-20 00:00:00", "n": 1404, "block_return": 0.47849162637851317, "remaining_return": 0.49618696066918616}, {"from": "2015-10-21 00:00:00", "to": "2021-05-21 00:00:00", "n": 1404, "block_return": 0.18942248892435454, "remaining_return": 0.8598100451645284}, {"from": "2021-05-24 00:00:00", "to": "2026-12-18 00:00:00", "n": 1404, "block_return": 0.19421393720917232, "remaining_return": 0.8523480792861067}], "positive_remaining": 4, "worst_remaining_return": 0.49618696066918616, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 112, "mean": 0.0018, "hit": 0.571, "t": 1.23, "per_bar": 0.00185}, "2": {"n": 112, "mean": -0.0008, "hit": 0.482, "t": -0.38, "per_bar": -0.00042}, "3": {"n": 112, "mean": 0.0043, "hit": 0.607, "t": 1.79, "per_bar": 0.00143}, "5": {"n": 112, "mean": 0.0007, "hit": 0.58, "t": 0.18, "per_bar": 0.00013}, "10": {"n": 112, "mean": 0.0047, "hit": 0.607, "t": 0.99, "per_bar": 0.00047}, "15": {"n": 112, "mean": 0.0097, "hit": 0.625, "t": 1.75, "per_bar": 0.00065}, "20": {"n": 112, "mean": 0.0125, "hit": 0.607, "t": 1.77, "per_bar": 0.00062}, "40": {"n": 112, "mean": 0.0296, "hit": 0.732, "t": 3.07, "per_bar": 0.00074}, "60": {"n": 107, "mean": 0.0503, "hit": 0.813, "t": 4.81, "per_bar": 0.00084}, "best_holding_bars": 60}`
![hold](charts/H068_halloween_index_futures_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": 0.08, "target": 0.15, "max_hold": 40, "n": 112, "mean": 0.0309, "hit": 0.7143, "per_bar": 0.0009, "t": 4.6426}, {"stop": 0.08, "target": 0.1, "max_hold": 40, "n": 112, "mean": 0.0289, "hit": 0.7143, "per_bar": 0.0009, "t": 4.6425}, {"stop": 0.08, "target": 0.25, "max_hold": 40, "n": 112, "mean": 0.0329, "hit": 0.7143, "per_bar": 0.0009, "t": 4.6009}, {"stop": 0.08, "target": NaN, "max_hold": 40, "n": 112, "mean": 0.0349, "hit": 0.7143, "per_bar": 0.001, "t": 4.4685}, {"stop": 0.12, "target": 0.15, "max_hold": 40, "n": 112, "mean": 0.0311, "hit": 0.7321, "per_bar": 0.0009, "t": 4.423}]`
![exit](charts/H068_halloween_index_futures_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.375, "cagr": 0.0364, "max_dd": -0.3564}, "vol_target_0.1": {"sharpe": 0.504, "cagr": 0.0485, "max_dd": -0.2665}, "vol_target_0.15": {"sharpe": 0.458, "cagr": 0.0544, "max_dd": -0.3724}, "vol_target_0.2": {"sharpe": 0.434, "cagr": 0.058, "max_dd": -0.4407}, "dd_brake_0.1": {"sharpe": 0.366, "cagr": 0.0284, "max_dd": -0.2898}, "dd_brake_0.2": {"sharpe": 0.384, "cagr": 0.0339, "max_dd": -0.3194}, "equity_ma_42": {"sharpe": 0.489, "cagr": 0.0298, "max_dd": -0.1684}, "equity_ma_126": {"sharpe": 0.421, "cagr": 0.0268, "max_dd": -0.1911}, "best_by_calmar": "vol_target_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.5%, Sharpe 0.56, maks. düşüş -26.2%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -8.5% | -9.7% |
| euro_2011 | -0.2% | -0.7% |
| gold_crash_2013 | +2.4% | -2.6% |
| covid_2020 | -15.4% | -20.5% |
| rates_2022 | +1.4% | -10.7% |
| tariff_apr_2025 | -1.4% | -6.1% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/6 · 0.519 · -24% / (0.1, 0.2): 3/6 · 0.514 · -25% / (0.12, 0.25): 3/6 · 0.514 · -23% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 4/6 · 0.616 · -20% / 0.15: 3/6 · 0.585 · -24% / 0.25: 1/6 · 0.553 · -26% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.357 · -15% / 60: 5/6 · 0.517 · -17% / 90: 5/6 · 0.438 · -16% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.463 · -38% / 0.05: 0/6 · 0.513 · -34% / 0.07: 0/6 · 0.56 · -26% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.487 · -36% / 0.06: 0/6 · 0.486 · -34% / 0.08: 0/6 · 0.495 · -33% |

## Walk-forward windows
- 2021-03-08 00:00:00 → 2021-09-02 00:00:00: IS 0.47 / OOS 1.109 — `halloween|start=11,end=5|f=none|x=signal_only|size=vol0.1`
- 2021-09-03 00:00:00 → 2022-03-04 00:00:00: IS 0.544 / OOS -1.253 — `halloween|start=11,end=4|f=none|x=signal_only`
- 2022-03-07 00:00:00 → 2022-09-02 00:00:00: IS 0.421 / OOS -0.429 — `halloween|start=10,end=4|f=none|x=signal_only|size=vol0.1`
- 2022-09-06 00:00:00 → 2023-03-07 00:00:00: IS 0.391 / OOS 1.285 — `halloween|start=10,end=5|f=none|x=signal_only`
- 2023-03-08 00:00:00 → 2023-09-06 00:00:00: IS 0.557 / OOS 0.955 — `halloween|start=10,end=5|f=none|x=signal_only`
- 2023-09-07 00:00:00 → 2024-03-06 00:00:00: IS 0.973 / OOS 2.87 — `halloween|start=10,end=3|f=none|x=signal_only|size=vol0.2`
- 2024-03-07 00:00:00 → 2024-09-05 00:00:00: IS 0.976 / OOS 1.395 — `halloween|start=10,end=3|f=none|x=signal_only|size=vol0.1`
- 2024-09-06 00:00:00 → 2025-03-07 00:00:00: IS 1.02 / OOS -0.158 — `halloween|start=10,end=3|f=none|x=signal_only|size=atr_risk0.005`
- 2025-03-10 00:00:00 → 2025-09-05 00:00:00: IS 1.232 / OOS -0.577 — `halloween|start=11,end=3|f=none|x=signal_only|size=vol0.1`
- 2025-09-08 00:00:00 → 2026-03-09 00:00:00: IS 1.085 / OOS 0.687 — `halloween|start=10,end=3|f=none|x=signal_only|size=vol0.1`
- 2026-03-10 00:00:00 → 2026-09-08 00:00:00: IS 0.907 / OOS -0.859 — `halloween|start=11,end=3|f=none|x=signal_only|size=vol0.1`
- 2026-09-09 00:00:00 → 2026-12-18 00:00:00: IS 1.083 / OOS -0.992 — `halloween|start=10,end=5|f=none|x=signal_only|size=vol0.1`

## Best variants (full sample, reference only)
- halloween|start=10,end=5|f=none|x=signal_only|size=vol0.2: Sharpe 0.556
- halloween|start=10,end=5|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.552
- halloween|start=10,end=5|f=none|x=signal_only|size=vol0.1: Sharpe 0.549
- halloween|start=10,end=5|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.524
- halloween|start=11,end=5|f=none|x=signal_only|size=vol0.1: Sharpe 0.518
- halloween|start=10,end=4|f=none|x=signal_only|size=vol0.2: Sharpe 0.511
- halloween|start=10,end=4|f=none|x=signal_only|size=vol0.1: Sharpe 0.51
- halloween|start=10,end=4|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.507
- halloween|start=10,end=5|f=none|x=signal_only|size=atr_risk0.02: Sharpe 0.504
- halloween|start=11,end=5|f=none|x=signal_only|size=vol0.2: Sharpe 0.488

## Current targets / signals
```json
{
 "positions": {
  "ES=F": 0.1731,
  "NQ=F": 0.0995,
  "YM=F": 0.1663,
  "RTY=F": 0.1518,
  "NKD=F": 0.0794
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