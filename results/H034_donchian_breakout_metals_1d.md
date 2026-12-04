# H034 — donchian_breakout on metals [1d]  ❌ REJECT

- Kind: rule · Source: Turtle / Donchian
- For system: `metals`
- Data: 2008-01-02 00:00:00 → 2026-12-02 00:00:00 · 5 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0005, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 114 (failed: 0)
- Final variant: `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`

## Verdict reasons
- DSR 0.059 < 0.9 (luck not excluded after 114 trials)
- OOS Sharpe (excess of T-bill) -0.395 < 0.5
- OOS MaxDD -0.4675 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.142 < 0.85
- only 27% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H034_donchian_breakout_metals_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | -0.0301 | 0.0456 |
| vol | 0.1054 | 0.2213 |
| sharpe | -0.237 | 0.313 |
| sharpe_excess_rf | -0.395 | None |
| sortino | -0.527 | 0.431 |
| max_dd | -0.4675 | -0.4721 |
| max_dd_bars | 3573 | 2108 |
| calmar | -0.064 | 0.097 |
| ulcer | 0.3004 | 0.2219 |
| var95 | -0.0103 | -0.0211 |
| cvar95 | -0.0173 | -0.0327 |
| omega | 0.947 | 1.057 |
| tail_ratio | 0.883 | 1.027 |
| skew | -0.877 | -0.694 |
| kurtosis | 21.503 | 8.61 |
| hit_rate | 0.408 | 0.528 |
| turnover_ann | 9.03 | None |

- **Gate Sharpe (excess of T-bill): -0.395**
- Deflated Sharpe: **0.059** · PBO: **0.898** · Reality Check p: **0.994**
- PSR 0.179 · Info ratio -0.406 · Beta 0.062 · Up/Down capture 0.056/0.08
- Sharpe with 2× costs: -0.297 · Walk-forward efficiency: -1.087
- Bootstrap: {'p_sharpe_pos': 0.142, 'cagr_p05': -0.0649, 'maxdd_p05': -0.6807, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': -0.51, '2013': -0.18, '2014': -0.74, '2015': -0.23, '2016': -0.02, '2017': -1.27, '2018': -0.32, '2019': 0.44, '2020': -0.44, '2021': -0.7, '2022': -0.56, '2023': -1.07, '2024': 0.33, '2025': 0.64, '2026': 0.12}

![monthly](charts/H034_donchian_breakout_metals_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.25, "ann_ret": -0.027, "bars": 2225}, "bear": {"sharpe": -0.22, "ann_ret": -0.0221, "bars": 1522}, "calm": {"sharpe": 0.53, "ann_ret": 0.0468, "bars": 1973}, "stressed": {"sharpe": -0.86, "ann_ret": -0.1048, "bars": 1774}, "vix_lt_20": {"sharpe": 0.07, "ann_ret": 0.0061, "bars": 2814}, "vix_20_30": {"sharpe": -1.16, "ann_ret": -0.1116, "bars": 774}, "vix_ge_30": {"sharpe": -0.61, "ann_ret": -0.1538, "bars": 159}, "curve_inverted": {"sharpe": -0.01, "ann_ret": -0.0006, "bars": 615}, "curve_normal": {"sharpe": -0.28, "ann_ret": -0.0298, "bars": 3132}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -0.00015, "1": -0.00015, "2": 0.00045, "3": -0.00011, "4": -0.00055}, "month": {"1": -0.00033, "2": 0.00041, "3": -0.0007, "4": -0.00039, "5": -2e-05, "6": -0.00019, "7": 0.00052, "8": 0.00036, "9": -9e-05, "10": -0.00041, "11": -5e-05, "12": -0.00031}}`

## Trades (OOS)
`{"n_trades": 308, "trades_per_year": 20.7, "win_rate": 0.289, "avg_trade": -0.0158, "median_trade": -0.0228, "avg_win": 0.058, "avg_loss": -0.0457, "profit_factor": 0.515, "payoff": 1.268, "expectancy_r": null, "sqn": null, "kelly_fraction": -0.272, "max_consec_losses": 17, "avg_bars": 20.9, "avg_bars_win": 34.7, "avg_bars_loss": 15.3, "avg_mfe": 0.0585, "avg_mae": -0.0379, "edge_ratio": 1.544, "exit_reasons": {"signal": 308}, "long_short": {"-1": {"count": 124, "mean": -0.0233}, "1": {"count": 184, "mean": -0.0107}}}`

## Robustness
- **delay**: `{"sharpe": -0.005, "sharpe_delayed_1bar": -0.063, "retained": null}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": -0.005, "neighbour_median": -0.056, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.046, "sharpe_median": -0.013}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.0019, "random_median_ann": 0.059, "random_p95_ann": 0.1053, "trades_actual": 162, "p_value": 0.88}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.1193, "maxdd_p95": -0.1748, "final_p05": 0.0068, "final_median": 0.0068, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.7368, "terminal_median": -0.5006, "maxdd_p05": -0.7639, "probability_drawdown_below_50pct": 0.707, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 813, "mean": -0.0007, "hit": 0.325, "t": -1.48, "per_bar": -0.00071}, "2": {"n": 813, "mean": 0.0008, "hit": 0.515, "t": 0.86, "per_bar": 0.00038}, "3": {"n": 813, "mean": 0.0016, "hit": 0.515, "t": 1.5, "per_bar": 0.00053}, "5": {"n": 813, "mean": 0.0019, "hit": 0.552, "t": 1.27, "per_bar": 0.00039}, "10": {"n": 813, "mean": 0.0032, "hit": 0.504, "t": 1.45, "per_bar": 0.00032}, "15": {"n": 813, "mean": 0.004, "hit": 0.531, "t": 1.4, "per_bar": 0.00027}, "20": {"n": 813, "mean": 0.0067, "hit": 0.541, "t": 2.01, "per_bar": 0.00034}, "40": {"n": 813, "mean": 0.0105, "hit": 0.507, "t": 2.45, "per_bar": 0.00026}, "60": {"n": 812, "mean": 0.0262, "hit": 0.527, "t": 5.04, "per_bar": 0.00044}, "best_holding_bars": 60}`
![hold](charts/H034_donchian_breakout_metals_1d_hold.png)
- Event study short: `{"1": {"n": 142, "mean": 0.0011, "hit": 0.317, "t": 0.55, "per_bar": 0.00112}, "2": {"n": 142, "mean": 0.0006, "hit": 0.415, "t": 0.16, "per_bar": 0.0003}, "3": {"n": 142, "mean": 0.0, "hit": 0.479, "t": 0.0, "per_bar": 1e-05}, "5": {"n": 138, "mean": -0.0106, "hit": 0.42, "t": -1.53, "per_bar": -0.00212}, "10": {"n": 124, "mean": -0.0089, "hit": 0.419, "t": -0.93, "per_bar": -0.00089}, "15": {"n": 122, "mean": -0.0114, "hit": 0.443, "t": -1.0, "per_bar": -0.00076}, "20": {"n": 122, "mean": -0.0298, "hit": 0.303, "t": -2.45, "per_bar": -0.00149}, "40": {"n": 122, "mean": -0.0238, "hit": 0.41, "t": -1.59, "per_bar": -0.0006}, "60": {"n": 122, "mean": -0.0433, "hit": 0.459, "t": -2.33, "per_bar": -0.00072}, "best_holding_bars": 1}`
- Best stop / target / max-hold combinations: `[{"stop": 0.02, "target": 0.1, "max_hold": 20, "n": 813, "mean": 0.0097, "hit": 0.3395, "per_bar": 0.001, "t": 5.8332}, {"stop": 0.02, "target": 0.15, "max_hold": 40, "n": 813, "mean": 0.0126, "hit": 0.2657, "per_bar": 0.0009, "t": 5.7859}, {"stop": 0.02, "target": 0.1, "max_hold": 40, "n": 813, "mean": 0.0103, "hit": 0.2952, "per_bar": 0.0009, "t": 5.7817}, {"stop": 0.02, "target": 0.05, "max_hold": 40, "n": 813, "mean": 0.0069, "hit": 0.4047, "per_bar": 0.0009, "t": 5.7193}, {"stop": 0.02, "target": 0.15, "max_hold": 20, "n": 813, "mean": 0.0106, "hit": 0.321, "per_bar": 0.0011, "t": 5.5724}]`
![exit](charts/H034_donchian_breakout_metals_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.237, "cagr": -0.0301, "max_dd": -0.4675}, "vol_target_0.1": {"sharpe": -0.161, "cagr": -0.0219, "max_dd": -0.396}, "vol_target_0.15": {"sharpe": -0.167, "cagr": -0.0324, "max_dd": -0.517}, "vol_target_0.2": {"sharpe": -0.162, "cagr": -0.0392, "max_dd": -0.5822}, "dd_brake_0.1": {"sharpe": -0.238, "cagr": -0.0171, "max_dd": -0.3064}, "dd_brake_0.2": {"sharpe": -0.343, "cagr": -0.0289, "max_dd": -0.4213}, "equity_ma_41": {"sharpe": -0.116, "cagr": -0.0131, "max_dd": -0.297}, "equity_ma_125": {"sharpe": -0.293, "cagr": -0.0261, "max_dd": -0.4025}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -0.1%, Sharpe -0.005, maks. düşüş -23.0%, MC P(≤−%50) 0.0%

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
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · -0.076 · -15% / (0.1, 0.2): 3/6 · -0.114 · -17% / (0.12, 0.25): 3/6 · -0.005 · -18% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 1/6 · -0.027 · -22% / 0.15: 1/6 · -0.017 · -23% / 0.25: 0/6 · -0.005 · -23% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 2/6 · -0.277 · -28% / 60: 2/6 · -0.197 · -25% / 90: 2/6 · -0.116 · -21% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · -0.005 · -23% / 0.05: 0/6 · -0.005 · -23% / 0.07: 0/6 · -0.005 · -23% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · -0.076 · -26% / 0.06: 0/6 · -0.004 · -23% / 0.08: 0/6 · -0.003 · -23% |

## Walk-forward windows
- 2020-12-21 00:00:00 → 2021-06-21 00:00:00: IS 0.548 / OOS 0.199 — `donchian_breakout|entry=40,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2021-06-22 00:00:00 → 2021-12-16 00:00:00: IS 0.743 / OOS -0.779 — `donchian_breakout|entry=40,exit=10|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2021-12-17 00:00:00 → 2022-06-16 00:00:00: IS 0.466 / OOS -1.156 — `donchian_breakout|entry=40,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2022-06-17 00:00:00 → 2022-12-14 00:00:00: IS 0.268 / OOS -0.263 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2022-12-15 00:00:00 → 2023-06-15 00:00:00: IS -0.018 / OOS -0.926 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2023-06-16 00:00:00 → 2023-12-12 00:00:00: IS -0.127 / OOS -1.946 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=atr_risk0.005`
- 2023-12-13 00:00:00 → 2024-06-12 00:00:00: IS -0.537 / OOS 0.868 — `donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2024-06-13 00:00:00 → 2024-12-10 00:00:00: IS -0.547 / OOS -2.656 — `donchian_breakout|entry=100,exit=10|f=vix_below_25|x=signal_only|size=vol0.1`
- 2024-12-11 00:00:00 → 2025-06-11 00:00:00: IS -0.361 / OOS -1.35 — `donchian_breakout|entry=55,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`
- 2025-06-12 00:00:00 → 2025-12-08 00:00:00: IS -0.274 / OOS 1.573 — `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 0.368 / OOS 0.59 — `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`
- 2026-06-10 00:00:00 → 2026-12-02 00:00:00: IS 0.507 / OOS -0.427 — `donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1`

## Best variants (full sample, reference only)
- donchian_breakout|entry=40,exit=20|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.033
- donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.017
- donchian_breakout|entry=40,exit=20|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.015
- donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=vol0.1: Sharpe 0.005
- donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=atr_risk0.005: Sharpe 0.003
- donchian_breakout|entry=20,exit=20|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe -0.0
- donchian_breakout|entry=40,exit=20|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.002
- donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=atr_risk0.01: Sharpe -0.004
- donchian_breakout|entry=100,exit=20|f=vix_below_25|x=signal_only|size=vol0.1: Sharpe -0.005
- donchian_breakout|entry=100,exit=10|f=none|x=signal_only|size=vol0.1: Sharpe -0.008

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