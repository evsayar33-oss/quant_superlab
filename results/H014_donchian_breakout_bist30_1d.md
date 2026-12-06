# H014 — donchian_breakout on bist30 [1d]  🟡 WATCH

- Kind: rule · Source: Turtle / Donchian
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-04 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 79 (failed: 0)
- Final variant: `donchian_breakout|entry=40,exit=10|f=volume_confirm|x=signal_only|size=atr_risk0.005`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) 0.131 < 0.5
- OOS MaxDD -0.6207 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H014_donchian_breakout_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.3237 | 0.4261 |
| vol | 0.229 | 0.2648 |
| sharpe | 1.34 | 1.474 |
| sharpe_excess_rf | 1.243 | None |
| sortino | 1.789 | 2.173 |
| max_dd | -0.318 | -0.3222 |
| max_dd_bars | 683 | 371 |
| calmar | 1.018 | 1.322 |
| ulcer | 0.126 | 0.0879 |
| var95 | -0.0183 | -0.0241 |
| cvar95 | -0.0351 | -0.0377 |
| omega | 1.31 | 1.3 |
| tail_ratio | 1.292 | 1.086 |
| skew | -0.552 | -0.044 |
| kurtosis | 9.014 | 8.854 |
| hit_rate | 0.516 | 0.537 |
| turnover_ann | 7.03 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.131**
- Deflated Sharpe: **1.0** · PBO: **0.388** · Reality Check p: **0.968**
- PSR 1.0 · Info ratio -0.471 · Beta 0.651 · Up/Down capture 0.652/0.612
- Sharpe with 2× costs: 1.279 · Walk-forward efficiency: 0.817
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.145, 'maxdd_p05': -0.4791, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.7, '2017': 3.41, '2018': -1.51, '2019': 0.72, '2020': 2.0, '2021': 1.95, '2022': 4.06, '2023': 0.38, '2024': 1.42, '2025': 0.05, '2026': -0.36}
- In USD: CAGR 0.0193 · Sharpe 0.211 · excess-rf Sharpe 0.131 · MaxDD -0.6207

![monthly](charts/H014_donchian_breakout_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.05, "ann_ret": 0.5057, "bars": 2075}, "bear": {"sharpe": -1.68, "ann_ret": -0.2708, "bars": 714}, "calm": {"sharpe": 2.41, "ann_ret": 0.4181, "bars": 1452}, "stressed": {"sharpe": 0.67, "ann_ret": 0.1861, "bars": 1337}, "vix_lt_20": {"sharpe": 1.33, "ann_ret": 0.2634, "bars": 1949}, "vix_20_30": {"sharpe": 1.65, "ann_ret": 0.4646, "bars": 686}, "vix_ge_30": {"sharpe": 0.49, "ann_ret": 0.1552, "bars": 154}, "curve_inverted": {"sharpe": 0.79, "ann_ret": 0.206, "bars": 613}, "curve_normal": {"sharpe": 1.53, "ann_ret": 0.3353, "bars": 2176}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00235, "1": 0.00057, "2": 0.00048, "3": 0.00165, "4": 0.00094}, "month": {"1": 0.00225, "2": 0.00111, "3": 6e-05, "4": 0.00123, "5": -3e-05, "6": 0.00167, "7": 0.00159, "8": 0.00127, "9": -0.00067, "10": 0.00075, "11": 0.00253, "12": 0.00259}}`

## Trades (OOS)
`{"n_trades": 434, "trades_per_year": 39.8, "win_rate": 0.426, "avg_trade": 0.0408, "median_trade": -0.027, "avg_win": 0.2184, "avg_loss": -0.0912, "profit_factor": 1.779, "payoff": 2.394, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.187, "max_consec_losses": 14, "avg_bars": 39.5, "avg_bars_win": 63.7, "avg_bars_loss": 21.6, "avg_mfe": 0.2279, "avg_mae": -0.0789, "edge_ratio": 2.89, "exit_reasons": {"signal": 434}, "long_short": {"1": {"count": 434, "mean": 0.0408}}}`

## Robustness
- **delay**: `{"sharpe": 1.057, "sharpe_delayed_1bar": 1.08, "retained": 1.023}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 1.051, "neighbour_median": 1.014, "share_positive": 1.0, "stability": 0.965}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.044, "sharpe_median": 1.082}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.3445, "random_median_ann": 0.2783, "random_p95_ann": 0.3312, "trades_actual": 832, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0854, "maxdd_p95": -0.1292, "final_p05": 18.961, "final_median": 18.961, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 2.7083, "terminal_median": 14.281, "maxdd_p05": -0.5103, "probability_drawdown_below_50pct": 0.062, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 5047, "mean": -0.0006, "hit": 0.392, "t": -1.56, "per_bar": -0.00056}, "2": {"n": 5047, "mean": 0.0014, "hit": 0.487, "t": 2.71, "per_bar": 0.00072}, "3": {"n": 5047, "mean": 0.0032, "hit": 0.521, "t": 4.79, "per_bar": 0.00108}, "5": {"n": 5047, "mean": 0.0069, "hit": 0.537, "t": 7.7, "per_bar": 0.00138}, "10": {"n": 5047, "mean": 0.0163, "hit": 0.558, "t": 12.63, "per_bar": 0.00163}, "15": {"n": 5047, "mean": 0.0266, "hit": 0.578, "t": 16.89, "per_bar": 0.00177}, "20": {"n": 5041, "mean": 0.0367, "hit": 0.589, "t": 20.28, "per_bar": 0.00183}, "40": {"n": 5038, "mean": 0.0698, "hit": 0.616, "t": 25.1, "per_bar": 0.00174}, "60": {"n": 5037, "mean": 0.0978, "hit": 0.627, "t": 28.19, "per_bar": 0.00163}, "best_holding_bars": 60}`
![hold](charts/H014_donchian_breakout_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 5047, "mean": 0.0521, "hit": 0.616, "per_bar": 0.0015, "t": 25.2786}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 5047, "mean": 0.0656, "hit": 0.6081, "per_bar": 0.0016, "t": 23.6203}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 5047, "mean": 0.038, "hit": 0.6437, "per_bar": 0.0012, "t": 22.5813}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 5047, "mean": 0.0433, "hit": 0.5681, "per_bar": 0.0015, "t": 21.5882}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 5047, "mean": 0.0553, "hit": 0.5564, "per_bar": 0.0017, "t": 20.2781}]`
![exit](charts/H014_donchian_breakout_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.34, "cagr": 0.3237, "max_dd": -0.318}, "vol_target_0.1": {"sharpe": 1.235, "cagr": 0.1428, "max_dd": -0.2788}, "vol_target_0.15": {"sharpe": 1.297, "cagr": 0.2227, "max_dd": -0.3463}, "vol_target_0.2": {"sharpe": 1.312, "cagr": 0.2948, "max_dd": -0.3888}, "dd_brake_0.1": {"sharpe": 1.349, "cagr": 0.2732, "max_dd": -0.2471}, "dd_brake_0.2": {"sharpe": 1.296, "cagr": 0.2957, "max_dd": -0.3249}, "equity_ma_42": {"sharpe": 1.399, "cagr": 0.288, "max_dd": -0.3194}, "equity_ma_128": {"sharpe": 1.459, "cagr": 0.3234, "max_dd": -0.2458}, "best_by_calmar": "equity_ma_128"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +15.8%, Sharpe 1.057, maks. düşüş -26.7%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -6.2% | -9.8% |
| lira_aug_2018 | +1.1% | -3.9% |
| covid_2020 | -7.5% | -6.2% |
| agbal_mar_2021 | -8.9% | -8.8% |
| lira_dec_2021 | +12.8% | -16.4% |
| earthquake_2023 | +2.4% | -1.5% |
| imamoglu_mar_2025 | -10.5% | -11.4% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/7 · 0.962 · -20% / (0.1, 0.2): 5/7 · 0.865 · -27% / (0.12, 0.25): 5/7 · 0.926 · -22% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/7 · 0.918 · -22% / 0.15: 5/7 · 1.003 · -24% / 0.25: 2/7 · 1.07 · -25% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · 0.919 · -27% / 60: 5/7 · 1.101 · -21% / 90: 6/7 · 1.155 · -21% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/7 · 1.018 · -28% / 0.05: 1/7 · 1.059 · -27% / 0.07: 0/7 · 1.057 · -27% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 2/7 · 0.97 · -29% / 0.06: 2/7 · 1.055 · -26% / 0.08: 2/7 · 1.048 · -27% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.283 / OOS 2.621 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.469 / OOS 3.667 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.214 / OOS 1.957 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.489 / OOS 5.222 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.901 / OOS -0.428 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.486 / OOS 2.572 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.562 / OOS 3.192 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.743 / OOS -0.899 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.15 / OOS -0.473 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.962 / OOS 1.139 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.119 / OOS 0.105 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2026-07-16 00:00:00 → 2026-12-04 00:00:00: IS 1.17 / OOS -1.984 — `donchian_breakout|entry=40,exit=10|f=volume_confirm|x=signal_only|size=atr_risk0.005`

## Best variants (full sample, reference only)
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only: Sharpe 1.255
- donchian_breakout|entry=100,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.02: Sharpe 1.252
- donchian_breakout|entry=100,exit=20|f=none|x=signal_only|size=atr_risk0.02: Sharpe 1.247
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.02: Sharpe 1.241
- donchian_breakout|entry=20,exit=20|f=none|x=signal_only: Sharpe 1.238
- donchian_breakout|entry=40,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.02: Sharpe 1.229
- donchian_breakout|entry=100,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.01: Sharpe 1.194
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.01: Sharpe 1.184
- donchian_breakout|entry=20,exit=10|f=volume_confirm|x=signal_only: Sharpe 1.183
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only|size=vol0.2: Sharpe 1.183

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "EKGYO.IS"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).