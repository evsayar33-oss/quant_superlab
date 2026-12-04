# H013 — supertrend_flip on bist30 [1d]  ❌ REJECT

- Kind: rule · Source: Supertrend (ATR bands)
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-02 00:00:00 · 29 assets · 256.0 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 75 (failed: 0)
- Final variant: `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.619 < 0.5
- OOS MaxDD -0.7856 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H013_supertrend_flip_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.1435 | 0.4302 |
| vol | 0.115 | 0.2648 |
| sharpe | 1.224 | 1.484 |
| sharpe_excess_rf | 1.03 | None |
| sortino | 1.562 | 2.19 |
| max_dd | -0.1894 | -0.3222 |
| max_dd_bars | 1095 | 371 |
| calmar | 0.758 | 1.335 |
| ulcer | 0.0943 | 0.0877 |
| var95 | -0.0084 | -0.0241 |
| cvar95 | -0.0168 | -0.0377 |
| omega | 1.355 | 1.302 |
| tail_ratio | 1.418 | 1.086 |
| skew | -0.031 | -0.045 |
| kurtosis | 13.399 | 8.863 |
| hit_rate | 0.516 | 0.537 |
| turnover_ann | 5.85 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.619**
- Deflated Sharpe: **0.999** · PBO: **0.479** · Reality Check p: **1.0**
- PSR 1.0 · Info ratio -1.179 · Beta 0.268 · Up/Down capture 0.291/0.271
- Sharpe with 2× costs: 1.121 · Walk-forward efficiency: 0.824
- Bootstrap: {'p_sharpe_pos': 0.998, 'cagr_p05': 0.051, 'maxdd_p05': -0.3526, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.15, '2017': 2.08, '2018': -1.62, '2019': 1.08, '2020': 2.81, '2021': 2.13, '2022': 4.16, '2023': 0.22, '2024': 1.82, '2025': 0.04, '2026': -0.53}
- In USD: CAGR -0.1193 · Sharpe -0.511 · excess-rf Sharpe -0.619 · MaxDD -0.7856

![monthly](charts/H013_supertrend_flip_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.85, "ann_ret": 0.2301, "bars": 2075}, "bear": {"sharpe": -1.53, "ann_ret": -0.1197, "bars": 712}, "calm": {"sharpe": 2.18, "ann_ret": 0.2007, "bars": 1450}, "stressed": {"sharpe": 0.56, "ann_ret": 0.0758, "bars": 1337}, "vix_lt_20": {"sharpe": 0.82, "ann_ret": 0.0711, "bars": 1948}, "vix_20_30": {"sharpe": 1.99, "ann_ret": 0.3373, "bars": 685}, "vix_ge_30": {"sharpe": 1.19, "ann_ret": 0.1473, "bars": 154}, "curve_inverted": {"sharpe": 0.99, "ann_ret": 0.1214, "bars": 613}, "curve_normal": {"sharpe": 1.3, "ann_ret": 0.1462, "bars": 2174}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0015, "1": -0.00028, "2": 0.0003, "3": 0.00076, "4": 0.00047}, "month": {"1": 0.00015, "2": 0.00019, "3": -0.00022, "4": 3e-05, "5": -0.00018, "6": 0.00058, "7": 0.00065, "8": 0.00105, "9": 0.00014, "10": 0.00026, "11": 0.00266, "12": 0.00123}}`

## Trades (OOS)
`{"n_trades": 943, "trades_per_year": 86.6, "win_rate": 0.386, "avg_trade": 0.0242, "median_trade": -0.033, "avg_win": 0.1767, "avg_loss": -0.0717, "profit_factor": 1.55, "payoff": 2.466, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.137, "max_consec_losses": 26, "avg_bars": 21.6, "avg_bars_win": 34.7, "avg_bars_loss": 13.4, "avg_mfe": 0.158, "avg_mae": -0.064, "edge_ratio": 2.47, "exit_reasons": {"signal": 943}, "long_short": {"1": {"count": 943, "mean": 0.0242}}}`

## Robustness
- **delay**: `{"sharpe": 1.233, "sharpe_delayed_1bar": 1.173, "retained": 0.951}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 1.232, "neighbour_median": 1.217, "share_positive": 1.0, "stability": 0.988}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.208, "sharpe_median": 1.242}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.3975, "random_median_ann": 0.3583, "random_p95_ann": 0.3788, "trades_actual": 1170, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0376, "maxdd_p95": -0.0547, "final_p05": 17.6344, "final_median": 17.6344, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 0.5007, "terminal_median": 2.532, "maxdd_p05": -0.3558, "probability_drawdown_below_50pct": 0.002, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1661, "mean": -0.0003, "hit": 0.394, "t": -0.52, "per_bar": -0.00028}, "2": {"n": 1661, "mean": 0.0024, "hit": 0.493, "t": 2.91, "per_bar": 0.00118}, "3": {"n": 1660, "mean": 0.0042, "hit": 0.51, "t": 4.24, "per_bar": 0.00141}, "5": {"n": 1660, "mean": 0.0078, "hit": 0.534, "t": 5.82, "per_bar": 0.00156}, "10": {"n": 1659, "mean": 0.012, "hit": 0.542, "t": 6.19, "per_bar": 0.0012}, "15": {"n": 1657, "mean": 0.0209, "hit": 0.567, "t": 8.89, "per_bar": 0.00139}, "20": {"n": 1650, "mean": 0.0308, "hit": 0.583, "t": 10.75, "per_bar": 0.00154}, "40": {"n": 1646, "mean": 0.0599, "hit": 0.608, "t": 13.93, "per_bar": 0.0015}, "60": {"n": 1644, "mean": 0.0883, "hit": 0.623, "t": 16.07, "per_bar": 0.00147}, "best_holding_bars": 60}`
![hold](charts/H013_supertrend_flip_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 1661, "mean": 0.0551, "hit": 0.5942, "per_bar": 0.0014, "t": 12.9043}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1661, "mean": 0.0428, "hit": 0.5972, "per_bar": 0.0012, "t": 12.5833}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 1661, "mean": 0.0478, "hit": 0.5581, "per_bar": 0.0014, "t": 11.4994}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1661, "mean": 0.0324, "hit": 0.6177, "per_bar": 0.001, "t": 11.3729}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 1661, "mean": 0.0365, "hit": 0.5623, "per_bar": 0.0012, "t": 11.0734}]`
![exit](charts/H013_supertrend_flip_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.224, "cagr": 0.1435, "max_dd": -0.1894}, "vol_target_0.1": {"sharpe": 1.152, "cagr": 0.1091, "max_dd": -0.1777}, "vol_target_0.15": {"sharpe": 1.198, "cagr": 0.1537, "max_dd": -0.2309}, "vol_target_0.2": {"sharpe": 1.219, "cagr": 0.192, "max_dd": -0.2753}, "dd_brake_0.1": {"sharpe": 1.226, "cagr": 0.1315, "max_dd": -0.1737}, "dd_brake_0.2": {"sharpe": 1.224, "cagr": 0.1435, "max_dd": -0.1894}, "equity_ma_42": {"sharpe": 1.601, "cagr": 0.1655, "max_dd": -0.1401}, "equity_ma_128": {"sharpe": 1.282, "cagr": 0.1354, "max_dd": -0.1604}, "best_by_calmar": "equity_ma_42"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +15.9%, Sharpe 1.233, maks. düşüş -22.1%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -2.8% | -3.8% |
| lira_aug_2018 | +0.8% | -2.0% |
| covid_2020 | -2.1% | -4.6% |
| agbal_mar_2021 | -7.4% | -7.0% |
| lira_dec_2021 | +14.7% | -16.5% |
| earthquake_2023 | +6.0% | -3.0% |
| imamoglu_mar_2025 | -9.0% | -9.4% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/7 · 1.133 · -17% / (0.1, 0.2): 3/7 · 1.168 · -19% / (0.12, 0.25): 2/7 · 1.214 · -18% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 4/7 · 1.195 · -14% / 0.15: 4/7 · 1.265 · -18% / 0.25: 2/7 · 1.252 · -22% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/7 · 1.109 · -20% / 60: 4/7 · 1.082 · -22% / 90: 5/7 · 1.081 · -20% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/7 · 1.196 · -23% / 0.05: 1/7 · 1.233 · -22% / 0.07: 0/7 · 1.229 · -22% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.126 · -22% / 0.06: 3/7 · 1.228 · -22% / 0.08: 3/7 · 1.235 · -22% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.131 / OOS 0.733 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.068 / OOS 5.192 — `supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.285 / OOS 1.051 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.1`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.208 / OOS 5.407 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.884 / OOS 0.826 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.688 / OOS 2.007 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.1`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.513 / OOS 3.676 — `supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.1`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.922 / OOS -0.506 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.1`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.191 / OOS -1.458 — `supertrend_flip|cfg=(7, 2.0)|f=regime_bench200|x=signal_only|size=vol0.1`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.983 / OOS 0.937 — `supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.193 / OOS -0.064 — `supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=vol0.1`
- 2026-07-16 00:00:00 → 2026-12-02 00:00:00: IS 1.195 / OOS -1.742 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only`

## Best variants (full sample, reference only)
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.264
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.264
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only: Sharpe 1.248
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.234
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.234
- supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.234
- supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.234
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only: Sharpe 1.232
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.229
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.229

## Current targets / signals
```json
{
 "positions": {
  "ENKAI.IS": 0.0345,
  "EREGL.IS": 0.0345,
  "FROTO.IS": 0.0345,
  "THYAO.IS": 0.0345,
  "TOASO.IS": 0.0345,
  "ALARK.IS": 0.0345,
  "TAVHL.IS": 0.0345,
  "PGSUS.IS": 0.0345
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).