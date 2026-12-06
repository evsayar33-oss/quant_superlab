# H017 — volume_breakout on bist30 [1d]  ❌ REJECT

- Kind: rule · Source: Price breakout on volume surge
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-04 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 57 (failed: 0)
- Final variant: `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.379 < 0.5
- OOS MaxDD -0.7594 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H017_volume_breakout_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.1873 | 0.4261 |
| vol | 0.155 | 0.2648 |
| sharpe | 1.186 | 1.474 |
| sharpe_excess_rf | 1.042 | None |
| sortino | 1.489 | 2.173 |
| max_dd | -0.2352 | -0.3222 |
| max_dd_bars | 663 | 371 |
| calmar | 0.796 | 1.322 |
| ulcer | 0.1087 | 0.0879 |
| var95 | -0.0121 | -0.0241 |
| cvar95 | -0.0234 | -0.0377 |
| omega | 1.334 | 1.3 |
| tail_ratio | 1.266 | 1.086 |
| skew | -1.018 | -0.044 |
| kurtosis | 16.943 | 8.854 |
| hit_rate | 0.431 | 0.537 |
| turnover_ann | 7.99 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.379**
- Deflated Sharpe: **0.998** · PBO: **0.536** · Reality Check p: **0.998**
- PSR 1.0 · Info ratio -0.941 · Beta 0.329 · Up/Down capture 0.354/0.319
- Sharpe with 2× costs: 1.082 · Walk-forward efficiency: 0.713
- Bootstrap: {'p_sharpe_pos': 0.999, 'cagr_p05': 0.0734, 'maxdd_p05': -0.416, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': -0.07, '2017': 3.0, '2018': -0.73, '2019': 0.32, '2020': 1.88, '2021': 1.79, '2022': 3.47, '2023': 0.1, '2024': 0.9, '2025': -0.07, '2026': -0.32}
- In USD: CAGR -0.0857 · Sharpe -0.28 · excess-rf Sharpe -0.379 · MaxDD -0.7594

![monthly](charts/H017_volume_breakout_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.68, "ann_ret": 0.2824, "bars": 2075}, "bear": {"sharpe": -0.98, "ann_ret": -0.1026, "bars": 714}, "calm": {"sharpe": 2.22, "ann_ret": 0.3248, "bars": 1452}, "stressed": {"sharpe": 0.19, "ann_ret": 0.0308, "bars": 1337}, "vix_lt_20": {"sharpe": 1.06, "ann_ret": 0.1531, "bars": 1949}, "vix_20_30": {"sharpe": 1.53, "ann_ret": 0.2898, "bars": 686}, "vix_ge_30": {"sharpe": 0.94, "ann_ret": 0.1017, "bars": 154}, "curve_inverted": {"sharpe": 0.74, "ann_ret": 0.1475, "bars": 613}, "curve_normal": {"sharpe": 1.39, "ann_ret": 0.1941, "bars": 2176}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00158, "1": -0.00011, "2": -0.0001, "3": 0.0016, "4": 0.00061}, "month": {"1": 0.00077, "2": 0.00069, "3": -0.00014, "4": 0.00177, "5": 0.00013, "6": 0.00151, "7": 0.0011, "8": 0.00135, "9": -0.001, "10": 4e-05, "11": 0.00192, "12": 0.00054}}`

## Trades (OOS)
`{"n_trades": 368, "trades_per_year": 33.8, "win_rate": 0.44, "avg_trade": 0.0222, "median_trade": -0.0189, "avg_win": 0.1435, "avg_loss": -0.0733, "profit_factor": 1.541, "payoff": 1.959, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.155, "max_consec_losses": 14, "avg_bars": 20.7, "avg_bars_win": 30.5, "avg_bars_loss": 12.9, "avg_mfe": 0.1735, "avg_mae": -0.0637, "edge_ratio": 2.724, "exit_reasons": {"signal": 368}, "long_short": {"1": {"count": 368, "mean": 0.0222}}}`

## Robustness
- **delay**: `{"sharpe": 1.159, "sharpe_delayed_1bar": 1.151, "retained": 0.994}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 1.127, "neighbour_median": 1.101, "share_positive": 1.0, "stability": 0.976}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.149, "sharpe_median": 1.207}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.4323, "random_median_ann": 0.3679, "random_p95_ann": 0.4842, "trades_actual": 257, "p_value": 0.2}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.1166, "maxdd_p95": -0.1742, "final_p05": 26.4712, "final_median": 26.4712, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 0.9097, "terminal_median": 4.1415, "maxdd_p05": -0.4394, "probability_drawdown_below_50pct": 0.01, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1320, "mean": -0.0001, "hit": 0.402, "t": -0.15, "per_bar": -0.00013}, "2": {"n": 1320, "mean": 0.0026, "hit": 0.489, "t": 2.11, "per_bar": 0.00132}, "3": {"n": 1320, "mean": 0.0057, "hit": 0.536, "t": 3.59, "per_bar": 0.0019}, "5": {"n": 1320, "mean": 0.0129, "hit": 0.554, "t": 6.41, "per_bar": 0.00258}, "10": {"n": 1320, "mean": 0.0244, "hit": 0.579, "t": 8.27, "per_bar": 0.00244}, "15": {"n": 1320, "mean": 0.0378, "hit": 0.598, "t": 10.48, "per_bar": 0.00252}, "20": {"n": 1320, "mean": 0.0455, "hit": 0.598, "t": 11.41, "per_bar": 0.00228}, "40": {"n": 1320, "mean": 0.0858, "hit": 0.63, "t": 14.78, "per_bar": 0.00215}, "60": {"n": 1320, "mean": 0.1207, "hit": 0.655, "t": 17.49, "per_bar": 0.00201}, "best_holding_bars": 60}`
![hold](charts/H017_volume_breakout_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1320, "mean": 0.0663, "hit": 0.6394, "per_bar": 0.002, "t": 15.6488}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 1320, "mean": 0.059, "hit": 0.5947, "per_bar": 0.0021, "t": 14.3483}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 1320, "mean": 0.0818, "hit": 0.625, "per_bar": 0.002, "t": 14.0953}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1320, "mean": 0.0461, "hit": 0.6705, "per_bar": 0.0016, "t": 13.7786}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 1320, "mean": 0.0357, "hit": 0.7288, "per_bar": 0.0016, "t": 13.3369}]`
![exit](charts/H017_volume_breakout_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.186, "cagr": 0.1873, "max_dd": -0.2352}, "vol_target_0.1": {"sharpe": 1.115, "cagr": 0.134, "max_dd": -0.1919}, "vol_target_0.15": {"sharpe": 1.177, "cagr": 0.194, "max_dd": -0.2472}, "vol_target_0.2": {"sharpe": 1.181, "cagr": 0.241, "max_dd": -0.3276}, "dd_brake_0.1": {"sharpe": 1.251, "cagr": 0.1765, "max_dd": -0.2041}, "dd_brake_0.2": {"sharpe": 1.146, "cagr": 0.1773, "max_dd": -0.2679}, "equity_ma_42": {"sharpe": 1.319, "cagr": 0.1857, "max_dd": -0.1931}, "equity_ma_128": {"sharpe": 1.189, "cagr": 0.173, "max_dd": -0.216}, "best_by_calmar": "equity_ma_42"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +20.1%, Sharpe 1.159, maks. düşüş -27.8%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -10.1% | -14.7% |
| lira_aug_2018 | +0.7% | -7.3% |
| covid_2020 | -7.8% | -6.2% |
| agbal_mar_2021 | -13.4% | -14.6% |
| lira_dec_2021 | +9.5% | -25.6% |
| earthquake_2023 | +5.0% | -2.4% |
| imamoglu_mar_2025 | -8.1% | -10.4% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 6/7 · 0.862 · -25% / (0.1, 0.2): 5/7 · 0.988 · -24% / (0.12, 0.25): 4/7 · 1.075 · -22% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 7/7 · 1.082 · -17% / 0.15: 6/7 · 1.173 · -22% / 0.25: 4/7 · 1.19 · -24% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/7 · 1.036 · -25% / 60: 6/7 · 0.962 · -28% / 90: 5/7 · 1.025 · -29% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/7 · 1.045 · -26% / 0.05: 2/7 · 1.156 · -27% / 0.07: 2/7 · 1.182 · -27% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 4/7 · 1.07 · -30% / 0.06: 3/7 · 1.17 · -27% / 0.08: 4/7 · 1.162 · -27% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.377 / OOS 0.995 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.491 / OOS 4.809 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.429 / OOS 0.94 — `volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.206 / OOS 3.568 — `volume_breakout|n=20,rv=2.0|f=none|x=signal_only|size=atr_risk0.005`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.762 / OOS -0.007 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.291 / OOS 1.781 — `volume_breakout|n=20,rv=1.5|f=none|x=signal_only|size=atr_risk0.005`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.245 / OOS 2.503 — `volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.454 / OOS -1.156 — `volume_breakout|n=20,rv=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 1.961 / OOS -0.451 — `volume_breakout|n=50,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.793 / OOS 0.707 — `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 0.931 / OOS 0.606 — `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2026-07-16 00:00:00 → 2026-12-04 00:00:00: IS 1.199 / OOS -2.241 — `volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 1.248
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 1.225
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 1.222
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 1.18
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 1.18
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 1.165
- volume_breakout|n=20,rv=1.5|f=trend_sma200|x=signal_only: Sharpe 1.155
- volume_breakout|n=20,rv=2.0|f=trend_sma200|x=signal_only: Sharpe 1.132
- volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 1.129
- volume_breakout|n=50,rv=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 1.127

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