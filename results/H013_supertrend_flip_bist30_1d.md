# H013 — supertrend_flip on bist30 [1d]  ❌ REJECT

- Kind: rule · Source: Supertrend (ATR bands)
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-04 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 80 (failed: 0)
- Final variant: `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.622 < 0.5
- OOS MaxDD -0.7856 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H013_supertrend_flip_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.143 | 0.4261 |
| vol | 0.115 | 0.2648 |
| sharpe | 1.22 | 1.474 |
| sharpe_excess_rf | 1.026 | None |
| sortino | 1.556 | 2.173 |
| max_dd | -0.1894 | -0.3222 |
| max_dd_bars | 1095 | 371 |
| calmar | 0.755 | 1.322 |
| ulcer | 0.0944 | 0.0879 |
| var95 | -0.0084 | -0.0241 |
| cvar95 | -0.0168 | -0.0377 |
| omega | 1.353 | 1.3 |
| tail_ratio | 1.416 | 1.086 |
| skew | -0.03 | -0.044 |
| kurtosis | 13.405 | 8.854 |
| hit_rate | 0.516 | 0.537 |
| turnover_ann | 5.85 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.622**
- Deflated Sharpe: **0.999** · PBO: **0.463** · Reality Check p: **1.0**
- PSR 1.0 · Info ratio -1.168 · Beta 0.268 · Up/Down capture 0.291/0.27
- Sharpe with 2× costs: 1.117 · Walk-forward efficiency: 0.823
- Bootstrap: {'p_sharpe_pos': 0.999, 'cagr_p05': 0.0438, 'maxdd_p05': -0.3536, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.15, '2017': 2.08, '2018': -1.62, '2019': 1.08, '2020': 2.81, '2021': 2.13, '2022': 4.17, '2023': 0.22, '2024': 1.82, '2025': 0.04, '2026': -0.58}
- In USD: CAGR -0.1198 · Sharpe -0.514 · excess-rf Sharpe -0.622 · MaxDD -0.7856

![monthly](charts/H013_supertrend_flip_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.85, "ann_ret": 0.2302, "bars": 2075}, "bear": {"sharpe": -1.54, "ann_ret": -0.121, "bars": 714}, "calm": {"sharpe": 2.17, "ann_ret": 0.1999, "bars": 1452}, "stressed": {"sharpe": 0.56, "ann_ret": 0.0755, "bars": 1337}, "vix_lt_20": {"sharpe": 0.81, "ann_ret": 0.0704, "bars": 1949}, "vix_20_30": {"sharpe": 1.99, "ann_ret": 0.3373, "bars": 686}, "vix_ge_30": {"sharpe": 1.19, "ann_ret": 0.1473, "bars": 154}, "curve_inverted": {"sharpe": 0.99, "ann_ret": 0.1214, "bars": 613}, "curve_normal": {"sharpe": 1.29, "ann_ret": 0.1456, "bars": 2176}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0015, "1": -0.00028, "2": 0.0003, "3": 0.00075, "4": 0.00047}, "month": {"1": 0.00015, "2": 0.00019, "3": -0.00022, "4": 3e-05, "5": -0.00018, "6": 0.00058, "7": 0.00065, "8": 0.00105, "9": 0.00014, "10": 0.00026, "11": 0.00266, "12": 0.0012}}`

## Trades (OOS)
`{"n_trades": 943, "trades_per_year": 86.6, "win_rate": 0.387, "avg_trade": 0.0242, "median_trade": -0.033, "avg_win": 0.1762, "avg_loss": -0.0718, "profit_factor": 1.55, "payoff": 2.455, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.137, "max_consec_losses": 26, "avg_bars": 21.6, "avg_bars_win": 34.7, "avg_bars_loss": 13.3, "avg_mfe": 0.158, "avg_mae": -0.064, "edge_ratio": 2.47, "exit_reasons": {"signal": 943}, "long_short": {"1": {"count": 943, "mean": 0.0242}}}`

## Robustness
- **delay**: `{"sharpe": 1.231, "sharpe_delayed_1bar": 1.171, "retained": 0.951}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 1.229, "neighbour_median": 1.215, "share_positive": 1.0, "stability": 0.988}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.225, "sharpe_median": 1.256}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.3967, "random_median_ann": 0.3504, "random_p95_ann": 0.3764, "trades_actual": 1170, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0376, "maxdd_p95": -0.0547, "final_p05": 17.6344, "final_median": 17.6344, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 0.5711, "terminal_median": 2.5564, "maxdd_p05": -0.3548, "probability_drawdown_below_50pct": 0.002, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1661, "mean": -0.0003, "hit": 0.397, "t": -0.52, "per_bar": -0.00028}, "2": {"n": 1661, "mean": 0.0023, "hit": 0.495, "t": 2.9, "per_bar": 0.00117}, "3": {"n": 1661, "mean": 0.0042, "hit": 0.51, "t": 4.21, "per_bar": 0.0014}, "5": {"n": 1660, "mean": 0.0078, "hit": 0.537, "t": 5.82, "per_bar": 0.00156}, "10": {"n": 1660, "mean": 0.012, "hit": 0.546, "t": 6.18, "per_bar": 0.0012}, "15": {"n": 1659, "mean": 0.0208, "hit": 0.566, "t": 8.81, "per_bar": 0.00138}, "20": {"n": 1655, "mean": 0.0305, "hit": 0.582, "t": 10.64, "per_bar": 0.00152}, "40": {"n": 1646, "mean": 0.0599, "hit": 0.608, "t": 13.93, "per_bar": 0.0015}, "60": {"n": 1645, "mean": 0.088, "hit": 0.621, "t": 16.0, "per_bar": 0.00147}, "best_holding_bars": 60}`
![hold](charts/H013_supertrend_flip_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 1661, "mean": 0.0549, "hit": 0.593, "per_bar": 0.0014, "t": 12.8543}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1661, "mean": 0.0427, "hit": 0.596, "per_bar": 0.0012, "t": 12.5195}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 1661, "mean": 0.0477, "hit": 0.5569, "per_bar": 0.0014, "t": 11.4768}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1661, "mean": 0.0323, "hit": 0.6165, "per_bar": 0.001, "t": 11.2985}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 1661, "mean": 0.0365, "hit": 0.5611, "per_bar": 0.0012, "t": 11.0451}]`
![exit](charts/H013_supertrend_flip_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.22, "cagr": 0.143, "max_dd": -0.1894}, "vol_target_0.1": {"sharpe": 1.148, "cagr": 0.1087, "max_dd": -0.1776}, "vol_target_0.15": {"sharpe": 1.194, "cagr": 0.1531, "max_dd": -0.2309}, "vol_target_0.2": {"sharpe": 1.215, "cagr": 0.1912, "max_dd": -0.2753}, "dd_brake_0.1": {"sharpe": 1.224, "cagr": 0.1312, "max_dd": -0.1737}, "dd_brake_0.2": {"sharpe": 1.22, "cagr": 0.143, "max_dd": -0.1894}, "equity_ma_42": {"sharpe": 1.6, "cagr": 0.1654, "max_dd": -0.1401}, "equity_ma_128": {"sharpe": 1.282, "cagr": 0.1354, "max_dd": -0.1604}, "best_by_calmar": "equity_ma_42"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +15.8%, Sharpe 1.231, maks. düşüş -22.1%, MC P(≤−%50) 0.0%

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
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/7 · 1.133 · -17% / (0.1, 0.2): 3/7 · 1.168 · -19% / (0.12, 0.25): 2/7 · 1.212 · -18% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 4/7 · 1.191 · -14% / 0.15: 4/7 · 1.262 · -18% / 0.25: 2/7 · 1.25 · -22% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/7 · 1.109 · -20% / 60: 4/7 · 1.082 · -22% / 90: 5/7 · 1.081 · -20% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/7 · 1.193 · -23% / 0.05: 1/7 · 1.231 · -22% / 0.07: 0/7 · 1.226 · -22% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.123 · -22% / 0.06: 3/7 · 1.226 · -22% / 0.08: 3/7 · 1.232 · -22% |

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
- 2026-07-16 00:00:00 → 2026-12-04 00:00:00: IS 1.195 / OOS -1.821 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only`

## Best variants (full sample, reference only)
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.259
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.259
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only: Sharpe 1.243
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.232
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.232
- supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.229
- supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.229
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only: Sharpe 1.229
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.226
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.226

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