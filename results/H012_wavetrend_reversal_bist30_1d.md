# H012 — wavetrend_reversal on bist30 [1d]  ❌ REJECT

- Kind: rule · Source: LazyBear WaveTrend (ATVS)
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-02 00:00:00 · 29 assets · 256.0 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 186 (failed: 0)
- Final variant: `wavetrend_reversal|n1=12,n2=21,lo=-40|f=trend_sma200|x=signal_only|size=atr_risk0.005`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -1.366 < 0.5
- OOS MaxDD -0.9308 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H012_wavetrend_reversal_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.89 | 10.89 |
| cagr | 0.0253 | 0.4302 |
| vol | 0.0374 | 0.2648 |
| sharpe | 0.687 | 1.484 |
| sharpe_excess_rf | 0.091 | None |
| sortino | 0.152 | 2.19 |
| max_dd | -0.0938 | -0.3222 |
| max_dd_bars | 709 | 371 |
| calmar | 0.27 | 1.335 |
| ulcer | 0.0152 | 0.0877 |
| var95 | -0.0018 | -0.0241 |
| cvar95 | -0.0048 | -0.0377 |
| omega | 1.299 | 1.302 |
| tail_ratio | 1.242 | 1.086 |
| skew | 2.901 | -0.045 |
| kurtosis | 46.909 | 8.863 |
| hit_rate | 0.238 | 0.537 |
| turnover_ann | 0.83 | None |

- **Gate Sharpe (USD, excess of US T-bill): -1.366**
- Deflated Sharpe: **0.92** · PBO: **0.809** · Reality Check p: **1.0**
- PSR 0.992 · Info ratio -1.469 · Beta 0.064 · Up/Down capture 0.058/0.056
- Sharpe with 2× costs: 0.643 · Walk-forward efficiency: 0.465
- Bootstrap: {'p_sharpe_pos': 0.99, 'cagr_p05': 0.0063, 'maxdd_p05': -0.1149, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 1.09, '2017': -1.19, '2018': -0.84, '2019': -0.59, '2020': 0.74, '2021': 1.55, '2022': 4.09, '2023': 1.5, '2024': 1.63, '2025': 0.79, '2026': -0.37}
- In USD: CAGR -0.2104 · Sharpe -1.24 · excess-rf Sharpe -1.366 · MaxDD -0.9308

![monthly](charts/H012_wavetrend_reversal_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.02, "ann_ret": 0.0371, "bars": 2075}, "bear": {"sharpe": -0.19, "ann_ret": -0.0077, "bars": 712}, "calm": {"sharpe": 0.5, "ann_ret": 0.0117, "bars": 1450}, "stressed": {"sharpe": 0.85, "ann_ret": 0.0409, "bars": 1337}, "vix_lt_20": {"sharpe": 0.67, "ann_ret": 0.0268, "bars": 1948}, "vix_20_30": {"sharpe": 0.58, "ann_ret": 0.0158, "bars": 685}, "vix_ge_30": {"sharpe": 1.33, "ann_ret": 0.0552, "bars": 154}, "curve_inverted": {"sharpe": 1.07, "ann_ret": 0.06, "bars": 613}, "curve_normal": {"sharpe": 0.53, "ann_ret": 0.016, "bars": 2174}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00022, "1": 2e-05, "2": -3e-05, "3": 0.00017, "4": 0.00013}, "month": {"1": 2e-05, "2": 0.00016, "3": 0.00012, "4": 0.00021, "5": 0.00025, "6": 0.00021, "7": 0.0001, "8": 0.00013, "9": -5e-05, "10": -0.00018, "11": 0.00023, "12": 3e-05}}`

## Trades (OOS)
`{"n_trades": 136, "trades_per_year": 12.5, "win_rate": 0.743, "avg_trade": 0.0751, "median_trade": 0.0562, "avg_win": 0.127, "avg_loss": -0.0747, "profit_factor": 4.907, "payoff": 1.7, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.591, "max_consec_losses": 4, "avg_bars": 28.8, "avg_bars_win": 24.7, "avg_bars_loss": 40.6, "avg_mfe": 0.1651, "avg_mae": -0.0812, "edge_ratio": 2.034, "exit_reasons": {"signal": 136}, "long_short": {"1": {"count": 136, "mean": 0.0751}}}`

## Robustness
- **delay**: `{"sharpe": 0.651, "sharpe_delayed_1bar": 0.654, "retained": 1.005}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 0.63, "neighbour_median": 0.691, "share_positive": 1.0, "stability": 1.097}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.652, "sharpe_median": 0.724}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.3155, "random_median_ann": 0.2326, "random_p95_ann": 0.3284, "trades_actual": 269, "p_value": 0.08}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0585, "maxdd_p95": -0.0891, "final_p05": 1.3684, "final_median": 1.3684, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 0.016, "terminal_median": 0.2599, "maxdd_p05": -0.126, "probability_drawdown_below_50pct": 0.0, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 522, "mean": -0.0022, "hit": 0.418, "t": -2.42, "per_bar": -0.00224}, "2": {"n": 522, "mean": -0.0004, "hit": 0.485, "t": -0.23, "per_bar": -0.00021}, "3": {"n": 522, "mean": 0.0032, "hit": 0.51, "t": 1.36, "per_bar": 0.00106}, "5": {"n": 521, "mean": 0.0063, "hit": 0.543, "t": 2.24, "per_bar": 0.00126}, "10": {"n": 521, "mean": 0.0122, "hit": 0.547, "t": 3.24, "per_bar": 0.00122}, "15": {"n": 521, "mean": 0.0238, "hit": 0.595, "t": 5.06, "per_bar": 0.00159}, "20": {"n": 520, "mean": 0.0321, "hit": 0.606, "t": 5.98, "per_bar": 0.00161}, "40": {"n": 516, "mean": 0.0753, "hit": 0.618, "t": 9.06, "per_bar": 0.00188}, "60": {"n": 515, "mean": 0.1285, "hit": 0.687, "t": 11.66, "per_bar": 0.00214}, "best_holding_bars": 60}`
![hold](charts/H012_wavetrend_reversal_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 522, "mean": 0.0705, "hit": 0.6054, "per_bar": 0.0018, "t": 8.5777}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 522, "mean": 0.0525, "hit": 0.6054, "per_bar": 0.0015, "t": 8.3629}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 522, "mean": 0.0389, "hit": 0.6264, "per_bar": 0.0012, "t": 7.5106}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 522, "mean": 0.0555, "hit": 0.5479, "per_bar": 0.0017, "t": 6.8259}, {"stop": 0.08, "target": NaN, "max_hold": 40, "n": 522, "mean": 0.0517, "hit": 0.4904, "per_bar": 0.0018, "t": 6.7693}]`
![exit](charts/H012_wavetrend_reversal_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.687, "cagr": 0.0253, "max_dd": -0.0938}, "vol_target_0.1": {"sharpe": 0.822, "cagr": 0.0422, "max_dd": -0.1159}, "vol_target_0.15": {"sharpe": 0.716, "cagr": 0.0436, "max_dd": -0.1539}, "vol_target_0.2": {"sharpe": 0.677, "cagr": 0.046, "max_dd": -0.18}, "dd_brake_0.1": {"sharpe": 0.687, "cagr": 0.0253, "max_dd": -0.0938}, "dd_brake_0.2": {"sharpe": 0.687, "cagr": 0.0253, "max_dd": -0.0938}, "equity_ma_42": {"sharpe": 0.615, "cagr": 0.0161, "max_dd": -0.061}, "equity_ma_128": {"sharpe": 0.665, "cagr": 0.0183, "max_dd": -0.0649}, "best_by_calmar": "vol_target_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +5.3%, Sharpe 0.651, maks. düşüş -32.0%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -0.7% | -4.2% |
| lira_aug_2018 | -2.3% | -4.9% |
| covid_2020 | -11.3% | -24.0% |
| agbal_mar_2021 | -8.7% | -8.7% |
| lira_dec_2021 | +0.6% | -0.2% |
| earthquake_2023 | +6.1% | -1.2% |
| imamoglu_mar_2025 | -1.0% | -0.9% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/7 · 0.758 · -12% / (0.1, 0.2): 4/7 · 0.711 · -16% / (0.12, 0.25): 4/7 · 0.678 · -19% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/7 · 0.527 · -28% / 0.15: 3/7 · 0.581 · -30% / 0.25: 1/7 · 0.601 · -31% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/7 · 0.149 · -25% / 60: 5/7 · -0.121 · -32% / 90: 5/7 · 0.137 · -29% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/7 · 0.647 · -33% / 0.05: 1/7 · 0.661 · -33% / 0.07: 0/7 · 0.651 · -32% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 0.508 · -33% / 0.06: 2/7 · 0.585 · -33% / 0.08: 3/7 · 0.67 · -31% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.616 / OOS -1.573 — `wavetrend_reversal|n1=9,n2=26,lo=-53|f=trend_sma200|x=signal_only|size=vol0.1`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 0.809 / OOS 2.381 — `wavetrend_reversal|n1=9,n2=18,lo=-60|f=volume_confirm|x=signal_only`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 1.471 / OOS 4.188 — `wavetrend_reversal|n1=9,n2=26,lo=-40|f=volume_confirm|x=signal_only|size=atr_risk0.005`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 1.74 / OOS 3.942 — `wavetrend_reversal|n1=12,n2=26,lo=-40|f=volume_confirm|x=signal_only`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 1.631 / OOS 2.129 — `wavetrend_reversal|n1=12,n2=26,lo=-40|f=volume_confirm|x=signal_only`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.253 / OOS -0.109 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=volume_confirm|x=signal_only|size=vol0.1`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.294 / OOS 2.761 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=volume_confirm|x=signal_only|size=vol0.1`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 3.078 / OOS 0.943 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=volume_confirm|x=signal_only|size=vol0.1`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.226 / OOS -0.009 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=trend_sma200|x=signal_only|size=vol0.1`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.86 / OOS 2.127 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=trend_sma200|x=signal_only|size=vol0.1`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.398 / OOS 0.784 — `wavetrend_reversal|n1=9,n2=26,lo=-40|f=volume_confirm|x=signal_only`
- 2026-07-16 00:00:00 → 2026-12-02 00:00:00: IS 1.493 / OOS -0.831 — `wavetrend_reversal|n1=12,n2=21,lo=-40|f=trend_sma200|x=signal_only|size=atr_risk0.005`

## Best variants (full sample, reference only)
- wavetrend_reversal|n1=12,n2=26,lo=-40|f=trend_sma200|x=signal_only: Sharpe 0.818
- wavetrend_reversal|n1=9,n2=26,lo=-40|f=trend_sma200|x=signal_only: Sharpe 0.813
- wavetrend_reversal|n1=9,n2=26,lo=-40|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.799
- wavetrend_reversal|n1=9,n2=26,lo=-40|f=volume_confirm|x=signal_only: Sharpe 0.791
- wavetrend_reversal|n1=12,n2=21,lo=-53|f=trend_sma200|x=signal_only: Sharpe 0.782
- wavetrend_reversal|n1=9,n2=26,lo=-40|f=trend_sma200|x=signal_only|size=vol0.1: Sharpe 0.765
- wavetrend_reversal|n1=9,n2=26,lo=-40|f=trend_sma200|x=signal_only|size=vol0.2: Sharpe 0.765
- wavetrend_reversal|n1=9,n2=26,lo=-53|f=trend_sma200|x=signal_only: Sharpe 0.76
- wavetrend_reversal|n1=12,n2=21,lo=-60|f=trend_sma200|x=signal_only: Sharpe 0.757
- wavetrend_reversal|n1=12,n2=18,lo=-60|f=trend_sma200|x=signal_only: Sharpe 0.757

## Current targets / signals
```json
{
 "positions": {
  "ASELS.IS": 0.0548,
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