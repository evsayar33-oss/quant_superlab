# H069 — funding_extreme on crypto_alts [1d]  ❌ REJECT

- Kind: rule · Source: Contrarian crowding logic (Briese 2008) applied to perp funding: extreme positive funding = crowded longs. Funding history: Binance public files (free)
- For system: `research_only`
- Data: 2019-10-01 00:00:00 → 2026-12-18 00:00:00 · 35 assets · 365.4 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 21 (failed: 0)
- Final variant: `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- DSR 0.09382237524789772 < 0.9 (luck not excluded after 21 trials)
- OOS Sharpe (excess of T-bill) -0.4309829502779342 < 0.5
- OOS MaxDD -0.7481 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.259 < 0.85
- only 25% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H069_funding_extreme_crypto_alts_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 3.19 | 3.19 |
| cagr | -0.2387 | -0.1642 |
| vol | 0.4726 | 0.7064 |
| sharpe | -0.341 | 0.10277126962310458 |
| sharpe_excess_rf | -0.431 | None |
| sortino | -0.617 | 0.143 |
| max_dd | -0.7481 | -0.871 |
| max_dd_bars | 1145 | 742 |
| calmar | -0.319 | -0.189 |
| ulcer | 0.5461 | 0.5656 |
| var95 | -0.0389 | -0.0566 |
| cvar95 | -0.0565 | -0.0857 |
| omega | 0.946 | 1.015 |
| tail_ratio | 0.985 | 0.985 |
| skew | 0.341 | -0.284 |
| kurtosis | 6.969 | 2.95 |
| hit_rate | 0.474 | 0.508 |
| turnover_ann | 13.06 | None |

- **Gate Sharpe (excess of T-bill): -0.4309829502779342**
- Deflated Sharpe: **0.09382237524789772** · PBO: **0.6786296900489397** · Reality Check p: **0.8982035928143712**
- PSR 0.272 · Info ratio -0.323 · Beta 0.2 · Up/Down capture 0.175/0.21
- Sharpe with 2× costs: -0.37170077265546414 · Walk-forward efficiency: None
- Bootstrap: {'p_sharpe_pos': 0.259, 'cagr_p05': -0.5089, 'maxdd_p05': -0.9219, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2023': -2.66, '2024': -0.43, '2025': 0.0, '2026': 0.06}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H069_funding_extreme_crypto_alts_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.07, "ann_ret": -0.0318, "bars": 830}, "bear": {"sharpe": -0.95, "ann_ret": -0.4831, "bars": 334}, "calm": {"sharpe": 0.87, "ann_ret": 0.2697, "bars": 532}, "stressed": {"sharpe": -0.91, "ann_ret": -0.5241, "bars": 632}, "vix_lt_20": {"sharpe": -0.38, "ann_ret": -0.1678, "bars": 928}, "vix_20_30": {"sharpe": -0.21, "ann_ret": -0.1128, "bars": 212}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00128, "1": 0.0018, "2": -0.0018, "3": -0.00322, "4": 0.00117, "5": 0.00217, "6": -0.00448}, "month": {"1": 0.00023, "2": -0.00464, "3": -0.00342, "4": 0.00239, "5": 0.00157, "6": -0.00168, "7": 0.00188, "8": 0.00041, "9": 0.00066, "10": -0.00049, "11": 0.00123, "12": -0.00357}}`

## Trades (OOS)
`{"n_trades": 207, "trades_per_year": 65.0, "win_rate": 0.599, "avg_trade": 0.0143, "median_trade": 0.038, "avg_win": 0.1517, "avg_loss": -0.191, "profit_factor": 1.187, "payoff": 0.794, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.094, "max_consec_losses": 7, "avg_bars": 30.3, "avg_bars_win": 23.2, "avg_bars_loss": 40.9, "avg_mfe": 0.1898, "avg_mae": -0.1783, "edge_ratio": 1.064, "exit_reasons": {"signal": 207}, "long_short": {"-1": {"count": 61, "mean": 0.0407}, "1": {"count": 146, "mean": 0.0032}}}`

## Robustness
- **delay**: `{"sharpe": -0.219, "sharpe_delayed_1bar": -0.156, "retained": null}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": -0.206, "neighbour_median": -0.578, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.224, "sharpe_median": -0.22}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.1863, "random_median_ann": -0.1807, "random_p95_ann": 0.0482, "trades_actual": 452, "p_value": 0.52}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.4724, "maxdd_p95": -0.5976, "final_p05": -0.1707, "final_median": -0.1707, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.903, "terminal_median": -0.6376, "maxdd_p05": -0.9209, "probability_drawdown_below_50pct": 0.94, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2023-10-12 00:00:00", "to": "2024-07-28 00:00:00", "n": 291, "block_return": -0.6520733104839959, "remaining_return": 0.20567132897938822}, {"from": "2024-07-29 00:00:00", "to": "2025-05-15 00:00:00", "n": 291, "block_return": 0.8045544531204853, "remaining_return": -0.7675408279252675}, {"from": "2025-05-16 00:00:00", "to": "2026-03-02 00:00:00", "n": 291, "block_return": -0.34776835287597446, "remaining_return": -0.35684624322377867}, {"from": "2026-03-03 00:00:00", "to": "2026-12-18 00:00:00", "n": 291, "block_return": 0.024370526558847465, "remaining_return": -0.5904946274222374}], "positive_remaining": 1, "worst_remaining_return": -0.7675408279252675, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 510, "mean": 0.0027, "hit": 0.516, "t": 1.1, "per_bar": 0.0027}, "2": {"n": 510, "mean": -0.0006, "hit": 0.451, "t": -0.17, "per_bar": -0.00031}, "3": {"n": 510, "mean": 0.0024, "hit": 0.475, "t": 0.47, "per_bar": 0.00079}, "5": {"n": 510, "mean": 0.0058, "hit": 0.473, "t": 0.96, "per_bar": 0.00115}, "10": {"n": 510, "mean": 0.011, "hit": 0.473, "t": 1.41, "per_bar": 0.0011}, "15": {"n": 509, "mean": 0.0064, "hit": 0.477, "t": 0.8, "per_bar": 0.00043}, "20": {"n": 507, "mean": 0.0176, "hit": 0.442, "t": 1.37, "per_bar": 0.00088}, "40": {"n": 496, "mean": 0.046, "hit": 0.446, "t": 2.18, "per_bar": 0.00115}, "60": {"n": 494, "mean": 0.0582, "hit": 0.47, "t": 2.41, "per_bar": 0.00097}, "best_holding_bars": 60}`
![hold](charts/H069_funding_extreme_crypto_alts_1d_hold.png)
- Event study short: `{"1": {"n": 394, "mean": -0.0011, "hit": 0.523, "t": -0.33, "per_bar": -0.00112}, "2": {"n": 394, "mean": -0.0021, "hit": 0.53, "t": -0.46, "per_bar": -0.00105}, "3": {"n": 394, "mean": -0.0048, "hit": 0.553, "t": -0.94, "per_bar": -0.00159}, "5": {"n": 394, "mean": -0.0166, "hit": 0.546, "t": -2.47, "per_bar": -0.00332}, "10": {"n": 394, "mean": -0.045, "hit": 0.492, "t": -3.61, "per_bar": -0.0045}, "15": {"n": 394, "mean": -0.0723, "hit": 0.5, "t": -2.93, "per_bar": -0.00482}, "20": {"n": 394, "mean": -0.0922, "hit": 0.51, "t": -3.46, "per_bar": -0.00461}, "40": {"n": 393, "mean": -0.1687, "hit": 0.519, "t": -4.22, "per_bar": -0.00422}, "60": {"n": 381, "mean": -0.1711, "hit": 0.57, "t": -3.56, "per_bar": -0.00285}, "best_holding_bars": 1}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 510, "mean": 0.0395, "hit": 0.4333, "per_bar": 0.001, "t": 1.9247}, {"stop": NaN, "target": 0.1, "max_hold": 20, "n": 510, "mean": 0.0094, "hit": 0.6314, "per_bar": 0.0007, "t": 1.7017}, {"stop": NaN, "target": 0.15, "max_hold": 20, "n": 510, "mean": 0.0095, "hit": 0.5333, "per_bar": 0.0006, "t": 1.4828}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 510, "mean": 0.0108, "hit": 0.6098, "per_bar": 0.0004, "t": 1.3502}, {"stop": 0.08, "target": NaN, "max_hold": 40, "n": 510, "mean": 0.024, "hit": 0.2333, "per_bar": 0.0014, "t": 1.3347}]`
![exit](charts/H069_funding_extreme_crypto_alts_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.341, "cagr": -0.2387, "max_dd": -0.7481}, "vol_target_0.1": {"sharpe": -0.366, "cagr": -0.0642, "max_dd": -0.2971}, "vol_target_0.15": {"sharpe": -0.366, "cagr": -0.0898, "max_dd": -0.3715}, "vol_target_0.2": {"sharpe": -0.344, "cagr": -0.1131, "max_dd": -0.4391}, "dd_brake_0.1": {"sharpe": -0.395, "cagr": -0.1206, "max_dd": -0.5305}, "dd_brake_0.2": {"sharpe": -0.434, "cagr": -0.1325, "max_dd": -0.5505}, "equity_ma_60": {"sharpe": 0.169, "cagr": 0.0124, "max_dd": -0.3206}, "equity_ma_182": {"sharpe": 0.439, "cagr": 0.0791, "max_dd": -0.281}, "best_by_calmar": "equity_ma_182"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -14.8%, Sharpe -0.219, maks. düşüş -81.9%, MC P(≤−%50) 17.8%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| may_2021 | +3.9% | -5.9% |
| luna_2022 | -21.5% | -28.0% |
| ftx_2022 | -8.6% | -9.0% |
| aug_2024 | -6.3% | -7.1% |
| oct_2025 | -7.1% | -9.3% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/5 · -0.302 · -16% / (0.1, 0.2): 5/5 · -0.316 · -19% / (0.12, 0.25): 5/5 · -0.244 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 1/5 · -0.212 · -60% / 0.35: 1/5 · -0.24 · -71% / 0.5: 1/5 · -0.216 · -79% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/5 · -0.695 · -71% / 60: 5/5 · -0.01 · -36% / 90: 5/5 · 0.287 · -38% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 0/5 · -0.353 · -84% / 0.05: 0/5 · -0.255 · -81% / 0.07: 0/5 · -0.288 · -84% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 1/5 · -0.178 · -81% / 0.1: 1/5 · -0.218 · -81% / 0.15: 0/5 · -0.225 · -82% |

## Walk-forward windows
- 2023-10-12 00:00:00 → 2024-04-10 00:00:00: IS -0.156 / OOS -2.676 — `funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=atr_risk0.02`
- 2024-04-11 00:00:00 → 2024-10-09 00:00:00: IS -0.36 / OOS -0.33 — `funding_extreme|n=180,th=1.5|f=none|x=signal_only|size=atr_risk0.02`
- 2024-10-10 00:00:00 → 2025-04-09 00:00:00: IS -0.515 / OOS 1.443 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2025-04-10 00:00:00 → 2025-10-08 00:00:00: IS -0.233 / OOS 2.689 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2025-10-09 00:00:00 → 2026-04-08 00:00:00: IS 0.256 / OOS -1.651 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.02`
- 2026-04-09 00:00:00 → 2026-10-07 00:00:00: IS 0.112 / OOS -0.134 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2026-10-08 00:00:00 → 2026-12-18 00:00:00: IS -0.086 / OOS 2.038 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01: Sharpe -0.206
- funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.266
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.269
- funding_extreme|n=365,th=1.5|f=none|x=signal_only: Sharpe -0.358
- funding_extreme|n=365,th=2.0|f=none|x=signal_only: Sharpe -0.382
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.005: Sharpe -0.399
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=vol0.1: Sharpe -0.416
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=vol0.2: Sharpe -0.416
- funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=atr_risk0.005: Sharpe -0.449
- funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=vol0.1: Sharpe -0.461

## Current targets / signals
```json
{
 "positions": {
  "ADA/USDT": 0.0677,
  "AVAX/USDT": 0.0657,
  "ETC/USDT": 0.0834,
  "XLM/USDT": 0.0804,
  "CRV/USDT": 0.0492,
  "OP/USDT": 0.0443,
  "ARB/USDT": 0.0491
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).