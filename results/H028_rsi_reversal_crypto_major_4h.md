# H028 — rsi_reversal on crypto_major [4h]  ❌ REJECT

- Kind: rule · Source: Wilder (1978) RSI; Connors (2009)
- For system: `karma_perp_bot`
- Data: 2021-01-01 00:00:00 → 2026-12-02 04:00:00 · 10 assets · 2191.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 290 (failed: 0)
- Final variant: `rsi_reversal|n=7,lo=20,exit=60|f=htf_week_sma10|x=signal_only`

## Verdict reasons
- DSR 0.02 < 0.9 (luck not excluded after 290 trials)
- OOS Sharpe (excess of T-bill) 0.051 < 0.5
- bootstrap P(SR>0) 0.841 < 0.85
- only 25% of OOS years positive
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H028_rsi_reversal_crypto_major_4h_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 3.39 | 3.39 |
| cagr | 0.0443 | -0.0386 |
| vol | 0.0959 | 0.6385 |
| sharpe | 0.5 | 0.259 |
| sharpe_excess_rf | 0.051 | None |
| sortino | 0.075 | 0.356 |
| max_dd | -0.1432 | -0.7765 |
| max_dd_bars | 5756 | 4340 |
| calmar | 0.309 | -0.05 |
| ulcer | 0.051 | 0.4285 |
| var95 | -0.0008 | -0.0212 |
| cvar95 | -0.0042 | -0.0335 |
| omega | 1.099 | 1.017 |
| tail_ratio | 1.29 | 0.965 |
| skew | 1.539 | -0.546 |
| kurtosis | 120.657 | 9.278 |
| hit_rate | 0.076 | 0.512 |
| turnover_ann | 6.82 | None |

- **Gate Sharpe (excess of T-bill): 0.051**
- Deflated Sharpe: **0.02** · PBO: **0.225** · Reality Check p: **0.764**
- PSR 0.823 · Info ratio -0.179 · Beta -0.016 · Up/Down capture -0.02/-0.025
- Sharpe with 2× costs: 0.422 · Walk-forward efficiency: 0.343
- Bootstrap: {'p_sharpe_pos': 0.841, 'cagr_p05': -0.0239, 'maxdd_p05': -0.1885, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2023': -0.01, '2024': 0.0, '2025': -0.38, '2026': 1.41}

![monthly](charts/H028_rsi_reversal_crypto_major_4h_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.07, "ann_ret": -0.0046, "bars": 5505}, "bear": {"sharpe": 1.34, "ann_ret": 0.1991, "bars": 1915}, "calm": {"sharpe": 0.04, "ann_ret": 0.0044, "bars": 3395}, "stressed": {"sharpe": 1.26, "ann_ret": 0.0846, "bars": 4025}, "vix_lt_20": {"sharpe": 0.22, "ann_ret": 0.0218, "bars": 6088}, "vix_20_30": {"sharpe": 1.97, "ann_ret": 0.1816, "bars": 1188}, "vix_ge_30": {"sharpe": 3.05, "ann_ret": 0.0523, "bars": 144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -4e-05, "1": -1e-05, "2": 0.0001, "3": 3e-05, "4": 3e-05, "5": -1e-05, "6": 5e-05}, "month": {"1": 7e-05, "2": 6e-05, "3": 0.00017, "4": -0.0, "5": -1e-05, "6": 0.0, "7": 8e-05, "8": -0.00011, "9": 2e-05, "10": 1e-05, "11": 1e-05, "12": 2e-05}, "hour": {"0": 1e-05, "4": 3e-05, "8": 4e-05, "12": 2e-05, "16": 9e-05, "20": -6e-05}}`

## Trades (OOS)
`{"n_trades": 86, "trades_per_year": 25.4, "win_rate": 0.709, "avg_trade": 0.0065, "median_trade": 0.0114, "avg_win": 0.03, "avg_loss": -0.0511, "profit_factor": 1.435, "payoff": 0.588, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.215, "max_consec_losses": 4, "avg_bars": 19.3, "avg_bars_win": 17.8, "avg_bars_loss": 23.1, "avg_mfe": 0.0305, "avg_mae": -0.0545, "edge_ratio": 0.559, "exit_reasons": {"signal": 86}, "long_short": {"-1": {"count": 44, "mean": 0.0177}, "1": {"count": 42, "mean": -0.0053}}}`

## Robustness
- **delay**: `{"sharpe": -0.598, "sharpe_delayed_1bar": -0.512, "retained": null}`
- **neighbourhood**: `{"neighbours": 13, "best_sharpe": -0.598, "neighbour_median": -0.777, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.733, "sharpe_median": -0.633}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.9121, "random_median_ann": -1.0455, "random_p95_ann": -0.3293, "trades_actual": 1116, "p_value": 0.44}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.7869, "maxdd_p95": -0.8201, "final_p05": -0.7598, "final_median": -0.7598, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.1408, "terminal_median": 0.1102, "maxdd_p05": -0.2567, "probability_drawdown_below_50pct": 0.0, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 725, "mean": -0.0004, "hit": 0.524, "t": -0.49, "per_bar": -0.00036}, "2": {"n": 725, "mean": -0.0009, "hit": 0.521, "t": -0.75, "per_bar": -0.00047}, "3": {"n": 725, "mean": 0.0043, "hit": 0.563, "t": 3.02, "per_bar": 0.00144}, "5": {"n": 725, "mean": 0.0059, "hit": 0.577, "t": 3.11, "per_bar": 0.00117}, "10": {"n": 725, "mean": 0.0025, "hit": 0.528, "t": 1.08, "per_bar": 0.00025}, "15": {"n": 725, "mean": 0.0034, "hit": 0.513, "t": 1.22, "per_bar": 0.00023}, "20": {"n": 725, "mean": 0.0047, "hit": 0.527, "t": 1.41, "per_bar": 0.00023}, "40": {"n": 725, "mean": 0.0124, "hit": 0.495, "t": 2.87, "per_bar": 0.00031}, "60": {"n": 725, "mean": 0.0113, "hit": 0.469, "t": 2.02, "per_bar": 0.00019}, "best_holding_bars": 5}`
![hold](charts/H028_rsi_reversal_crypto_major_4h_hold.png)
- Event study short: `{"1": {"n": 1023, "mean": -0.0016, "hit": 0.489, "t": -2.24, "per_bar": -0.00163}, "2": {"n": 1023, "mean": -0.0034, "hit": 0.491, "t": -3.38, "per_bar": -0.00168}, "3": {"n": 1023, "mean": -0.0032, "hit": 0.51, "t": -2.7, "per_bar": -0.00105}, "5": {"n": 1023, "mean": -0.0021, "hit": 0.522, "t": -1.3, "per_bar": -0.00042}, "10": {"n": 1022, "mean": -0.0076, "hit": 0.493, "t": -3.24, "per_bar": -0.00076}, "15": {"n": 1022, "mean": -0.0101, "hit": 0.53, "t": -3.2, "per_bar": -0.00068}, "20": {"n": 1022, "mean": -0.0148, "hit": 0.509, "t": -3.94, "per_bar": -0.00074}, "40": {"n": 1021, "mean": -0.0256, "hit": 0.517, "t": -4.31, "per_bar": -0.00064}, "60": {"n": 1015, "mean": -0.036, "hit": 0.519, "t": -5.02, "per_bar": -0.0006}, "best_holding_bars": 5}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.1, "max_hold": 40, "n": 725, "mean": 0.0085, "hit": 0.5324, "per_bar": 0.0003, "t": 2.6936}, {"stop": NaN, "target": 0.03, "max_hold": 40, "n": 725, "mean": 0.0046, "hit": 0.7655, "per_bar": 0.0003, "t": 2.4943}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 725, "mean": 0.0102, "hit": 0.4772, "per_bar": 0.0003, "t": 2.3651}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 725, "mean": 0.0084, "hit": 0.4952, "per_bar": 0.0002, "t": 2.3583}, {"stop": NaN, "target": 0.1, "max_hold": 20, "n": 725, "mean": 0.0059, "hit": 0.5448, "per_bar": 0.0003, "t": 2.2305}]`
![exit](charts/H028_rsi_reversal_crypto_major_4h_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.5, "cagr": 0.0443, "max_dd": -0.1432}, "vol_target_0.1": {"sharpe": -0.092, "cagr": -0.0134, "max_dd": -0.1995}, "vol_target_0.15": {"sharpe": 0.003, "cagr": -0.007, "max_dd": -0.2319}, "vol_target_0.2": {"sharpe": 0.173, "cagr": 0.0145, "max_dd": -0.2343}, "dd_brake_0.1": {"sharpe": 0.335, "cagr": 0.0253, "max_dd": -0.1556}, "dd_brake_0.2": {"sharpe": 0.5, "cagr": 0.0443, "max_dd": -0.1432}, "equity_ma_365": {"sharpe": 0.499, "cagr": 0.0275, "max_dd": -0.1079}, "equity_ma_1095": {"sharpe": 1.006, "cagr": 0.0537, "max_dd": -0.0417}, "best_by_calmar": "equity_ma_1095"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -17.0%, Sharpe -0.598, maks. düşüş -80.6%, MC P(≤−%50) 6.9%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| may_2021 | -11.1% | -35.7% |
| luna_2022 | +4.9% | -4.2% |
| ftx_2022 | -6.3% | -12.3% |
| aug_2024 | -3.2% | -11.4% |
| oct_2025 | +0.1% | -5.1% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ✅ geçti | (0.08, 0.16): 5/5 · -0.446 · -13% / (0.1, 0.2): 5/5 · -0.49 · -16% / (0.12, 0.25): 5/5 · -0.592 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 3/5 · -0.566 · -74% / 0.35: 2/5 · -0.564 · -76% / 0.5: 2/5 · -0.631 · -80% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/5 · -1.414 · -67% / 60: 4/5 · -1.315 · -59% / 90: 4/5 · -0.997 · -49% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 2/5 · -0.722 · -81% / 0.05: 1/5 · -0.75 · -82% / 0.07: 2/5 · -0.712 · -82% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 2/5 · -0.986 · -85% / 0.1: 3/5 · -0.816 · -84% / 0.15: 0/5 · -0.626 · -81% |

## Walk-forward windows
- 2024-01-13 00:00:00 → 2024-04-13 00:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only|size=atr_risk0.005`
- 2024-04-13 04:00:00 → 2024-07-13 04:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only|size=atr_risk0.005`
- 2024-07-13 08:00:00 → 2024-10-12 08:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2024-10-12 12:00:00 → 2025-01-11 12:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2025-01-11 16:00:00 → 2025-04-12 16:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2025-04-12 20:00:00 → 2025-07-12 20:00:00: IS 1.465 / OOS -0.461 — `rsi_reversal|n=9,lo=10,exit=50|f=htf_week_sma10|x=signal_only`
- 2025-07-13 00:00:00 → 2025-10-12 00:00:00: IS 2.097 / OOS -0.217 — `rsi_reversal|n=28,lo=25,exit=60|f=htf_week_sma10|x=signal_only`
- 2025-10-12 04:00:00 → 2026-01-11 04:00:00: IS 1.686 / OOS -0.634 — `rsi_reversal|n=28,lo=30,exit=60|f=htf_week_sma10|x=signal_only|size=atr_risk0.02`
- 2026-01-11 08:00:00 → 2026-04-12 08:00:00: IS 1.704 / OOS 3.363 — `rsi_reversal|n=28,lo=30,exit=60|f=htf_week_sma10|x=signal_only|size=atr_risk0.02`
- 2026-04-12 12:00:00 → 2026-07-12 12:00:00: IS 1.545 / OOS 1.075 — `rsi_reversal|n=28,lo=30,exit=60|f=htf_week_sma10|x=signal_only|size=atr_risk0.02`
- 2026-07-12 16:00:00 → 2026-10-11 16:00:00: IS 1.526 / OOS -1.779 — `rsi_reversal|n=9,lo=10,exit=50|f=htf_week_sma10|x=signal_only`
- 2026-10-11 20:00:00 → 2026-12-02 04:00:00: IS 1.199 / OOS 3.417 — `rsi_reversal|n=7,lo=20,exit=60|f=htf_week_sma10|x=signal_only`

## Best variants (full sample, reference only)
- rsi_reversal|n=7,lo=20,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.307
- rsi_reversal|n=28,lo=10,exit=60|f=htf_week_sma10|x=signal_only: Sharpe -0.325
- rsi_reversal|n=5,lo=10,exit=50|f=none|x=signal_only: Sharpe -0.34
- rsi_reversal|n=28,lo=10,exit=60|f=none|x=signal_only: Sharpe -0.351
- rsi_reversal|n=28,lo=25,exit=70|f=none|x=signal_only|size=vol0.2: Sharpe -0.399
- rsi_reversal|n=28,lo=25,exit=70|f=none|x=signal_only|size=vol0.1: Sharpe -0.399
- rsi_reversal|n=7,lo=25,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.404
- rsi_reversal|n=9,lo=25,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.406
- rsi_reversal|n=5,lo=20,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.408
- rsi_reversal|n=5,lo=10,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.416

## Current targets / signals
```json
{
 "positions": {
  "DOGE/USDT": -0.1
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "BNB/USDT",
  "DOGE/USDT"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).