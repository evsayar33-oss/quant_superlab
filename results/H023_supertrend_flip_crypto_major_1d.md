# H023 — supertrend_flip on crypto_major [1d]  ❌ REJECT

- Kind: rule · Source: Supertrend (ATR bands)
- For system: `karma_perp_bot`
- Data: 2020-01-01 00:00:00 → 2026-12-18 00:00:00 · 10 assets · 365.4 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 25 (failed: 0)
- Final variant: `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.005`

## Verdict reasons
- OOS too short (2.93y < 3.0y)
- DSR 0.3096139201313641 < 0.9 (luck not excluded after 25 trials)
- OOS Sharpe (excess of T-bill) 0.32024494957820687 < 0.5
- bootstrap P(SR>0) 0.79 < 0.85
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H023_supertrend_flip_crypto_major_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 2.93 | 2.93 |
| cagr | 0.094 | -0.2306 |
| vol | 0.241 | 0.6531 |
| sharpe | 0.493 | -0.07352597812650116 |
| sharpe_excess_rf | 0.32 | None |
| sortino | 0.473 | -0.103 |
| max_dd | -0.3305 | -0.8124 |
| max_dd_bars | 740 | 740 |
| calmar | 0.284 | -0.284 |
| ulcer | 0.203 | 0.4655 |
| var95 | -0.0176 | -0.0523 |
| cvar95 | -0.0289 | -0.0793 |
| omega | 1.083 | 0.989 |
| tail_ratio | 1.126 | 1.017 |
| skew | 0.351 | -0.038 |
| kurtosis | 7.015 | 3.88 |
| hit_rate | 0.508 | 0.496 |
| turnover_ann | 14.54 | None |

- **Gate Sharpe (excess of T-bill): 0.32024494957820687**
- Deflated Sharpe: **0.3096139201313641** · PBO: **0.20337139749864055** · Reality Check p: **0.7465069860279441**
- PSR 0.802 · Info ratio 0.232 · Beta -0.04 · Up/Down capture -0.006/-0.033
- Sharpe with 2× costs: 0.4266655875656217 · Walk-forward efficiency: 0.499
- Bootstrap: {'p_sharpe_pos': 0.79, 'cagr_p05': -0.1337, 'maxdd_p05': -0.5044, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2024': 1.36, '2025': -1.22, '2026': 1.09}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **ABOVE_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H023_supertrend_flip_crypto_major_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.03, "ann_ret": 0.0077, "bars": 738}, "bear": {"sharpe": 1.41, "ann_ret": 0.3642, "bars": 334}, "calm": {"sharpe": -0.2, "ann_ret": -0.0395, "bars": 521}, "stressed": {"sharpe": 0.96, "ann_ret": 0.2685, "bars": 551}, "vix_lt_20": {"sharpe": 0.53, "ann_ret": 0.1211, "bars": 846}, "vix_20_30": {"sharpe": 0.09, "ann_ret": 0.0253, "bars": 202}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -0.00034, "1": -0.00026, "2": -0.00107, "3": 0.00223, "4": 0.00098, "5": 0.0008, "6": -7e-05}, "month": {"1": -0.00099, "2": 0.00197, "3": -0.00128, "4": -0.00049, "5": 0.00031, "6": 0.00069, "7": 0.00026, "8": -0.00057, "9": 0.00015, "10": -0.00207, "11": 0.00495, "12": 0.00121}}`

## Trades (OOS)
`{"n_trades": 411, "trades_per_year": 140.1, "win_rate": 0.35, "avg_trade": 0.0062, "median_trade": -0.0438, "avg_win": 0.1989, "avg_loss": -0.0978, "profit_factor": 1.097, "payoff": 2.034, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.031, "max_consec_losses": 16, "avg_bars": 23.0, "avg_bars_win": 38.4, "avg_bars_loss": 14.7, "avg_mfe": 0.1996, "avg_mae": -0.1027, "edge_ratio": 1.944, "exit_reasons": {"signal": 411}, "long_short": {"-1": {"count": 211, "mean": -0.0064}, "1": {"count": 200, "mean": 0.0195}}}`

## Robustness
- **delay**: `{"sharpe": 1.138, "sharpe_delayed_1bar": 1.106, "retained": 0.972}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": 1.135, "neighbour_median": 1.091, "share_positive": 1.0, "stability": 0.961}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.117, "sharpe_median": 1.152}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.6436, "random_median_ann": -0.0603, "random_p95_ann": 0.1648, "trades_actual": 911, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.1087, "maxdd_p95": -0.163, "final_p05": 31.295, "final_median": 31.295, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.4444, "terminal_median": 0.1718, "maxdd_p05": -0.5579, "probability_drawdown_below_50pct": 0.102, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2024-01-12 00:00:00", "to": "2024-10-05 00:00:00", "n": 268, "block_return": 0.0202360004676165, "remaining_return": 0.275817083476419}, {"from": "2024-10-06 00:00:00", "to": "2025-06-30 00:00:00", "n": 268, "block_return": 0.07111024473378788, "remaining_return": 0.2152199318173333}, {"from": "2025-07-01 00:00:00", "to": "2026-03-25 00:00:00", "n": 268, "block_return": -0.0934304651891003, "remaining_return": 0.4357801234140824}, {"from": "2026-03-26 00:00:00", "to": "2026-12-18 00:00:00", "n": 268, "block_return": 0.3138721874865393, "remaining_return": -0.009314200444191826}], "positive_remaining": 3, "worst_remaining_return": -0.009314200444191826, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 465, "mean": 0.0053, "hit": 0.484, "t": 1.59, "per_bar": 0.0053}, "2": {"n": 465, "mean": 0.0092, "hit": 0.482, "t": 2.13, "per_bar": 0.0046}, "3": {"n": 465, "mean": 0.0124, "hit": 0.514, "t": 2.81, "per_bar": 0.00413}, "5": {"n": 465, "mean": 0.0115, "hit": 0.49, "t": 2.16, "per_bar": 0.0023}, "10": {"n": 465, "mean": 0.0205, "hit": 0.492, "t": 2.52, "per_bar": 0.00205}, "15": {"n": 465, "mean": 0.0467, "hit": 0.518, "t": 3.9, "per_bar": 0.00311}, "20": {"n": 465, "mean": 0.0586, "hit": 0.488, "t": 4.13, "per_bar": 0.00293}, "40": {"n": 465, "mean": 0.1712, "hit": 0.527, "t": 3.75, "per_bar": 0.00428}, "60": {"n": 463, "mean": 0.2281, "hit": 0.503, "t": 4.4, "per_bar": 0.0038}, "best_holding_bars": 60}`
![hold](charts/H023_supertrend_flip_crypto_major_1d_hold.png)
- Event study short: `{"1": {"n": 472, "mean": -0.0097, "hit": 0.47, "t": -1.11, "per_bar": -0.00973}, "2": {"n": 472, "mean": -0.0134, "hit": 0.458, "t": -1.17, "per_bar": -0.0067}, "3": {"n": 472, "mean": -0.004, "hit": 0.481, "t": -0.57, "per_bar": -0.00133}, "5": {"n": 472, "mean": -0.0097, "hit": 0.485, "t": -1.05, "per_bar": -0.00194}, "10": {"n": 472, "mean": -0.0292, "hit": 0.502, "t": -1.78, "per_bar": -0.00292}, "15": {"n": 472, "mean": -0.0353, "hit": 0.5, "t": -1.78, "per_bar": -0.00235}, "20": {"n": 472, "mean": -0.027, "hit": 0.523, "t": -1.64, "per_bar": -0.00135}, "40": {"n": 472, "mean": -0.0931, "hit": 0.542, "t": -3.01, "per_bar": -0.00233}, "60": {"n": 469, "mean": -0.2064, "hit": 0.522, "t": -2.98, "per_bar": -0.00344}, "best_holding_bars": 3}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 20, "n": 465, "mean": 0.0564, "hit": 0.486, "per_bar": 0.0028, "t": 3.9777}, {"stop": 0.05, "target": NaN, "max_hold": 20, "n": 465, "mean": 0.0399, "hit": 0.2516, "per_bar": 0.0045, "t": 3.7996}, {"stop": 0.12, "target": NaN, "max_hold": 20, "n": 465, "mean": 0.0488, "hit": 0.4151, "per_bar": 0.0033, "t": 3.7655}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 465, "mean": 0.169, "hit": 0.5269, "per_bar": 0.0042, "t": 3.7045}, {"stop": 0.08, "target": NaN, "max_hold": 20, "n": 465, "mean": 0.0432, "hit": 0.3419, "per_bar": 0.0036, "t": 3.6989}]`
![exit](charts/H023_supertrend_flip_crypto_major_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.493, "cagr": 0.094, "max_dd": -0.3305}, "vol_target_0.1": {"sharpe": 0.78, "cagr": 0.0856, "max_dd": -0.1411}, "vol_target_0.15": {"sharpe": 0.756, "cagr": 0.12, "max_dd": -0.2065}, "vol_target_0.2": {"sharpe": 0.742, "cagr": 0.1519, "max_dd": -0.2686}, "dd_brake_0.1": {"sharpe": 0.422, "cagr": 0.0552, "max_dd": -0.2311}, "dd_brake_0.2": {"sharpe": 0.28, "cagr": 0.0366, "max_dd": -0.3568}, "equity_ma_60": {"sharpe": 0.554, "cagr": 0.0956, "max_dd": -0.2051}, "equity_ma_182": {"sharpe": 0.275, "cagr": 0.0345, "max_dd": -0.2732}, "best_by_calmar": "vol_target_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: covid_2020, may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +27.6%, Sharpe 1.138, maks. düşüş -32.1%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| covid_2020 | +3.3% | -7.0% |
| may_2021 | -4.5% | -7.2% |
| luna_2022 | +14.2% | -6.5% |
| ftx_2022 | -7.0% | -10.7% |
| aug_2024 | +0.8% | -6.8% |
| oct_2025 | -7.0% | -11.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · 1.058 · -14% / (0.1, 0.2): 3/6 · 1.03 · -19% / (0.12, 0.25): 2/6 · 1.115 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 6/6 · 1.2 · -30% / 0.35: 2/6 · 1.14 · -32% / 0.5: 0/6 · 1.139 · -32% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 2/6 · 0.674 · -27% / 60: 2/6 · 0.628 · -29% / 90: 2/6 · 0.518 · -37% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 0/6 · 1.024 · -32% / 0.05: 0/6 · 1.091 · -32% / 0.07: 0/6 · 1.138 · -32% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 2/6 · 1.142 · -33% / 0.1: 3/6 · 1.194 · -32% / 0.15: 1/6 · 1.168 · -32% |

## Walk-forward windows
- 2024-01-12 00:00:00 → 2024-07-11 00:00:00: IS 1.429 / OOS 1.224 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.005`
- 2024-07-12 00:00:00 → 2025-01-09 00:00:00: IS 1.255 / OOS 0.949 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.005`
- 2025-01-10 00:00:00 → 2025-07-10 00:00:00: IS 1.06 / OOS -0.941 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.005`
- 2025-07-11 00:00:00 → 2026-01-08 00:00:00: IS 0.841 / OOS -1.225 — `supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=atr_risk0.005`
- 2026-01-09 00:00:00 → 2026-07-09 00:00:00: IS 0.728 / OOS 0.525 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.005`
- 2026-07-10 00:00:00 → 2026-12-18 00:00:00: IS 0.61 / OOS 2.072 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.005`

## Best variants (full sample, reference only)
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.005: Sharpe 1.135
- supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=atr_risk0.005: Sharpe 1.132
- supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=atr_risk0.01: Sharpe 1.066
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=atr_risk0.01: Sharpe 1.062
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.005: Sharpe 1.05
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.007
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.007
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.993
- supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=vol0.1: Sharpe 0.977
- supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=vol0.2: Sharpe 0.977

## Current targets / signals
```json
{
 "positions": {
  "BTC/USDT": -0.0906,
  "ETH/USDT": -0.0537,
  "SOL/USDT": -0.0537,
  "BNB/USDT": -0.0725,
  "XRP/USDT": -0.0452,
  "ADA/USDT": -0.0329,
  "DOGE/USDT": -0.0395,
  "AVAX/USDT": -0.0352,
  "LINK/USDT": -0.0397,
  "DOT/USDT": -0.0304
 },
 "entry_long_next_open": [
  "LINK/USDT"
 ],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).