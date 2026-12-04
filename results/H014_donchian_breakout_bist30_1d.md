# H014 — donchian_breakout on bist30 [1d]  🟡 WATCH

- Kind: rule · Source: Turtle / Donchian
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-02 00:00:00 · 29 assets · 256.0 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 74 (failed: 0)
- Final variant: `donchian_breakout|entry=40,exit=10|f=volume_confirm|x=signal_only|size=atr_risk0.005`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) 0.211 < 0.5
- OOS MaxDD -0.5768 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H014_donchian_breakout_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.3544 | 0.4302 |
| vol | 0.2192 | 0.2648 |
| sharpe | 1.495 | 1.484 |
| sharpe_excess_rf | 1.393 | None |
| sortino | 2.035 | 2.19 |
| max_dd | -0.318 | -0.3222 |
| max_dd_bars | 662 | 371 |
| calmar | 1.114 | 1.335 |
| ulcer | 0.0909 | 0.0877 |
| var95 | -0.0168 | -0.0241 |
| cvar95 | -0.0333 | -0.0377 |
| omega | 1.378 | 1.302 |
| tail_ratio | 1.383 | 1.086 |
| skew | -0.528 | -0.045 |
| kurtosis | 10.76 | 8.863 |
| hit_rate | 0.513 | 0.537 |
| turnover_ann | 6.31 | None |

- **Gate Sharpe (USD, excess of US T-bill): 0.211**
- Deflated Sharpe: **1.0** · PBO: **0.36** · Reality Check p: **0.994**
- PSR 1.0 · Info ratio -0.36 · Beta 0.607 · Up/Down capture 0.611/0.544
- Sharpe with 2× costs: 1.437 · Walk-forward efficiency: 0.919
- Bootstrap: {'p_sharpe_pos': 1.0, 'cagr_p05': 0.1875, 'maxdd_p05': -0.4302, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.58, '2017': 3.43, '2018': -0.82, '2019': 1.12, '2020': 2.96, '2021': 1.86, '2022': 4.06, '2023': 0.38, '2024': 1.44, '2025': 0.05, '2026': -0.36}
- In USD: CAGR 0.0431 · Sharpe 0.293 · excess-rf Sharpe 0.211 · MaxDD -0.5768

![monthly](charts/H014_donchian_breakout_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 2.11, "ann_ret": 0.5071, "bars": 2075}, "bear": {"sharpe": -1.45, "ann_ret": -0.1954, "bars": 712}, "calm": {"sharpe": 2.49, "ann_ret": 0.4071, "bars": 1450}, "stressed": {"sharpe": 0.91, "ann_ret": 0.2416, "bars": 1337}, "vix_lt_20": {"sharpe": 1.43, "ann_ret": 0.2655, "bars": 1948}, "vix_20_30": {"sharpe": 1.85, "ann_ret": 0.5097, "bars": 685}, "vix_ge_30": {"sharpe": 1.0, "ann_ret": 0.304, "bars": 154}, "curve_inverted": {"sharpe": 0.97, "ann_ret": 0.2463, "bars": 613}, "curve_normal": {"sharpe": 1.68, "ann_ret": 0.3506, "bars": 2174}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00252, "1": 0.00024, "2": 0.00074, "3": 0.0018, "4": 0.00109}, "month": {"1": 0.00175, "2": 0.00098, "3": 0.00051, "4": 0.00121, "5": 5e-05, "6": 0.00218, "7": 0.00182, "8": 0.00167, "9": -0.00059, "10": 0.00079, "11": 0.00263, "12": 0.00234}}`

## Trades (OOS)
`{"n_trades": 479, "trades_per_year": 44.0, "win_rate": 0.445, "avg_trade": 0.0464, "median_trade": -0.0194, "avg_win": 0.212, "avg_loss": -0.0861, "profit_factor": 1.971, "payoff": 2.461, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.219, "max_consec_losses": 14, "avg_bars": 38.1, "avg_bars_win": 59.7, "avg_bars_loss": 20.8, "avg_mfe": 0.2249, "avg_mae": -0.0735, "edge_ratio": 3.059, "exit_reasons": {"signal": 479}, "long_short": {"1": {"count": 479, "mean": 0.0464}}}`

## Robustness
- **delay**: `{"sharpe": 1.056, "sharpe_delayed_1bar": 1.068, "retained": 1.011}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 1.051, "neighbour_median": 1.045, "share_positive": 1.0, "stability": 0.995}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.038, "sharpe_median": 1.053}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.3456, "random_median_ann": 0.2958, "random_p95_ann": 0.3475, "trades_actual": 831, "p_value": 0.08}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0855, "maxdd_p95": -0.1236, "final_p05": 18.9885, "final_median": 18.9885, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 4.4688, "terminal_median": 19.1327, "maxdd_p05": -0.4645, "probability_drawdown_below_50pct": 0.029, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 5031, "mean": -0.0005, "hit": 0.391, "t": -1.49, "per_bar": -0.00053}, "2": {"n": 5031, "mean": 0.0015, "hit": 0.488, "t": 2.87, "per_bar": 0.00076}, "3": {"n": 5031, "mean": 0.0033, "hit": 0.524, "t": 4.89, "per_bar": 0.0011}, "5": {"n": 5031, "mean": 0.0069, "hit": 0.539, "t": 7.73, "per_bar": 0.00139}, "10": {"n": 5031, "mean": 0.0163, "hit": 0.557, "t": 12.57, "per_bar": 0.00163}, "15": {"n": 5030, "mean": 0.0265, "hit": 0.576, "t": 16.79, "per_bar": 0.00176}, "20": {"n": 5022, "mean": 0.0365, "hit": 0.589, "t": 20.17, "per_bar": 0.00183}, "40": {"n": 5022, "mean": 0.0694, "hit": 0.614, "t": 24.91, "per_bar": 0.00173}, "60": {"n": 5019, "mean": 0.0974, "hit": 0.627, "t": 28.08, "per_bar": 0.00162}, "best_holding_bars": 60}`
![hold](charts/H014_donchian_breakout_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 5031, "mean": 0.0517, "hit": 0.6154, "per_bar": 0.0015, "t": 25.0253}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 5031, "mean": 0.0652, "hit": 0.6076, "per_bar": 0.0016, "t": 23.4409}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 5031, "mean": 0.0377, "hit": 0.6434, "per_bar": 0.0012, "t": 22.3733}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 5031, "mean": 0.0429, "hit": 0.5679, "per_bar": 0.0015, "t": 21.3788}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 5031, "mean": 0.055, "hit": 0.5564, "per_bar": 0.0016, "t": 20.1321}]`
![exit](charts/H014_donchian_breakout_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.495, "cagr": 0.3544, "max_dd": -0.318}, "vol_target_0.1": {"sharpe": 1.521, "cagr": 0.1676, "max_dd": -0.1769}, "vol_target_0.15": {"sharpe": 1.532, "cagr": 0.2511, "max_dd": -0.2559}, "vol_target_0.2": {"sharpe": 1.511, "cagr": 0.3252, "max_dd": -0.3252}, "dd_brake_0.1": {"sharpe": 1.521, "cagr": 0.3134, "max_dd": -0.2471}, "dd_brake_0.2": {"sharpe": 1.49, "cagr": 0.3398, "max_dd": -0.3249}, "equity_ma_42": {"sharpe": 1.408, "cagr": 0.2831, "max_dd": -0.3194}, "equity_ma_128": {"sharpe": 1.537, "cagr": 0.3347, "max_dd": -0.2467}, "best_by_calmar": "equity_ma_128"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +15.9%, Sharpe 1.056, maks. düşüş -26.7%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -6.2% | -9.8% |
| lira_aug_2018 | +1.1% | -3.9% |
| covid_2020 | -6.6% | -5.5% |
| agbal_mar_2021 | -8.9% | -8.8% |
| lira_dec_2021 | +14.7% | -16.8% |
| earthquake_2023 | +2.4% | -1.5% |
| imamoglu_mar_2025 | -10.5% | -11.4% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/7 · 0.95 · -19% / (0.1, 0.2): 5/7 · 0.91 · -20% / (0.12, 0.25): 5/7 · 0.908 · -24% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 6/7 · 0.906 · -22% / 0.15: 5/7 · 0.997 · -24% / 0.25: 2/7 · 1.07 · -25% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · 0.909 · -28% / 60: 5/7 · 1.142 · -21% / 90: 6/7 · 1.173 · -20% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/7 · 1.018 · -28% / 0.05: 2/7 · 1.075 · -27% / 0.07: 0/7 · 1.057 · -27% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 2/7 · 0.967 · -29% / 0.06: 2/7 · 1.054 · -26% / 0.08: 1/7 · 1.044 · -27% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.427 / OOS 2.622 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.558 / OOS 3.347 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.237 / OOS 1.982 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.493 / OOS 5.222 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.865 / OOS -0.428 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=atr_risk0.02`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.495 / OOS 2.571 — `donchian_breakout|entry=20,exit=20|f=none|x=signal_only`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.564 / OOS 3.19 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.743 / OOS -0.829 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.155 / OOS -0.473 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.966 / OOS 1.139 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.125 / OOS 0.105 — `donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only`
- 2026-07-16 00:00:00 → 2026-12-02 00:00:00: IS 1.159 / OOS -2.004 — `donchian_breakout|entry=40,exit=10|f=volume_confirm|x=signal_only|size=atr_risk0.005`

## Best variants (full sample, reference only)
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only: Sharpe 1.26
- donchian_breakout|entry=20,exit=20|f=none|x=signal_only: Sharpe 1.244
- donchian_breakout|entry=20,exit=10|f=volume_confirm|x=signal_only: Sharpe 1.192
- donchian_breakout|entry=40,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.02: Sharpe 1.191
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.02: Sharpe 1.19
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only|size=vol0.2: Sharpe 1.187
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only|size=vol0.1: Sharpe 1.187
- donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=vol0.2: Sharpe 1.178
- donchian_breakout|entry=20,exit=20|f=none|x=signal_only|size=vol0.1: Sharpe 1.178
- donchian_breakout|entry=20,exit=20|f=volume_confirm|x=signal_only|size=atr_risk0.01: Sharpe 1.164

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).