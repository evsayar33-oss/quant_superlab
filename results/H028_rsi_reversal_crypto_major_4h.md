# H028 — rsi_reversal on crypto_major [4h]  ❌ REJECT

- Kind: rule · Source: Wilder (1978) RSI; Connors (2009)
- For system: `karma_perp_bot`
- Data: 2021-01-01 00:00:00 → 2026-12-19 04:00:00 · 10 assets · 2191.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 290 (failed: 0)
- Final variant: `rsi_reversal|n=7,lo=20,exit=60|f=htf_week_sma10|x=signal_only`

## Verdict reasons
- DSR 0.00015232534379401352 < 0.9 (luck not excluded after 290 trials)
- OOS Sharpe (excess of T-bill) 0.03672149015847009 < 0.5
- only 25% of OOS years positive
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H028_rsi_reversal_crypto_major_4h_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 3.43 | 3.43 |
| cagr | 0.0429 | -0.0777 |
| vol | 0.0952 | 0.6422 |
| sharpe | 0.489 | 0.19720891097398158 |
| sharpe_excess_rf | 0.037 | None |
| sortino | 0.054 | 0.27 |
| max_dd | -0.1424 | -0.8197 |
| max_dd_bars | 5756 | 4442 |
| calmar | 0.301 | -0.095 |
| ulcer | 0.0499 | 0.436 |
| var95 | -0.0008 | -0.0214 |
| cvar95 | -0.0042 | -0.0338 |
| omega | 1.098 | 1.013 |
| tail_ratio | 1.256 | 0.96 |
| skew | 1.565 | -0.566 |
| kurtosis | 122.64 | 9.179 |
| hit_rate | 0.075 | 0.511 |
| turnover_ann | 6.73 | None |

- **Gate Sharpe (excess of T-bill): 0.03672149015847009**
- Deflated Sharpe: **0.00015232534379401352** · PBO: **0.2544861337683524** · Reality Check p: **0.7105788423153693**
- PSR 0.819 · Info ratio -0.122 · Beta -0.016 · Up/Down capture -0.019/-0.024
- Sharpe with 2× costs: 0.4114053837033181 · Walk-forward efficiency: 0.336
- Bootstrap: {'p_sharpe_pos': 0.861, 'cagr_p05': -0.0233, 'maxdd_p05': -0.1874, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2023': 0.0, '2024': 0.0, '2025': -0.38, '2026': 1.35}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H028_rsi_reversal_crypto_major_4h_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.07, "ann_ret": -0.005, "bars": 5505}, "bear": {"sharpe": 1.3, "ann_ret": 0.1873, "bars": 2017}, "calm": {"sharpe": 0.03, "ann_ret": 0.0039, "bars": 3395}, "stressed": {"sharpe": 1.23, "ann_ret": 0.0816, "bars": 4127}, "vix_lt_20": {"sharpe": 0.22, "ann_ret": 0.0217, "bars": 6106}, "vix_20_30": {"sharpe": 1.86, "ann_ret": 0.1653, "bars": 1272}, "vix_ge_30": {"sharpe": 3.03, "ann_ret": 0.051, "bars": 144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -4e-05, "1": -1e-05, "2": 0.0001, "3": 3e-05, "4": 3e-05, "5": -1e-05, "6": 6e-05}, "month": {"1": 7e-05, "2": 6e-05, "3": 0.00017, "4": -0.0, "5": -1e-05, "6": 0.0, "7": 8e-05, "8": -0.00011, "9": 2e-05, "10": 0.0, "11": 1e-05, "12": 2e-05}, "hour": {"0": 1e-05, "4": 3e-05, "8": 4e-05, "12": 2e-05, "16": 9e-05, "20": -5e-05}}`

## Trades (OOS)
`{"n_trades": 86, "trades_per_year": 25.1, "win_rate": 0.698, "avg_trade": 0.0066, "median_trade": 0.0104, "avg_win": 0.0305, "avg_loss": -0.0485, "profit_factor": 1.45, "payoff": 0.628, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.216, "max_consec_losses": 4, "avg_bars": 19.4, "avg_bars_win": 17.9, "avg_bars_loss": 22.8, "avg_mfe": 0.0306, "avg_mae": -0.0541, "edge_ratio": 0.566, "exit_reasons": {"signal": 86}, "long_short": {"-1": {"count": 44, "mean": 0.018}, "1": {"count": 42, "mean": -0.0053}}}`

## Robustness
- **delay**: `{"sharpe": -0.596, "sharpe_delayed_1bar": -0.505, "retained": null}`
- **neighbourhood**: `{"neighbours": 13, "best_sharpe": -0.596, "neighbour_median": -0.773, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.768, "sharpe_median": -0.62}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.9124, "random_median_ann": -1.26, "random_p95_ann": -0.5405, "trades_actual": 1118, "p_value": 0.28}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.7863, "maxdd_p95": -0.8198, "final_p05": -0.7587, "final_median": -0.7587, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.1634, "terminal_median": 0.1085, "maxdd_p05": -0.2615, "probability_drawdown_below_50pct": 0.0, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2023-07-14 16:00:00", "to": "2024-05-23 00:00:00", "n": 1881, "block_return": -0.0025679746853182186, "remaining_return": 0.15807578439190567}, {"from": "2024-05-23 04:00:00", "to": "2025-04-01 12:00:00", "n": 1881, "block_return": 0.0, "remaining_return": 0.15510187509390722}, {"from": "2025-04-01 16:00:00", "to": "2026-02-08 20:00:00", "n": 1880, "block_return": 0.0004508914042214358, "remaining_return": 0.15458128431733362}, {"from": "2026-02-09 00:00:00", "to": "2026-12-19 04:00:00", "n": 1880, "block_return": 0.15755385330952498, "remaining_return": -0.0021182411588086284}], "positive_remaining": 3, "worst_remaining_return": -0.0021182411588086284, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 727, "mean": -0.0004, "hit": 0.525, "t": -0.52, "per_bar": -0.00039}, "2": {"n": 727, "mean": -0.0009, "hit": 0.52, "t": -0.77, "per_bar": -0.00047}, "3": {"n": 727, "mean": 0.0043, "hit": 0.561, "t": 3.05, "per_bar": 0.00145}, "5": {"n": 727, "mean": 0.0058, "hit": 0.576, "t": 3.07, "per_bar": 0.00115}, "10": {"n": 727, "mean": 0.0021, "hit": 0.527, "t": 0.94, "per_bar": 0.00021}, "15": {"n": 727, "mean": 0.0033, "hit": 0.513, "t": 1.18, "per_bar": 0.00022}, "20": {"n": 727, "mean": 0.0044, "hit": 0.523, "t": 1.32, "per_bar": 0.00022}, "40": {"n": 727, "mean": 0.0119, "hit": 0.492, "t": 2.77, "per_bar": 0.0003}, "60": {"n": 727, "mean": 0.011, "hit": 0.468, "t": 1.96, "per_bar": 0.00018}, "best_holding_bars": 5}`
![hold](charts/H028_rsi_reversal_crypto_major_4h_hold.png)
- Event study short: `{"1": {"n": 1026, "mean": -0.0015, "hit": 0.486, "t": -2.06, "per_bar": -0.00148}, "2": {"n": 1026, "mean": -0.0032, "hit": 0.49, "t": -3.23, "per_bar": -0.0016}, "3": {"n": 1026, "mean": -0.0028, "hit": 0.514, "t": -2.43, "per_bar": -0.00094}, "5": {"n": 1026, "mean": -0.0019, "hit": 0.524, "t": -1.15, "per_bar": -0.00037}, "10": {"n": 1025, "mean": -0.0074, "hit": 0.494, "t": -3.17, "per_bar": -0.00074}, "15": {"n": 1025, "mean": -0.01, "hit": 0.531, "t": -3.15, "per_bar": -0.00066}, "20": {"n": 1025, "mean": -0.0144, "hit": 0.512, "t": -3.86, "per_bar": -0.00072}, "40": {"n": 1025, "mean": -0.0245, "hit": 0.518, "t": -4.19, "per_bar": -0.00061}, "60": {"n": 1025, "mean": -0.0342, "hit": 0.524, "t": -4.76, "per_bar": -0.00057}, "best_holding_bars": 5}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.1, "max_hold": 40, "n": 727, "mean": 0.0079, "hit": 0.5296, "per_bar": 0.0002, "t": 2.5031}, {"stop": NaN, "target": 0.03, "max_hold": 40, "n": 727, "mean": 0.0045, "hit": 0.7648, "per_bar": 0.0003, "t": 2.456}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 727, "mean": 0.0097, "hit": 0.4759, "per_bar": 0.0002, "t": 2.2599}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 727, "mean": 0.0077, "hit": 0.4924, "per_bar": 0.0002, "t": 2.1729}, {"stop": NaN, "target": 0.1, "max_hold": 20, "n": 727, "mean": 0.0056, "hit": 0.5406, "per_bar": 0.0003, "t": 2.1216}]`
![exit](charts/H028_rsi_reversal_crypto_major_4h_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.489, "cagr": 0.0429, "max_dd": -0.1424}, "vol_target_0.1": {"sharpe": -0.099, "cagr": -0.014, "max_dd": -0.1985}, "vol_target_0.15": {"sharpe": -0.009, "cagr": -0.0084, "max_dd": -0.2311}, "vol_target_0.2": {"sharpe": 0.159, "cagr": 0.0125, "max_dd": -0.2337}, "dd_brake_0.1": {"sharpe": 0.327, "cagr": 0.0245, "max_dd": -0.1553}, "dd_brake_0.2": {"sharpe": 0.489, "cagr": 0.0429, "max_dd": -0.1424}, "equity_ma_365": {"sharpe": 0.478, "cagr": 0.0262, "max_dd": -0.1078}, "equity_ma_1095": {"sharpe": 0.989, "cagr": 0.0525, "max_dd": -0.0417}, "best_by_calmar": "equity_ma_1095"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -16.9%, Sharpe -0.596, maks. düşüş -80.6%, MC P(≤−%50) 6.1%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| may_2021 | -11.1% | -35.7% |
| luna_2022 | +4.9% | -4.2% |
| ftx_2022 | -6.3% | -12.3% |
| aug_2024 | -3.2% | -11.4% |
| oct_2025 | +0.1% | -5.1% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ✅ geçti | (0.08, 0.16): 5/5 · -0.445 · -13% / (0.1, 0.2): 5/5 · -0.489 · -16% / (0.12, 0.25): 5/5 · -0.59 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 3/5 · -0.566 · -74% / 0.35: 2/5 · -0.562 · -76% / 0.5: 2/5 · -0.629 · -80% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/5 · -1.524 · -69% / 60: 4/5 · -1.312 · -58% / 90: 4/5 · -1.156 · -54% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 2/5 · -0.72 · -81% / 0.05: 1/5 · -0.747 · -82% / 0.07: 2/5 · -0.71 · -82% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 2/5 · -0.97 · -85% / 0.1: 3/5 · -0.808 · -83% / 0.15: 0/5 · -0.624 · -81% |

## Walk-forward windows
- 2024-01-13 00:00:00 → 2024-04-13 00:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only`
- 2024-04-13 04:00:00 → 2024-07-13 04:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only`
- 2024-07-13 08:00:00 → 2024-10-12 08:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only|size=atr_risk0.005`
- 2024-10-12 12:00:00 → 2025-01-11 12:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only|size=vol0.1`
- 2025-01-11 16:00:00 → 2025-04-12 16:00:00: IS 1.366 / OOS 0.0 — `rsi_reversal|n=28,lo=10,exit=70|f=htf_week_sma10|x=signal_only`
- 2025-04-12 20:00:00 → 2025-07-12 20:00:00: IS 1.465 / OOS -0.461 — `rsi_reversal|n=9,lo=10,exit=50|f=htf_week_sma10|x=signal_only`
- 2025-07-13 00:00:00 → 2025-10-12 00:00:00: IS 2.097 / OOS -0.217 — `rsi_reversal|n=28,lo=25,exit=60|f=htf_week_sma10|x=signal_only`
- 2025-10-12 04:00:00 → 2026-01-11 04:00:00: IS 1.679 / OOS -0.634 — `rsi_reversal|n=28,lo=30,exit=60|f=htf_week_sma10|x=signal_only|size=atr_risk0.02`
- 2026-01-11 08:00:00 → 2026-04-12 08:00:00: IS 1.697 / OOS 3.363 — `rsi_reversal|n=28,lo=30,exit=60|f=htf_week_sma10|x=signal_only|size=atr_risk0.02`
- 2026-04-12 12:00:00 → 2026-07-12 12:00:00: IS 1.537 / OOS 1.075 — `rsi_reversal|n=28,lo=30,exit=60|f=htf_week_sma10|x=signal_only|size=atr_risk0.02`
- 2026-07-12 16:00:00 → 2026-10-11 16:00:00: IS 1.526 / OOS -1.786 — `rsi_reversal|n=9,lo=10,exit=50|f=htf_week_sma10|x=signal_only`
- 2026-10-11 20:00:00 → 2026-12-19 04:00:00: IS 1.21 / OOS 2.744 — `rsi_reversal|n=7,lo=20,exit=60|f=htf_week_sma10|x=signal_only`

## Best variants (full sample, reference only)
- rsi_reversal|n=7,lo=20,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.304
- rsi_reversal|n=28,lo=10,exit=60|f=htf_week_sma10|x=signal_only: Sharpe -0.324
- rsi_reversal|n=28,lo=10,exit=60|f=none|x=signal_only: Sharpe -0.35
- rsi_reversal|n=28,lo=25,exit=70|f=none|x=signal_only|size=vol0.1: Sharpe -0.392
- rsi_reversal|n=28,lo=25,exit=70|f=none|x=signal_only|size=vol0.2: Sharpe -0.392
- rsi_reversal|n=9,lo=20,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.402
- rsi_reversal|n=5,lo=10,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.405
- rsi_reversal|n=9,lo=25,exit=50|f=htf_week_sma10|x=signal_only: Sharpe -0.414
- rsi_reversal|n=5,lo=10,exit=50|f=none|x=signal_only: Sharpe -0.419
- rsi_reversal|n=28,lo=10,exit=50|f=none|x=signal_only: Sharpe -0.419

## Current targets / signals
```json
{
 "positions": {
  "AVAX/USDT": -0.1
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "BTC/USDT",
  "ETH/USDT",
  "SOL/USDT",
  "BNB/USDT",
  "XRP/USDT",
  "ADA/USDT",
  "DOGE/USDT",
  "AVAX/USDT",
  "LINK/USDT",
  "DOT/USDT"
 ],
 "entry_short_next_open": [
  "LINK/USDT"
 ]
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).