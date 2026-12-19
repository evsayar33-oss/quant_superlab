# H017 — volume_breakout on bist30 [1d]  ❌ REJECT

- Kind: rule · Source: Price breakout on volume surge
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 62 (failed: 0)
- Final variant: `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.3848365775298876 < 0.5
- OOS MaxDD -0.7638 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H017_volume_breakout_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | 0.1851 | 0.4244 |
| vol | 0.156 | 0.2647 |
| sharpe | 1.168 | 1.469785473458522 |
| sharpe_excess_rf | 1.024 | None |
| sortino | 1.461 | 2.167 |
| max_dd | -0.2401 | -0.3222 |
| max_dd_bars | 663 | 371 |
| calmar | 0.771 | 1.317 |
| ulcer | 0.1106 | 0.0891 |
| var95 | -0.0121 | -0.0241 |
| cvar95 | -0.0236 | -0.0377 |
| omega | 1.327 | 1.299 |
| tail_ratio | 1.286 | 1.085 |
| skew | -1.046 | -0.045 |
| kurtosis | 16.922 | 8.843 |
| hit_rate | 0.428 | 0.537 |
| turnover_ann | 8.02 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.3848365775298876**
- Deflated Sharpe: **0.9979815291767729** · PBO: **0.6508972267536705** · Reality Check p: **0.9960079840319361**
- PSR 1.0 · Info ratio -0.945 · Beta 0.332 · Up/Down capture 0.357/0.324
- Sharpe with 2× costs: 1.0645034277433985 · Walk-forward efficiency: 0.708
- Bootstrap: {'p_sharpe_pos': 0.999, 'cagr_p05': 0.0686, 'maxdd_p05': -0.4294, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': -0.09, '2017': 3.0, '2018': -0.73, '2019': 0.09, '2020': 1.83, '2021': 1.79, '2022': 3.47, '2023': 0.12, '2024': 0.9, '2025': -0.17, '2026': -0.23}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR -0.0872 · Sharpe -0.286 · excess-rf Sharpe -0.385 · MaxDD -0.7638

![monthly](charts/H017_volume_breakout_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.66, "ann_ret": 0.2817, "bars": 2075}, "bear": {"sharpe": -0.98, "ann_ret": -0.1031, "bars": 724}, "calm": {"sharpe": 2.19, "ann_ret": 0.3223, "bars": 1462}, "stressed": {"sharpe": 0.18, "ann_ret": 0.0289, "bars": 1337}, "vix_lt_20": {"sharpe": 1.05, "ann_ret": 0.1529, "bars": 1950}, "vix_20_30": {"sharpe": 1.5, "ann_ret": 0.284, "bars": 695}, "vix_ge_30": {"sharpe": 0.83, "ann_ret": 0.0932, "bars": 154}, "curve_inverted": {"sharpe": 0.75, "ann_ret": 0.1494, "bars": 613}, "curve_normal": {"sharpe": 1.35, "ann_ret": 0.1914, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00151, "1": -0.00012, "2": -8e-05, "3": 0.00164, "4": 0.0006}, "month": {"1": 0.0008, "2": 0.00069, "3": -0.00014, "4": 0.00177, "5": 0.00013, "6": 0.00151, "7": 0.00121, "8": 0.00132, "9": -0.00108, "10": -6e-05, "11": 0.00192, "12": 0.00053}}`

## Trades (OOS)
`{"n_trades": 372, "trades_per_year": 34.0, "win_rate": 0.435, "avg_trade": 0.0214, "median_trade": -0.0196, "avg_win": 0.1446, "avg_loss": -0.0737, "profit_factor": 1.514, "payoff": 1.963, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.148, "max_consec_losses": 14, "avg_bars": 21.0, "avg_bars_win": 30.9, "avg_bars_loss": 13.4, "avg_mfe": 0.1723, "avg_mae": -0.0644, "edge_ratio": 2.674, "exit_reasons": {"signal": 372}, "long_short": {"1": {"count": 372, "mean": 0.0214}}}`

## Robustness
- **delay**: `{"sharpe": 1.146, "sharpe_delayed_1bar": 1.137, "retained": 0.992}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 1.115, "neighbour_median": 1.083, "share_positive": 1.0, "stability": 0.971}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.134, "sharpe_median": 1.204}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.4287, "random_median_ann": 0.3933, "random_p95_ann": 0.5121, "trades_actual": 254, "p_value": 0.32}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.1199, "maxdd_p95": -0.1813, "final_p05": 25.4366, "final_median": 25.4366, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 0.8026, "terminal_median": 3.9605, "maxdd_p05": -0.4417, "probability_drawdown_below_50pct": 0.021, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2015-12-16 00:00:00", "to": "2018-08-21 00:00:00", "n": 700, "block_return": 0.6620631051871245, "remaining_return": 2.851578065019438}, {"from": "2018-08-22 00:00:00", "to": "2021-05-18 00:00:00", "n": 700, "block_return": 0.35101364665073875, "remaining_return": 3.73834280985005}, {"from": "2021-05-20 00:00:00", "to": "2024-03-01 00:00:00", "n": 700, "block_return": 2.0392996132272447, "remaining_return": 1.106263486086321}, {"from": "2024-03-04 00:00:00", "to": "2026-12-18 00:00:00", "n": 699, "block_return": -0.061994350643862314, "remaining_return": 5.8246559101333375}], "positive_remaining": 4, "worst_remaining_return": 1.106263486086321, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1319, "mean": -0.0001, "hit": 0.4, "t": -0.14, "per_bar": -0.00012}, "2": {"n": 1319, "mean": 0.0027, "hit": 0.488, "t": 2.16, "per_bar": 0.00135}, "3": {"n": 1319, "mean": 0.0058, "hit": 0.537, "t": 3.62, "per_bar": 0.00192}, "5": {"n": 1319, "mean": 0.013, "hit": 0.563, "t": 6.45, "per_bar": 0.0026}, "10": {"n": 1319, "mean": 0.0244, "hit": 0.578, "t": 8.25, "per_bar": 0.00244}, "15": {"n": 1319, "mean": 0.0379, "hit": 0.6, "t": 10.51, "per_bar": 0.00253}, "20": {"n": 1319, "mean": 0.0458, "hit": 0.6, "t": 11.49, "per_bar": 0.00229}, "40": {"n": 1319, "mean": 0.0868, "hit": 0.635, "t": 15.0, "per_bar": 0.00217}, "60": {"n": 1319, "mean": 0.1214, "hit": 0.655, "t": 17.62, "per_bar": 0.00202}, "best_holding_bars": 60}`
![hold](charts/H017_volume_breakout_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1319, "mean": 0.0675, "hit": 0.6437, "per_bar": 0.002, "t": 15.9963}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 1319, "mean": 0.06, "hit": 0.5989, "per_bar": 0.0022, "t": 14.6085}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 1319, "mean": 0.0828, "hit": 0.6293, "per_bar": 0.0021, "t": 14.3122}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1319, "mean": 0.0471, "hit": 0.674, "per_bar": 0.0017, "t": 14.1564}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 1319, "mean": 0.0364, "hit": 0.7316, "per_bar": 0.0016, "t": 13.7104}]`
![exit](charts/H017_volume_breakout_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.168, "cagr": 0.1851, "max_dd": -0.2401}, "vol_target_0.1": {"sharpe": 1.086, "cagr": 0.1311, "max_dd": -0.1953}, "vol_target_0.15": {"sharpe": 1.159, "cagr": 0.1917, "max_dd": -0.2472}, "vol_target_0.2": {"sharpe": 1.172, "cagr": 0.2407, "max_dd": -0.3212}, "dd_brake_0.1": {"sharpe": 1.238, "cagr": 0.1748, "max_dd": -0.2067}, "dd_brake_0.2": {"sharpe": 1.124, "cagr": 0.1742, "max_dd": -0.2792}, "equity_ma_42": {"sharpe": 1.309, "cagr": 0.1854, "max_dd": -0.1931}, "equity_ma_128": {"sharpe": 1.158, "cagr": 0.1686, "max_dd": -0.2302}, "best_by_calmar": "equity_ma_42"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +19.7%, Sharpe 1.146, maks. düşüş -27.8%, MC P(≤−%50) 0.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -10.1% | -14.7% |
| lira_aug_2018 | +0.7% | -7.3% |
| covid_2020 | -7.2% | -7.2% |
| agbal_mar_2021 | -13.4% | -14.6% |
| lira_dec_2021 | +9.5% | -25.6% |
| earthquake_2023 | +5.0% | -3.4% |
| imamoglu_mar_2025 | -8.1% | -10.4% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/7 · 0.903 · -24% / (0.1, 0.2): 6/7 · 1.001 · -22% / (0.12, 0.25): 5/7 · 1.043 · -22% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.07 · -17% / 0.15: 6/7 · 1.158 · -22% / 0.25: 4/7 · 1.177 · -24% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/7 · 0.998 · -25% / 60: 6/7 · 0.933 · -26% / 90: 5/7 · 0.976 · -30% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/7 · 1.036 · -26% / 0.05: 2/7 · 1.144 · -26% / 0.07: 2/7 · 1.17 · -26% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.051 · -30% / 0.06: 3/7 · 1.155 · -26% / 0.08: 4/7 · 1.149 · -27% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.33 / OOS 0.995 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.438 / OOS 4.809 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.386 / OOS 0.94 — `volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.151 / OOS 3.569 — `volume_breakout|n=20,rv=2.0|f=none|x=signal_only|size=atr_risk0.005`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.749 / OOS -0.007 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.283 / OOS 1.828 — `volume_breakout|n=20,rv=1.5|f=none|x=signal_only|size=atr_risk0.005`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.245 / OOS 2.503 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.454 / OOS -1.156 — `volume_breakout|n=20,rv=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 1.976 / OOS -0.451 — `volume_breakout|n=50,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.795 / OOS 0.446 — `volume_breakout|n=50,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 0.931 / OOS 0.601 — `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2026-07-16 00:00:00 → 2026-12-18 00:00:00: IS 1.199 / OOS -2.137 — `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 1.216
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 1.195
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 1.193
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only: Sharpe 1.142
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 1.138
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 1.138
- volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 1.125
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 1.123
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only: Sharpe 1.122
- volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 1.115

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "AKBNK.IS",
  "ARCLK.IS",
  "EKGYO.IS",
  "ENKAI.IS",
  "EREGL.IS",
  "FROTO.IS",
  "GUBRF.IS",
  "HEKTS.IS",
  "ISCTR.IS",
  "KCHOL.IS",
  "KRDMD.IS",
  "PETKM.IS",
  "SAHOL.IS",
  "SASA.IS",
  "SISE.IS",
  "TCELL.IS",
  "YKBNK.IS",
  "TTKOM.IS",
  "OYAKC.IS",
  "MGROS.IS"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).