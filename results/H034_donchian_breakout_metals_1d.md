# H034 — donchian_breakout on metals [1d]  ❌ REJECT

- Kind: rule · Source: Turtle / Donchian
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-04 00:00:00 · 5 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 114 (failed: 0)
- Final variant: `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`

## Verdict reasons
- DSR 0.057 < 0.9 (luck not excluded after 114 trials)
- OOS Sharpe (excess of T-bill) -0.405 < 0.5
- OOS MaxDD -0.4505 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.139 < 0.85
- only 20% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H034_donchian_breakout_metals_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | -0.0293 | 0.0478 |
| vol | 0.1016 | 0.2214 |
| sharpe | -0.241 | 0.322 |
| sharpe_excess_rf | -0.405 | None |
| sortino | -0.539 | 0.444 |
| max_dd | -0.4505 | -0.4721 |
| max_dd_bars | 3575 | 2108 |
| calmar | -0.065 | 0.101 |
| ulcer | 0.3 | 0.2221 |
| var95 | -0.0099 | -0.0211 |
| cvar95 | -0.0166 | -0.0327 |
| omega | 0.947 | 1.059 |
| tail_ratio | 0.895 | 1.028 |
| skew | -0.977 | -0.69 |
| kurtosis | 23.212 | 8.588 |
| hit_rate | 0.408 | 0.528 |
| turnover_ann | 8.86 | None |

- **Gate Sharpe (excess of T-bill): -0.405**
- Deflated Sharpe: **0.057** · PBO: **0.883** · Reality Check p: **0.998**
- PSR 0.174 · Info ratio -0.414 · Beta 0.058 · Up/Down capture 0.053/0.076
- Sharpe with 2× costs: -0.302 · Walk-forward efficiency: -1.103
- Bootstrap: {'p_sharpe_pos': 0.139, 'cagr_p05': -0.0636, 'maxdd_p05': -0.6866, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.51, '2013': -0.32, '2014': -0.79, '2015': -0.25, '2016': -0.09, '2017': -1.27, '2018': -0.28, '2019': 0.47, '2020': -0.44, '2021': -0.47, '2022': -0.62, '2023': -1.09, '2024': 0.26, '2025': 0.63, '2026': 0.0}

![monthly](charts/H034_donchian_breakout_metals_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.25, "ann_ret": -0.0259, "bars": 2225}, "bear": {"sharpe": -0.23, "ann_ret": -0.0225, "bars": 1523}, "calm": {"sharpe": 0.55, "ann_ret": 0.047, "bars": 1973}, "stressed": {"sharpe": -0.89, "ann_ret": -0.104, "bars": 1775}, "vix_lt_20": {"sharpe": 0.06, "ann_ret": 0.0059, "bars": 2815}, "vix_20_30": {"sharpe": -1.05, "ann_ret": -0.0921, "bars": 774}, "vix_ge_30": {"sharpe": -1.0, "ann_ret": -0.2339, "bars": 159}, "curve_inverted": {"sharpe": -0.05, "ann_ret": -0.0045, "bars": 615}, "curve_normal": {"sharpe": -0.27, "ann_ret": -0.0284, "bars": 3133}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -0.00013, "1": -0.00014, "2": 0.00043, "3": -0.00015, "4": -0.00051}, "month": {"1": -0.0003, "2": 0.00033, "3": -0.00069, "4": -0.00038, "5": -1e-05, "6": -0.00017, "7": 0.00051, "8": 0.00036, "9": -9e-05, "10": -0.00041, "11": -5e-05, "12": -0.00026}}`

## Trades (OOS)
`{"n_trades": 307, "trades_per_year": 20.6, "win_rate": 0.287, "avg_trade": -0.0163, "median_trade": -0.0227, "avg_win": 0.0566, "avg_loss": -0.0456, "profit_factor": 0.498, "payoff": 1.24, "expectancy_r": null, "sqn": null, "kelly_fraction": -0.288, "max_consec_losses": 16, "avg_bars": 20.9, "avg_bars_win": 34.8, "avg_bars_loss": 15.4, "avg_mfe": 0.058, "avg_mae": -0.0379, "edge_ratio": 1.531, "exit_reasons": {"signal": 307}, "long_short": {"-1": {"count": 123, "mean": -0.0232}, "1": {"count": 184, "mean": -0.0118}}}`

## Robustness
- **delay**: `{"sharpe": -0.018, "sharpe_delayed_1bar": -0.075, "retained": null}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": -0.017, "neighbour_median": -0.069, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.039, "sharpe_median": -0.008}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.0064, "random_median_ann": 0.0532, "random_p95_ann": 0.0934, "trades_actual": 162, "p_value": 0.92}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.1193, "maxdd_p95": -0.1748, "final_p05": 0.0069, "final_median": 0.0069, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.7316, "terminal_median": -0.4931, "maxdd_p05": -0.749, "probability_drawdown_below_50pct": 0.691, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 813, "mean": -0.0007, "hit": 0.325, "t": -1.48, "per_bar": -0.00071}, "2": {"n": 813, "mean": 0.0008, "hit": 0.515, "t": 0.86, "per_bar": 0.00038}, "3": {"n": 813, "mean": 0.0016, "hit": 0.515, "t": 1.5, "per_bar": 0.00053}, "5": {"n": 813, "mean": 0.0019, "hit": 0.552, "t": 1.27, "per_bar": 0.00039}, "10": {"n": 813, "mean": 0.0032, "hit": 0.504, "t": 1.45, "per_bar": 0.00032}, "15": {"n": 813, "mean": 0.004, "hit": 0.531, "t": 1.4, "per_bar": 0.00027}, "20": {"n": 813, "mean": 0.0067, "hit": 0.541, "t": 2.01, "per_bar": 0.00034}, "40": {"n": 813, "mean": 0.0105, "hit": 0.507, "t": 2.45, "per_bar": 0.00026}, "60": {"n": 813, "mean": 0.0259, "hit": 0.526, "t": 5.0, "per_bar": 0.00043}, "best_holding_bars": 60}`
![hold](charts/H034_donchian_breakout_metals_1d_hold.png)
- Event study short: `{"1": {"n": 142, "mean": 0.0011, "hit": 0.317, "t": 0.55, "per_bar": 0.00112}, "2": {"n": 142, "mean": 0.0006, "hit": 0.415, "t": 0.16, "per_bar": 0.0003}, "3": {"n": 142, "mean": 0.0, "hit": 0.479, "t": 0.0, "per_bar": 1e-05}, "5": {"n": 142, "mean": -0.0133, "hit": 0.408, "t": -1.93, "per_bar": -0.00267}, "10": {"n": 129, "mean": -0.0107, "hit": 0.403, "t": -1.15, "per_bar": -0.00107}, "15": {"n": 122, "mean": -0.0114, "hit": 0.443, "t": -1.0, "per_bar": -0.00076}, "20": {"n": 122, "mean": -0.0298, "hit": 0.303, "t": -2.45, "per_bar": -0.00149}, "40": {"n": 122, "mean": -0.0238, "hit": 0.41, "t": -1.59, "per_bar": -0.0006}, "60": {"n": 122, "mean": -0.0433, "hit": 0.459, "t": -2.33, "per_bar": -0.00072}, "best_holding_bars": 1}`
- Best stop / target / max-hold combinations: `[{"stop": 0.02, "target": 0.1, "max_hold": 20, "n": 813, "mean": 0.0097, "hit": 0.3395, "per_bar": 0.001, "t": 5.8332}, {"stop": 0.02, "target": 0.15, "max_hold": 40, "n": 813, "mean": 0.0126, "hit": 0.2657, "per_bar": 0.0009, "t": 5.7859}, {"stop": 0.02, "target": 0.1, "max_hold": 40, "n": 813, "mean": 0.0103, "hit": 0.2952, "per_bar": 0.0009, "t": 5.7817}, {"stop": 0.02, "target": 0.05, "max_hold": 40, "n": 813, "mean": 0.0069, "hit": 0.4047, "per_bar": 0.0009, "t": 5.7193}, {"stop": 0.02, "target": 0.15, "max_hold": 20, "n": 813, "mean": 0.0106, "hit": 0.321, "per_bar": 0.0011, "t": 5.5724}]`
![exit](charts/H034_donchian_breakout_metals_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.241, "cagr": -0.0293, "max_dd": -0.4505}, "vol_target_0.1": {"sharpe": -0.159, "cagr": -0.0216, "max_dd": -0.385}, "vol_target_0.15": {"sharpe": -0.16, "cagr": -0.0314, "max_dd": -0.4992}, "vol_target_0.2": {"sharpe": -0.165, "cagr": -0.0392, "max_dd": -0.5687}, "dd_brake_0.1": {"sharpe": -0.238, "cagr": -0.0166, "max_dd": -0.2953}, "dd_brake_0.2": {"sharpe": -0.324, "cagr": -0.0264, "max_dd": -0.3927}, "equity_ma_41": {"sharpe": -0.121, "cagr": -0.0131, "max_dd": -0.285}, "equity_ma_125": {"sharpe": -0.348, "cagr": -0.0299, "max_dd": -0.4169}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -0.2%, Sharpe -0.018, maks. düşüş -23.0%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | +3.2% | -1.9% |
| euro_2011 | +2.5% | -1.5% |
| gold_crash_2013 | +0.0% | 0.0% |
| covid_2020 | -0.7% | -3.7% |
| rates_2022 | -4.4% | -5.9% |
| tariff_apr_2025 | -2.5% | -3.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · -0.088 · -15% / (0.1, 0.2): 3/6 · -0.124 · -17% / (0.12, 0.25): 3/6 · -0.015 · -18% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 1/6 · -0.041 · -22% / 0.15: 1/6 · -0.029 · -23% / 0.25: 0/6 · -0.018 · -23% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 2/6 · -0.285 · -28% / 60: 2/6 · -0.204 · -25% / 90: 2/6 · -0.123 · -21% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · -0.018 · -23% / 0.05: 0/6 · -0.018 · -23% / 0.07: 0/6 · -0.018 · -23% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · -0.089 · -26% / 0.06: 0/6 · -0.017 · -23% / 0.08: 0/6 · -0.015 · -23% |

## Walk-forward windows
- 2020-12-22 00:00:00 → 2021-06-22 00:00:00: IS 0.532 / OOS 0.309 — `donchian_breakout|entry=40,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2021-06-23 00:00:00 → 2021-12-17 00:00:00: IS 0.734 / OOS -0.808 — `donchian_breakout|entry=40,exit=10|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2021-12-20 00:00:00 → 2022-06-17 00:00:00: IS 0.45 / OOS -1.077 — `donchian_breakout|entry=40,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2022-06-21 00:00:00 → 2022-12-15 00:00:00: IS 0.287 / OOS -0.705 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2022-12-16 00:00:00 → 2023-06-16 00:00:00: IS -0.058 / OOS -0.508 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2023-06-20 00:00:00 → 2023-12-13 00:00:00: IS -0.127 / OOS -1.947 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2023-12-14 00:00:00 → 2024-06-13 00:00:00: IS -0.534 / OOS 0.756 — `donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2024-06-14 00:00:00 → 2024-12-11 00:00:00: IS -0.547 / OOS -2.657 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=vol0.1`
- 2024-12-12 00:00:00 → 2025-06-12 00:00:00: IS -0.361 / OOS -1.382 — `donchian_breakout|entry=55,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`
- 2025-06-13 00:00:00 → 2025-12-09 00:00:00: IS -0.278 / OOS 1.663 — `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`
- 2025-12-10 00:00:00 → 2026-06-10 00:00:00: IS 0.388 / OOS 0.535 — `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`
- 2026-06-11 00:00:00 → 2026-12-04 00:00:00: IS 0.503 / OOS -0.86 — `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`

## Best variants (full sample, reference only)
- donchian_breakout|entry=40,exit=20|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.021
- donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.009
- donchian_breakout|entry=40,exit=20|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.006
- donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=vol0.1: Sharpe -0.004
- donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=atr_risk0.005: Sharpe -0.007
- donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe -0.014
- donchian_breakout|entry=40,exit=20|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.015
- donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=atr_risk0.01: Sharpe -0.017
- donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1: Sharpe -0.017
- donchian_breakout|entry=100,exit=10|f=none|x=signal_only|size=vol0.1: Sharpe -0.02

## Current targets / signals
```json
{
 "positions": {
  "GC=F": -0.0939,
  "SI=F": -0.0532,
  "HG=F": -0.0899,
  "PL=F": -0.0608,
  "PA=F": -0.0477
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).