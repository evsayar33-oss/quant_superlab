# H069 — funding_extreme on crypto_alts [1d]  ❌ REJECT

- Kind: rule · Source: Contrarian crowding logic (Briese 2008) applied to perp funding: extreme positive funding = crowded longs. Funding history: Binance public files (free)
- For system: `research_only`
- Data: 2019-10-01 00:00:00 → 2026-12-01 00:00:00 · 35 assets · 365.4 bars/year · survivorship mask: False
- Costs: {'commission': 0.0006, 'slippage': 0.0005, 'funding_annual': 0.08, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 21 (failed: 0)
- Final variant: `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- DSR 0.119 < 0.9 (luck not excluded after 21 trials)
- OOS Sharpe (excess of T-bill) -0.404 < 0.5
- OOS MaxDD -0.7481 worse than -0.45 (local or USD)
- bootstrap P(SR>0) 0.305 < 0.85
- only 25% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H069_funding_extreme_crypto_alts_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 3.14 | 3.14 |
| cagr | -0.2297 | -0.1313 |
| vol | 0.474 | 0.7043 |
| sharpe | -0.314 | 0.155 |
| sharpe_excess_rf | -0.404 | None |
| sortino | -0.58 | 0.217 |
| max_dd | -0.7481 | -0.8456 |
| max_dd_bars | 1128 | 725 |
| calmar | -0.307 | -0.155 |
| ulcer | 0.545 | 0.56 |
| var95 | -0.0389 | -0.0565 |
| cvar95 | -0.0564 | -0.0846 |
| omega | 0.95 | 1.022 |
| tail_ratio | 0.987 | 0.985 |
| skew | 0.353 | -0.245 |
| kurtosis | 6.956 | 2.87 |
| hit_rate | 0.473 | 0.508 |
| turnover_ann | 13.21 | None |

- **Gate Sharpe (excess of T-bill): -0.404**
- Deflated Sharpe: **0.119** · PBO: **0.611** · Reality Check p: **0.924**
- PSR 0.29 · Info ratio -0.356 · Beta 0.195 · Up/Down capture 0.172/0.206
- Sharpe with 2× costs: -0.345 · Walk-forward efficiency: None
- Bootstrap: {'p_sharpe_pos': 0.305, 'cagr_p05': -0.497, 'maxdd_p05': -0.9135, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2023': -2.66, '2024': -0.43, '2025': 0.0, '2026': 0.18}

![monthly](charts/H069_funding_extreme_crypto_alts_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": -0.07, "ann_ret": -0.0318, "bars": 830}, "bear": {"sharpe": -0.88, "ann_ret": -0.4557, "bars": 317}, "calm": {"sharpe": 0.87, "ann_ret": 0.2697, "bars": 532}, "stressed": {"sharpe": -0.88, "ann_ret": -0.5111, "bars": 615}, "vix_lt_20": {"sharpe": -0.37, "ann_ret": -0.1641, "bars": 925}, "vix_20_30": {"sharpe": -0.1, "ann_ret": -0.0553, "bars": 198}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00143, "1": 0.00183, "2": -0.00182, "3": -0.00323, "4": 0.00147, "5": 0.00216, "6": -0.00471}, "month": {"1": 0.00023, "2": -0.00464, "3": -0.00342, "4": 0.00239, "5": 0.00157, "6": -0.00168, "7": 0.00188, "8": 0.00041, "9": 0.00066, "10": -0.00049, "11": 0.00123, "12": -0.00372}}`

## Trades (OOS)
`{"n_trades": 205, "trades_per_year": 65.3, "win_rate": 0.6, "avg_trade": 0.0146, "median_trade": 0.038, "avg_win": 0.1526, "avg_loss": -0.1923, "profit_factor": 1.19, "payoff": 0.793, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.096, "max_consec_losses": 7, "avg_bars": 30.5, "avg_bars_win": 23.3, "avg_bars_loss": 41.2, "avg_mfe": 0.1908, "avg_mae": -0.1791, "edge_ratio": 1.066, "exit_reasons": {"signal": 205}, "long_short": {"-1": {"count": 61, "mean": 0.0407}, "1": {"count": 144, "mean": 0.0036}}}`

## Robustness
- **delay**: `{"sharpe": -0.202, "sharpe_delayed_1bar": -0.137, "retained": null}`
- **neighbourhood**: `{"neighbours": 2, "best_sharpe": -0.19, "neighbour_median": -0.56, "share_positive": 0.0, "stability": null}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": -0.206, "sharpe_median": -0.203}`
- **random_entry**: `{"actual_ret_per_exposure_ann": -0.1717, "random_median_ann": -0.0461, "random_p95_ann": 0.1741, "trades_actual": 450, "p_value": 0.64}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.4727, "maxdd_p95": -0.5999, "final_p05": -0.169, "final_median": -0.169, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.9122, "terminal_median": -0.6544, "maxdd_p05": -0.9304, "probability_drawdown_below_50pct": 0.937, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 508, "mean": 0.0031, "hit": 0.518, "t": 1.29, "per_bar": 0.00314}, "2": {"n": 507, "mean": -0.0003, "hit": 0.452, "t": -0.07, "per_bar": -0.00013}, "3": {"n": 507, "mean": 0.0029, "hit": 0.475, "t": 0.57, "per_bar": 0.00096}, "5": {"n": 506, "mean": 0.0063, "hit": 0.474, "t": 1.04, "per_bar": 0.00125}, "10": {"n": 504, "mean": 0.0123, "hit": 0.476, "t": 1.56, "per_bar": 0.00123}, "15": {"n": 496, "mean": 0.0105, "hit": 0.49, "t": 1.29, "per_bar": 0.0007}, "20": {"n": 496, "mean": 0.0217, "hit": 0.452, "t": 1.66, "per_bar": 0.00109}, "40": {"n": 494, "mean": 0.0483, "hit": 0.447, "t": 2.29, "per_bar": 0.00121}, "60": {"n": 488, "mean": 0.0645, "hit": 0.475, "t": 2.65, "per_bar": 0.00107}, "best_holding_bars": 60}`
![hold](charts/H069_funding_extreme_crypto_alts_1d_hold.png)
- Event study short: `{"1": {"n": 394, "mean": -0.0011, "hit": 0.523, "t": -0.33, "per_bar": -0.00112}, "2": {"n": 394, "mean": -0.0021, "hit": 0.53, "t": -0.46, "per_bar": -0.00105}, "3": {"n": 394, "mean": -0.0048, "hit": 0.553, "t": -0.94, "per_bar": -0.00159}, "5": {"n": 394, "mean": -0.0166, "hit": 0.546, "t": -2.47, "per_bar": -0.00332}, "10": {"n": 394, "mean": -0.045, "hit": 0.492, "t": -3.61, "per_bar": -0.0045}, "15": {"n": 394, "mean": -0.0723, "hit": 0.5, "t": -2.93, "per_bar": -0.00482}, "20": {"n": 394, "mean": -0.0922, "hit": 0.51, "t": -3.46, "per_bar": -0.00461}, "40": {"n": 381, "mean": -0.1851, "hit": 0.504, "t": -4.52, "per_bar": -0.00463}, "60": {"n": 381, "mean": -0.1711, "hit": 0.57, "t": -3.56, "per_bar": -0.00285}, "best_holding_bars": 1}`
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.1, "max_hold": 20, "n": 508, "mean": 0.0125, "hit": 0.6358, "per_bar": 0.001, "t": 2.2983}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 508, "mean": 0.043, "hit": 0.439, "per_bar": 0.0011, "t": 2.0912}, {"stop": NaN, "target": 0.15, "max_hold": 20, "n": 508, "mean": 0.0127, "hit": 0.5394, "per_bar": 0.0008, "t": 2.0145}, {"stop": NaN, "target": 0.05, "max_hold": 20, "n": 508, "mean": 0.0073, "hit": 0.7835, "per_bar": 0.0009, "t": 1.7826}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 508, "mean": 0.0139, "hit": 0.6142, "per_bar": 0.0006, "t": 1.7682}]`
![exit](charts/H069_funding_extreme_crypto_alts_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": -0.314, "cagr": -0.2297, "max_dd": -0.7481}, "vol_target_0.1": {"sharpe": -0.342, "cagr": -0.061, "max_dd": -0.2971}, "vol_target_0.15": {"sharpe": -0.339, "cagr": -0.0851, "max_dd": -0.3715}, "vol_target_0.2": {"sharpe": -0.315, "cagr": -0.1068, "max_dd": -0.4391}, "dd_brake_0.1": {"sharpe": -0.37, "cagr": -0.1156, "max_dd": -0.5305}, "dd_brake_0.2": {"sharpe": -0.41, "cagr": -0.1277, "max_dd": -0.5505}, "equity_ma_60": {"sharpe": 0.236, "cagr": 0.0286, "max_dd": -0.3206}, "equity_ma_182": {"sharpe": 0.514, "cagr": 0.0975, "max_dd": -0.281}, "best_by_calmar": "equity_ma_182"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **crypto**. Kapsanan krizler: may_2021, luna_2022, ftx_2022, aug_2024, oct_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR -14.2%, Sharpe -0.202, maks. düşüş -81.9%, MC P(≤−%50) 17.3%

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
| Volatilite hedefi | ❌ geçmedi | 0.25: 1/5 · -0.202 · -60% / 0.35: 1/5 · -0.226 · -71% / 0.5: 1/5 · -0.197 · -79% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/5 · -0.642 · -71% / 60: 5/5 · 0.027 · -36% / 90: 5/5 · 0.329 · -38% |
| Günlük kayıp limiti | ❌ geçmedi | 0.04: 0/5 · -0.332 · -84% / 0.05: 0/5 · -0.234 · -81% / 0.07: 0/5 · -0.271 · -84% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.08: 1/5 · -0.182 · -81% / 0.1: 1/5 · -0.223 · -81% / 0.15: 0/5 · -0.207 · -82% |

## Walk-forward windows
- 2023-10-12 00:00:00 → 2024-04-10 00:00:00: IS -0.156 / OOS -2.676 — `funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=atr_risk0.02`
- 2024-04-11 00:00:00 → 2024-10-09 00:00:00: IS -0.36 / OOS -0.33 — `funding_extreme|n=180,th=1.5|f=none|x=signal_only|size=atr_risk0.02`
- 2024-10-10 00:00:00 → 2025-04-09 00:00:00: IS -0.515 / OOS 1.443 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2025-04-10 00:00:00 → 2025-10-08 00:00:00: IS -0.233 / OOS 2.689 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2025-10-09 00:00:00 → 2026-04-08 00:00:00: IS 0.256 / OOS -1.651 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.02`
- 2026-04-09 00:00:00 → 2026-10-07 00:00:00: IS 0.112 / OOS -0.134 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`
- 2026-10-08 00:00:00 → 2026-12-01 00:00:00: IS -0.086 / OOS 3.581 — `funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.01: Sharpe -0.19
- funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.25
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.02: Sharpe -0.25
- funding_extreme|n=365,th=1.5|f=none|x=signal_only: Sharpe -0.347
- funding_extreme|n=365,th=2.0|f=none|x=signal_only: Sharpe -0.374
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=atr_risk0.005: Sharpe -0.388
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=vol0.1: Sharpe -0.405
- funding_extreme|n=365,th=1.5|f=none|x=signal_only|size=vol0.2: Sharpe -0.405
- funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=atr_risk0.005: Sharpe -0.442
- funding_extreme|n=365,th=2.0|f=none|x=signal_only|size=vol0.1: Sharpe -0.454

## Current targets / signals
```json
{
 "positions": {
  "ADA/USDT": 0.0677,
  "AVAX/USDT": 0.0657,
  "LTC/USDT": 0.0707,
  "ETC/USDT": 0.0834,
  "XLM/USDT": 0.0804,
  "CRV/USDT": 0.0492,
  "OP/USDT": 0.0443,
  "ARB/USDT": 0.0491,
  "SUI/USDT": 0.0629
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "BTC/USDT",
  "ETH/USDT",
  "SOL/USDT",
  "XRP/USDT",
  "UNI/USDT",
  "AAVE/USDT",
  "ALGO/USDT",
  "SAND/USDT",
  "AXS/USDT",
  "SNX/USDT",
  "IMX/USDT",
  "INJ/USDT",
  "MINA/USDT"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).