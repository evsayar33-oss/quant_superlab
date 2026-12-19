# H012 — wavetrend_reversal on bist30 [1d]  🟡 WATCH

- Kind: rule · Source: LazyBear WaveTrend (ATVS)
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 186 (failed: 0)
- Final variant: `wavetrend_reversal|n1=12,n2=21,lo=-40|f=trend_sma200|x=signal_only|size=atr_risk0.005`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 186 trials)
- OOS Sharpe (USD, excess of US T-bill) -1.3728797034608422 < 0.5
- OOS MaxDD -0.931 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H012_wavetrend_reversal_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | 0.0245 | 0.4244 |
| vol | 0.0377 | 0.2647 |
| sharpe | 0.659 | 1.469785473458522 |
| sharpe_excess_rf | 0.066 | None |
| sortino | 0.11 | 2.167 |
| max_dd | -0.0938 | -0.3222 |
| max_dd_bars | 709 | 371 |
| calmar | 0.261 | 1.317 |
| ulcer | 0.0159 | 0.0891 |
| var95 | -0.0018 | -0.0241 |
| cvar95 | -0.0049 | -0.0377 |
| omega | 1.282 | 1.299 |
| tail_ratio | 1.256 | 1.085 |
| skew | 2.814 | -0.045 |
| kurtosis | 45.28 | 8.843 |
| hit_rate | 0.238 | 0.537 |
| turnover_ann | 0.83 | None |

- **Gate Sharpe (USD, excess of US T-bill): -1.3728797034608422**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.989 · Info ratio -1.457 · Beta 0.065 · Up/Down capture 0.059/0.057
- Sharpe with 2× costs: 0.6155834135018492 · Walk-forward efficiency: 0.446
- Bootstrap: {'p_sharpe_pos': 0.987, 'cagr_p05': 0.0059, 'maxdd_p05': -0.1202, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 1.09, '2017': -1.19, '2018': -0.84, '2019': -0.59, '2020': 0.74, '2021': 1.55, '2022': 4.09, '2023': 1.5, '2024': 1.63, '2025': 0.79, '2026': -0.46}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR -0.211 · Sharpe -1.247 · excess-rf Sharpe -1.373 · MaxDD -0.931

![monthly](charts/H012_wavetrend_reversal_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.02, "ann_ret": 0.0371, "bars": 2075}, "bear": {"sharpe": -0.25, "ann_ret": -0.0103, "bars": 724}, "calm": {"sharpe": 0.44, "ann_ret": 0.0107, "bars": 1462}, "stressed": {"sharpe": 0.84, "ann_ret": 0.0404, "bars": 1337}, "vix_lt_20": {"sharpe": 0.64, "ann_ret": 0.026, "bars": 1950}, "vix_20_30": {"sharpe": 0.53, "ann_ret": 0.0151, "bars": 695}, "vix_ge_30": {"sharpe": 1.33, "ann_ret": 0.0553, "bars": 154}, "curve_inverted": {"sharpe": 1.07, "ann_ret": 0.06, "bars": 613}, "curve_normal": {"sharpe": 0.49, "ann_ret": 0.015, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00021, "1": 1e-05, "2": -3e-05, "3": 0.00016, "4": 0.00013}, "month": {"1": 2e-05, "2": 0.00016, "3": 0.00012, "4": 0.00021, "5": 0.00025, "6": 0.00021, "7": 0.0001, "8": 0.00013, "9": -5e-05, "10": -0.00018, "11": 0.00023, "12": -1e-05}}`

## Trades (OOS)
`{"n_trades": 137, "trades_per_year": 12.5, "win_rate": 0.737, "avg_trade": 0.0739, "median_trade": 0.0528, "avg_win": 0.127, "avg_loss": -0.075, "profit_factor": 4.753, "payoff": 1.694, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.582, "max_consec_losses": 4, "avg_bars": 29.0, "avg_bars_win": 24.7, "avg_bars_loss": 40.9, "avg_mfe": 0.164, "avg_mae": -0.0819, "edge_ratio": 2.003, "exit_reasons": {"signal": 137}, "long_short": {"1": {"count": 137, "mean": 0.0739}}}`

## Robustness
- **delay**: `{"sharpe": 0.643, "sharpe_delayed_1bar": 0.65, "retained": 1.01}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.617, "neighbour_median": 0.678, "share_positive": 1.0, "stability": 1.099}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.636, "sharpe_median": 0.685}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.3092, "random_median_ann": 0.2137, "random_p95_ann": 0.3112, "trades_actual": 269, "p_value": 0.08}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0579, "maxdd_p95": -0.0895, "final_p05": 1.3434, "final_median": 1.3434, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 0.0309, "terminal_median": 0.2513, "maxdd_p05": -0.1304, "probability_drawdown_below_50pct": 0.0, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2015-12-16 00:00:00", "to": "2018-08-21 00:00:00", "n": 700, "block_return": 0.0029150306236414704, "remaining_return": 0.2983940702616418}, {"from": "2018-08-22 00:00:00", "to": "2021-05-18 00:00:00", "n": 700, "block_return": 0.022144145119196934, "remaining_return": 0.27396799654529735}, {"from": "2021-05-20 00:00:00", "to": "2024-03-01 00:00:00", "n": 700, "block_return": 0.2938282985588782, "remaining_return": 0.006454202762787065}, {"from": "2024-03-04 00:00:00", "to": "2026-12-18 00:00:00", "n": 699, "block_return": -0.018211971254490426, "remaining_return": 0.3263340870043836}], "positive_remaining": 4, "worst_remaining_return": 0.006454202762787065, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 522, "mean": -0.0022, "hit": 0.416, "t": -2.42, "per_bar": -0.00224}, "2": {"n": 522, "mean": -0.0004, "hit": 0.483, "t": -0.23, "per_bar": -0.00021}, "3": {"n": 522, "mean": 0.0032, "hit": 0.51, "t": 1.35, "per_bar": 0.00106}, "5": {"n": 522, "mean": 0.0063, "hit": 0.55, "t": 2.24, "per_bar": 0.00126}, "10": {"n": 522, "mean": 0.0121, "hit": 0.548, "t": 3.21, "per_bar": 0.00121}, "15": {"n": 522, "mean": 0.0238, "hit": 0.596, "t": 5.07, "per_bar": 0.00159}, "20": {"n": 521, "mean": 0.032, "hit": 0.603, "t": 5.97, "per_bar": 0.0016}, "40": {"n": 516, "mean": 0.0753, "hit": 0.616, "t": 9.06, "per_bar": 0.00188}, "60": {"n": 515, "mean": 0.1285, "hit": 0.687, "t": 11.66, "per_bar": 0.00214}, "best_holding_bars": 60}`
![hold](charts/H012_wavetrend_reversal_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 522, "mean": 0.0703, "hit": 0.6054, "per_bar": 0.0018, "t": 8.5436}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 522, "mean": 0.0524, "hit": 0.6054, "per_bar": 0.0014, "t": 8.3286}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 522, "mean": 0.0387, "hit": 0.6264, "per_bar": 0.0012, "t": 7.4553}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 522, "mean": 0.0553, "hit": 0.5479, "per_bar": 0.0017, "t": 6.7894}, {"stop": 0.08, "target": NaN, "max_hold": 40, "n": 522, "mean": 0.0518, "hit": 0.4904, "per_bar": 0.0018, "t": 6.7727}]`
![exit](charts/H012_wavetrend_reversal_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.659, "cagr": 0.0245, "max_dd": -0.0938}, "vol_target_0.1": {"sharpe": 0.807, "cagr": 0.0415, "max_dd": -0.1159}, "vol_target_0.15": {"sharpe": 0.697, "cagr": 0.0426, "max_dd": -0.1539}, "vol_target_0.2": {"sharpe": 0.655, "cagr": 0.0446, "max_dd": -0.18}, "dd_brake_0.1": {"sharpe": 0.659, "cagr": 0.0245, "max_dd": -0.0938}, "dd_brake_0.2": {"sharpe": 0.659, "cagr": 0.0245, "max_dd": -0.0938}, "equity_ma_42": {"sharpe": 0.613, "cagr": 0.016, "max_dd": -0.061}, "equity_ma_128": {"sharpe": 0.663, "cagr": 0.0183, "max_dd": -0.0649}, "best_by_calmar": "vol_target_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +5.3%, Sharpe 0.643, maks. düşüş -32.0%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -0.7% | -4.2% |
| lira_aug_2018 | -2.3% | -4.9% |
| covid_2020 | -11.3% | -24.4% |
| agbal_mar_2021 | -8.7% | -9.9% |
| lira_dec_2021 | +0.6% | -0.2% |
| earthquake_2023 | +6.1% | -1.4% |
| imamoglu_mar_2025 | -1.0% | -1.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/7 · 0.752 · -12% / (0.1, 0.2): 4/7 · 0.701 · -16% / (0.12, 0.25): 4/7 · 0.667 · -19% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/7 · 0.518 · -28% / 0.15: 3/7 · 0.571 · -30% / 0.25: 1/7 · 0.593 · -31% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · 0.136 · -25% / 60: 5/7 · -0.149 · -33% / 90: 5/7 · 0.099 · -30% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/7 · 0.64 · -33% / 0.05: 1/7 · 0.654 · -33% / 0.07: 0/7 · 0.643 · -32% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 0.503 · -33% / 0.06: 2/7 · 0.577 · -33% / 0.08: 3/7 · 0.663 · -31% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.616 / OOS -1.573 — `wavetrend_reversal|n1=9,n2=26,lo=-53|f=trend_sma200|x=signal_only|size=vol0.1`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 0.81 / OOS 2.382 — `wavetrend_reversal|n1=9,n2=18,lo=-60|f=volume_confirm|x=signal_only`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 1.471 / OOS 4.189 — `wavetrend_reversal|n1=9,n2=26,lo=-40|f=volume_confirm|x=signal_only|size=atr_risk0.005`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 1.74 / OOS 3.943 — `wavetrend_reversal|n1=12,n2=26,lo=-40|f=volume_confirm|x=signal_only`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 1.631 / OOS 2.129 — `wavetrend_reversal|n1=12,n2=26,lo=-40|f=volume_confirm|x=signal_only`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.253 / OOS -0.109 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=volume_confirm|x=signal_only|size=vol0.1`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.295 / OOS 2.761 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=volume_confirm|x=signal_only|size=vol0.1`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 3.079 / OOS 0.944 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=volume_confirm|x=signal_only|size=vol0.1`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.226 / OOS -0.009 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=trend_sma200|x=signal_only|size=vol0.1`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.86 / OOS 2.128 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=trend_sma200|x=signal_only|size=vol0.1`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.398 / OOS 0.784 — `wavetrend_reversal|n1=9,n2=26,lo=-40|f=volume_confirm|x=signal_only`
- 2026-07-16 00:00:00 → 2026-12-18 00:00:00: IS 1.493 / OOS -0.926 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=trend_sma200|x=signal_only|size=atr_risk0.005`

## Best variants (full sample, reference only)
- wavetrend_reversal|n1=12,n2=26,lo=-40|f=trend_sma200|x=signal_only: Sharpe 0.805
- wavetrend_reversal|n1=9,n2=26,lo=-40|f=trend_sma200|x=signal_only: Sharpe 0.792
- wavetrend_reversal|n1=9,n2=26,lo=-40|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.774
- wavetrend_reversal|n1=12,n2=21,lo=-53|f=trend_sma200|x=signal_only: Sharpe 0.767
- wavetrend_reversal|n1=12,n2=18,lo=-60|f=trend_sma200|x=signal_only: Sharpe 0.753
- wavetrend_reversal|n1=10,n2=21,lo=-40|f=trend_sma200|x=signal_only: Sharpe 0.747
- wavetrend_reversal|n1=9,n2=26,lo=-40|f=volume_confirm|x=signal_only: Sharpe 0.746
- wavetrend_reversal|n1=9,n2=26,lo=-40|f=trend_sma200|x=signal_only|size=vol0.1: Sharpe 0.74
- wavetrend_reversal|n1=9,n2=26,lo=-40|f=trend_sma200|x=signal_only|size=vol0.2: Sharpe 0.74
- wavetrend_reversal|n1=12,n2=21,lo=-60|f=trend_sma200|x=signal_only: Sharpe 0.739

## Current targets / signals
```json
{
 "positions": {
  "EREGL.IS": 0.0698,
  "KCHOL.IS": 0.0753,
  "KRDMD.IS": 0.0521,
  "TUPRS.IS": 0.0625
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).