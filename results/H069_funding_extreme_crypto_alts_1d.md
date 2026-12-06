# H069 — funding_extreme on crypto_alts [1d]  ❌ REJECT

- Kind: rule · Source: Contrarian crowding logic (Briese 2008) applied to perp funding: extreme positive funding = crowded longs. Funding history: Binance public files (free)
- For system: `research_only`
- Data: 2019-10-01 00:00:00 → 2026-12-04 00:00:00 · 35 assets · 365.4 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 21 (failed: 0)
- Final variant: `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- DSR 0.097 < 0.9 (luck not excluded after 21 trials)
- OOS Sharpe (excess of T-bill) -0.459 < 0.5
- OOS MaxDD -0.7481 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.261 < 0.85
- only 0% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H069_funding_extreme_crypto_alts_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 3.15 | 3.15 |
| cagr | -0.2502 | -0.1833 |
| vol | 0.4748 | 0.7085 |
| sharpe | -0.37 | 0.072 |
| sharpe_excess_rf | -0.459 | None |
| sortino | -0.657 | 0.1 |
| max_dd | -0.7481 | -0.8702 |
| max_dd_bars | 1131 | 728 |
| calmar | -0.334 | -0.211 |
| ulcer | 0.5452 | 0.561 |
| var95 | -0.0391 | -0.0567 |
| cvar95 | -0.0568 | -0.0862 |
| omega | 0.942 | 1.01 |
| tail_ratio | 0.983 | 0.982 |
| skew | 0.345 | -0.284 |
| kurtosis | 6.905 | 2.94 |
| hit_rate | 0.472 | 0.507 |
| turnover_ann | 13.22 | None |

- **Gate Sharpe (excess of T-bill): -0.459**
- Deflated Sharpe: **0.097** · PBO: **0.608** · Reality Check p: **0.914**
- PSR 0.257 · Info ratio -0.312 · Beta 0.198 · Up/Down capture 0.172/0.209
- Sharpe with 2× costs: -0.4 · Walk-forward efficiency: None
- Bootstrap: {'p_sharpe_pos': 0.261, 'cagr_p05': -0.515, 'maxdd_p05': -0.9229, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2023': -2.66, '2024': -0.43, '2025': 0.0, '2026': -0.03}

![monthly](charts/H069_funding_extreme_crypto_alts_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.07, "ann_ret": -0.0318, "bars": 830}, "bear": {"sharpe": -1.06, "ann_ret": -0.5481, "bars": 320}, "calm": {"sharpe": 0.87, "ann_ret": 0.2697, "bars": 532}, "stressed": {"sharpe": -0.96, "ann_ret": -0.5587, "bars": 618}, "vix_lt_20": {"sharpe": -0.38, "ann_ret": -0.1719, "bars": 927}, "vix_20_30": {"sharpe": -0.31, "ann_ret": -0.1727, "bars": 199}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00143, "1": 0.00183, "2": -0.00188, "3": -0.00327, "4": 0.00108, "5": 0.00216, "6": -0.00471}, "month": {"1": 0.00023, "2": -0.00464, "3": -0.00342, "4": 0.00239, "5": 0.00157, "6": -0.00168, "7": 0.00188, "8": 0.00041, "9": 0.00066, "10": -0.00049, "11": 0.00123, "12": -0.00448}}`

## Trades (OOS)
`{"n_trades": 207, "trades_per_year": 65.8, "win_rate": 0.599, "avg_trade": 0.0143, "median_trade": 0.038, "avg_win": 0.1517, "avg_loss": -0.191, "profit_factor": 1.187, "payoff": 0.794, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.094, "max_consec_losses": 7, "avg_bars": 30.3, "avg_bars_win": 23.2, "avg_bars_loss": 40.9, "avg_mfe": 0.1898, "avg_mae": -0.1783, "edge_ratio": 1.064, "exit_reasons": {"signal": 207}, "long_short": {"-1": {"count": 61, "mean": 0.0407}, "1": {"count": 146, "mean": 0.0032}}}`

## Robustness
- **delay**: `{"sharpe": -0.236, "sharpe_delayed_1bar": -0.172, "retained": null}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": -0.222, "neighbour_median": -0.599, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.241, "sharpe_median": -0.238}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.2006, "random_median_ann": -0.2096, "random_p95_ann": 0.1818, "trades_actual": 452, "p_value": 0.48}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.4724, "maxdd_p95": -0.5976, "final_p05": -0.1707, "final_median": -0.1707, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.9054, "terminal_median": -0.6578, "maxdd_p05": -0.933, "probability_drawdown_below_50pct": 0.948, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 509, "mean": 0.0027, "hit": 0.517, "t": 1.11, "per_bar": 0.00273}, "2": {"n": 508, "mean": -0.0003, "hit": 0.451, "t": -0.08, "per_bar": -0.00015}, "3": {"n": 508, "mean": 0.0027, "hit": 0.474, "t": 0.55, "per_bar": 0.00091}, "5": {"n": 507, "mean": 0.0062, "hit": 0.473, "t": 1.03, "per_bar": 0.00124}, "10": {"n": 505, "mean": 0.0122, "hit": 0.475, "t": 1.55, "per_bar": 0.00122}, "15": {"n": 501, "mean": 0.0089, "hit": 0.485, "t": 1.1, "per_bar": 0.00059}, "20": {"n": 496, "mean": 0.0217, "hit": 0.452, "t": 1.66, "per_bar": 0.00109}, "40": {"n": 494, "mean": 0.0483, "hit": 0.447, "t": 2.29, "per_bar": 0.00121}, "60": {"n": 490, "mean": 0.0621, "hit": 0.473, "t": 2.56, "per_bar": 0.00103}, "best_holding_bars": 60}`
![hold](charts/H069_funding_extreme_crypto_alts_1d_hold.png)
- Event study short: `{"1": {"n": 394, "mean": -0.0011, "hit": 0.523, "t": -0.33, "per_bar": -0.00112}, "2": {"n": 394, "mean": -0.0021, "hit": 0.53, "t": -0.46, "per_bar": -0.00105}, "3": {"n": 394, "mean": -0.0048, "hit": 0.553, "t": -0.94, "per_bar": -0.00159}, "5": {"n": 394, "mean": -0.0166, "hit": 0.546, "t": -2.47, "per_bar": -0.00332}, "10": {"n": 394, "mean": -0.045, "hit": 0.492, "t": -3.61, "per_bar": -0.0045}, "15": {"n": 394, "mean": -0.0723, "hit": 0.5, "t": -2.93, "per_bar": -0.00482}, "20": {"n": 394, "mean": -0.0922, "hit": 0.51, "t": -3.46, "per_bar": -0.00461}, "40": {"n": 381, "mean": -0.1851, "hit": 0.504, "t": -4.52, "per_bar": -0.00463}, "60": {"n": 381, "mean": -0.1711, "hit": 0.57, "t": -3.56, "per_bar": -0.00285}, "best_holding_bars": 1}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 509, "mean": 0.0378, "hit": 0.4303, "per_bar": 0.001, "t": 1.8332}, {"stop": NaN, "target": 0.1, "max_hold": 20, "n": 509, "mean": 0.0087, "hit": 0.6306, "per_bar": 0.0007, "t": 1.5557}, {"stop": 0.08, "target": NaN, "max_hold": 40, "n": 509, "mean": 0.0242, "hit": 0.2338, "per_bar": 0.0014, "t": 1.3438}, {"stop": NaN, "target": 0.15, "max_hold": 20, "n": 509, "mean": 0.0085, "hit": 0.5324, "per_bar": 0.0006, "t": 1.3148}, {"stop": 0.03, "target": NaN, "max_hold": 40, "n": 509, "mean": 0.0221, "hit": 0.0786, "per_bar": 0.003, "t": 1.3107}]`
![exit](charts/H069_funding_extreme_crypto_alts_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.37, "cagr": -0.2502, "max_dd": -0.7481}, "vol_target_0.1": {"sharpe": -0.391, "cagr": -0.068, "max_dd": -0.2971}, "vol_target_0.15": {"sharpe": -0.393, "cagr": -0.0953, "max_dd": -0.3715}, "vol_target_0.2": {"sharpe": -0.372, "cagr": -0.1202, "max_dd": -0.4391}, "dd_brake_0.1": {"sharpe": -0.423, "cagr": -0.1273, "max_dd": -0.5305}, "dd_brake_0.2": {"sharpe": -0.461, "cagr": -0.1392, "max_dd": -0.5505}, "equity_ma_60": {"sharpe": 0.12, "cagr": 0.0005, "max_dd": -0.3206}, "equity_ma_182": {"sharpe": 0.392, "cagr": 0.0673, "max_dd": -0.281}, "best_by_calmar": "equity_ma_182"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -15.4%, Sharpe -0.236, maks. düşüş -81.9%, MC P(≤−%50) 16.8%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| may_2021 | +3.9% | -5.9% |
| luna_2022 | -21.5% | -28.0% |
| ftx_2022 | -8.6% | -8.6% |
| aug_2024 | -6.3% | -6.8% |
| oct_2025 | -7.1% | -9.2% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/5 · -0.303 · -15% / (0.1, 0.2): 5/5 · -0.317 · -19% / (0.12, 0.25): 5/5 · -0.245 · -20% |
| Volatilite hedefi | ❌ geçmedi | 0.25: 1/5 · -0.232 · -60% / 0.35: 1/5 · -0.26 · -71% / 0.5: 1/5 · -0.234 · -79% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/5 · -0.697 · -71% / 60: 5/5 · -0.041 · -36% / 90: 5/5 · 0.258 · -38% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 0/5 · -0.367 · -84% / 0.05: 0/5 · -0.269 · -81% / 0.07: 0/5 · -0.305 · -84% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 1/5 · -0.191 · -81% / 0.1: 1/5 · -0.232 · -81% / 0.15: 0/5 · -0.241 · -82% |

## Walk-forward windows
- 2023-10-12 00:00:00 → 2024-04-10 00:00:00: IS -0.156 / OOS -2.676 — `funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=atr_risk0.02`
- 2024-04-11 00:00:00 → 2024-10-09 00:00:00: IS -0.36 / OOS -0.33 — `funding_extreme|n=180,th=1.5|f=none|x=signal_only|size=atr_risk0.02`
- 2024-10-10 00:00:00 → 2025-04-09 00:00:00: IS -0.515 / OOS 1.443 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2025-04-10 00:00:00 → 2025-10-08 00:00:00: IS -0.233 / OOS 2.689 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2025-10-09 00:00:00 → 2026-04-08 00:00:00: IS 0.256 / OOS -1.651 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.02`
- 2026-04-09 00:00:00 → 2026-10-07 00:00:00: IS 0.112 / OOS -0.134 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2026-10-08 00:00:00 → 2026-12-04 00:00:00: IS -0.086 / OOS 1.726 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01: Sharpe -0.222
- funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.285
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.289
- funding_extreme|n=365,th=1.5|f=none|x=signal_only: Sharpe -0.369
- funding_extreme|n=365,th=2.0|f=none|x=signal_only: Sharpe -0.393
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.005: Sharpe -0.412
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=vol0.1: Sharpe -0.428
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=vol0.2: Sharpe -0.428
- funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=atr_risk0.005: Sharpe -0.46
- funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=vol0.1: Sharpe -0.473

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
 "entry_long_next_open": [
  "AVAX/USDT"
 ],
 "exit_long_next_open": [
  "BTC/USDT",
  "ETH/USDT",
  "SOL/USDT",
  "XRP/USDT",
  "LTC/USDT",
  "NEAR/USDT",
  "AAVE/USDT",
  "SAND/USDT",
  "MANA/USDT",
  "AXS/USDT",
  "SNX/USDT",
  "IMX/USDT",
  "INJ/USDT",
  "SUI/USDT",
  "MINA/USDT"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).