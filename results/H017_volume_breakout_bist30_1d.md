# H017 — volume_breakout on bist30 [1d]  ❌ REJECT

- Kind: rule · Source: Price breakout on volume surge
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-02 00:00:00 · 29 assets · 256.0 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 57 (failed: 0)
- Final variant: `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.364 < 0.5
- OOS MaxDD -0.7585 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H017_volume_breakout_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.1893 | 0.4302 |
| vol | 0.1578 | 0.2648 |
| sharpe | 1.179 | 1.484 |
| sharpe_excess_rf | 1.037 | None |
| sortino | 1.471 | 2.19 |
| max_dd | -0.2352 | -0.3222 |
| max_dd_bars | 663 | 371 |
| calmar | 0.805 | 1.335 |
| ulcer | 0.1109 | 0.0877 |
| var95 | -0.0121 | -0.0241 |
| cvar95 | -0.024 | -0.0377 |
| omega | 1.325 | 1.302 |
| tail_ratio | 1.32 | 1.086 |
| skew | -1.068 | -0.045 |
| kurtosis | 15.936 | 8.863 |
| hit_rate | 0.432 | 0.537 |
| turnover_ann | 8.24 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.364**
- Deflated Sharpe: **0.998** · PBO: **0.613** · Reality Check p: **1.0**
- PSR 1.0 · Info ratio -0.949 · Beta 0.338 · Up/Down capture 0.363/0.33
- Sharpe with 2× costs: 1.073 · Walk-forward efficiency: 0.709
- Bootstrap: {'p_sharpe_pos': 0.997, 'cagr_p05': 0.077, 'maxdd_p05': -0.4364, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.08, '2017': 3.0, '2018': -0.73, '2019': 0.32, '2020': 1.9, '2021': 1.77, '2022': 3.47, '2023': 0.17, '2024': 0.51, '2025': -0.07, '2026': -0.32}
- In USD: CAGR -0.0841 · Sharpe -0.267 · excess-rf Sharpe -0.364 · MaxDD -0.7585

![monthly](charts/H017_volume_breakout_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.66, "ann_ret": 0.2842, "bars": 2075}, "bear": {"sharpe": -0.94, "ann_ret": -0.1001, "bars": 712}, "calm": {"sharpe": 2.26, "ann_ret": 0.3329, "bars": 1450}, "stressed": {"sharpe": 0.16, "ann_ret": 0.0267, "bars": 1337}, "vix_lt_20": {"sharpe": 1.02, "ann_ret": 0.146, "bars": 1948}, "vix_20_30": {"sharpe": 1.6, "ann_ret": 0.3176, "bars": 685}, "vix_ge_30": {"sharpe": 0.91, "ann_ret": 0.1061, "bars": 154}, "curve_inverted": {"sharpe": 0.63, "ann_ret": 0.121, "bars": 613}, "curve_normal": {"sharpe": 1.39, "ann_ret": 0.2043, "bars": 2174}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00165, "1": -0.00016, "2": -6e-05, "3": 0.00168, "4": 0.00052}, "month": {"1": 0.00102, "2": 0.00087, "3": -0.00044, "4": 0.00166, "5": 1e-05, "6": 0.00156, "7": 0.0011, "8": 0.00135, "9": -0.00099, "10": 5e-05, "11": 0.00189, "12": 0.00071}}`

## Trades (OOS)
`{"n_trades": 395, "trades_per_year": 36.3, "win_rate": 0.466, "avg_trade": 0.0272, "median_trade": -0.0128, "avg_win": 0.1426, "avg_loss": -0.0734, "profit_factor": 1.694, "payoff": 1.943, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.191, "max_consec_losses": 14, "avg_bars": 21.0, "avg_bars_win": 30.5, "avg_bars_loss": 12.7, "avg_mfe": 0.174, "avg_mae": -0.0621, "edge_ratio": 2.801, "exit_reasons": {"signal": 395}, "long_short": {"1": {"count": 395, "mean": 0.0272}}}`

## Robustness
- **delay**: `{"sharpe": 1.153, "sharpe_delayed_1bar": 1.139, "retained": 0.987}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 1.122, "neighbour_median": 1.1, "share_positive": 1.0, "stability": 0.981}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.13, "sharpe_median": 1.181}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.4301, "random_median_ann": 0.3775, "random_p95_ann": 0.4735, "trades_actual": 255, "p_value": 0.24}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.1163, "maxdd_p95": -0.1735, "final_p05": 25.6471, "final_median": 25.6471, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 0.7582, "terminal_median": 4.1824, "maxdd_p05": -0.4726, "probability_drawdown_below_50pct": 0.032, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1319, "mean": -0.0001, "hit": 0.401, "t": -0.09, "per_bar": -8e-05}, "2": {"n": 1319, "mean": 0.0029, "hit": 0.494, "t": 2.29, "per_bar": 0.00143}, "3": {"n": 1319, "mean": 0.0059, "hit": 0.54, "t": 3.68, "per_bar": 0.00196}, "5": {"n": 1319, "mean": 0.013, "hit": 0.562, "t": 6.45, "per_bar": 0.0026}, "10": {"n": 1319, "mean": 0.0245, "hit": 0.577, "t": 8.28, "per_bar": 0.00245}, "15": {"n": 1319, "mean": 0.0378, "hit": 0.599, "t": 10.49, "per_bar": 0.00252}, "20": {"n": 1319, "mean": 0.0455, "hit": 0.597, "t": 11.4, "per_bar": 0.00227}, "40": {"n": 1319, "mean": 0.0864, "hit": 0.633, "t": 14.9, "per_bar": 0.00216}, "60": {"n": 1317, "mean": 0.1219, "hit": 0.658, "t": 17.7, "per_bar": 0.00203}, "best_holding_bars": 60}`
![hold](charts/H017_volume_breakout_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1319, "mean": 0.0668, "hit": 0.6422, "per_bar": 0.002, "t": 15.7962}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 1319, "mean": 0.0594, "hit": 0.5974, "per_bar": 0.0022, "t": 14.464}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 1319, "mean": 0.0824, "hit": 0.6285, "per_bar": 0.0021, "t": 14.2156}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1319, "mean": 0.0467, "hit": 0.6732, "per_bar": 0.0017, "t": 13.971}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 1319, "mean": 0.0363, "hit": 0.7316, "per_bar": 0.0016, "t": 13.607}]`
![exit](charts/H017_volume_breakout_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.179, "cagr": 0.1893, "max_dd": -0.2352}, "vol_target_0.1": {"sharpe": 1.109, "cagr": 0.1329, "max_dd": -0.1916}, "vol_target_0.15": {"sharpe": 1.165, "cagr": 0.1925, "max_dd": -0.2662}, "vol_target_0.2": {"sharpe": 1.175, "cagr": 0.2429, "max_dd": -0.3506}, "dd_brake_0.1": {"sharpe": 1.24, "cagr": 0.1774, "max_dd": -0.2041}, "dd_brake_0.2": {"sharpe": 1.138, "cagr": 0.1792, "max_dd": -0.2679}, "equity_ma_42": {"sharpe": 1.364, "cagr": 0.1958, "max_dd": -0.1931}, "equity_ma_128": {"sharpe": 1.19, "cagr": 0.1763, "max_dd": -0.216}, "best_by_calmar": "equity_ma_42"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +19.8%, Sharpe 1.153, maks. düşüş -27.8%, MC P(≤−%50) 0.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -10.1% | -14.7% |
| lira_aug_2018 | +0.7% | -7.3% |
| covid_2020 | -7.2% | -5.3% |
| agbal_mar_2021 | -13.4% | -14.6% |
| lira_dec_2021 | +9.5% | -25.6% |
| earthquake_2023 | +5.0% | -2.4% |
| imamoglu_mar_2025 | -8.1% | -10.4% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/7 · 0.86 · -26% / (0.1, 0.2): 6/7 · 1.021 · -20% / (0.12, 0.25): 4/7 · 1.055 · -22% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.069 · -17% / 0.15: 6/7 · 1.159 · -22% / 0.25: 4/7 · 1.185 · -24% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/7 · 1.003 · -25% / 60: 6/7 · 0.913 · -28% / 90: 5/7 · 0.988 · -30% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/7 · 1.043 · -26% / 0.05: 2/7 · 1.151 · -25% / 0.07: 2/7 · 1.177 · -25% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.06 · -29% / 0.06: 3/7 · 1.164 · -25% / 0.08: 4/7 · 1.156 · -27% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.386 / OOS 1.093 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.503 / OOS 4.823 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.44 / OOS 0.94 — `volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.212 / OOS 3.568 — `volume_breakout|n=20,rv=2.0|f=none|x=signal_only|size=atr_risk0.005`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.771 / OOS -0.007 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.307 / OOS 1.781 — `volume_breakout|n=20,rv=1.5|f=none|x=signal_only|size=atr_risk0.005`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.25 / OOS 2.361 — `volume_breakout|n=20,rv=1.5|f=none|x=signal_only|size=atr_risk0.005`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.453 / OOS -1.163 — `volume_breakout|n=20,rv=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 1.961 / OOS -0.451 — `volume_breakout|n=50,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.789 / OOS 0.707 — `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 0.93 / OOS 0.606 — `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2026-07-16 00:00:00 → 2026-12-02 00:00:00: IS 1.199 / OOS -2.263 — `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 1.226
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 1.223
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 1.221
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 1.181
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 1.154
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 1.15
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only: Sharpe 1.147
- volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 1.14
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only: Sharpe 1.132
- volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 1.122

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "AKBNK.IS",
  "ARCLK.IS",
  "ASELS.IS",
  "BIMAS.IS",
  "EKGYO.IS",
  "EREGL.IS",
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
  "TUPRS.IS",
  "YKBNK.IS",
  "TTKOM.IS",
  "OYAKC.IS",
  "MGROS.IS"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).