# H021 — ibs_reversion on us_sectors [1d]  🟡 WATCH

- Kind: rule · Source: Internal Bar Strength
- For system: `sp500_shock_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-04 00:00:00 · 11 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0002, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 57 (failed: 0)
- Final variant: `ibs_reversion|lo=0.3,hi=0.8|f=none|x=signal_only`

## Verdict reasons
- DSR 0.822 < 0.9 (luck not excluded after 57 trials)
- OOS Sharpe (excess of T-bill) 0.272 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H021_ibs_reversion_us_sectors_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.89 | 12.89 |
| cagr | 0.0405 | 0.1171 |
| vol | 0.0909 | 0.161 |
| sharpe | 0.482 | 0.769 |
| sharpe_excess_rf | 0.272 | None |
| sortino | 0.38 | 1.076 |
| max_dd | -0.2876 | -0.3634 |
| max_dd_bars | 697 | 329 |
| calmar | 0.141 | 0.322 |
| ulcer | 0.0509 | 0.0538 |
| var95 | -0.0064 | -0.0145 |
| cvar95 | -0.0134 | -0.0241 |
| omega | 1.131 | 1.162 |
| tail_ratio | 1.092 | 0.983 |
| skew | -0.602 | -0.566 |
| kurtosis | 71.118 | 19.189 |
| hit_rate | 0.467 | 0.552 |
| turnover_ann | 49.6 | None |

- **Gate Sharpe (excess of T-bill): 0.272**
- Deflated Sharpe: **0.822** · PBO: **0.208** · Reality Check p: **0.998**
- PSR 0.956 · Info ratio -0.717 · Beta 0.419 · Up/Down capture 0.377/0.381
- Sharpe with 2× costs: 0.264 · Walk-forward efficiency: 0.517
- Bootstrap: {'p_sharpe_pos': 0.973, 'cagr_p05': 0.0047, 'maxdd_p05': -0.3629, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 0.43, '2015': -0.04, '2016': 0.85, '2017': 1.23, '2018': -0.98, '2019': 0.68, '2020': 0.84, '2021': 2.39, '2022': -0.86, '2023': 0.09, '2024': 0.26, '2025': 0.91, '2026': 1.04}

![monthly](charts/H021_ibs_reversion_us_sectors_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.13, "ann_ret": 0.0765, "bars": 2727}, "bear": {"sharpe": -0.78, "ann_ret": -0.1291, "bars": 516}, "calm": {"sharpe": 1.1, "ann_ret": 0.0531, "bars": 1688}, "stressed": {"sharpe": 0.28, "ann_ret": 0.0338, "bars": 1555}, "vix_lt_20": {"sharpe": 2.05, "ann_ret": 0.108, "bars": 2353}, "vix_20_30": {"sharpe": -0.97, "ann_ret": -0.0933, "bars": 731}, "vix_ge_30": {"sharpe": -0.95, "ann_ret": -0.2753, "bars": 159}, "curve_inverted": {"sharpe": -0.57, "ann_ret": -0.0465, "bars": 614}, "curve_normal": {"sharpe": 0.7, "ann_ret": 0.0649, "bars": 2629}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -3e-05, "1": 0.00066, "2": -5e-05, "3": 0.00013, "4": 0.00014}, "month": {"1": 4e-05, "2": -0.0002, "3": -9e-05, "4": 0.00075, "5": 0.00034, "6": 0.00025, "7": 0.00034, "8": 7e-05, "9": -0.00014, "10": 0.00016, "11": 0.00051, "12": 2e-05}}`

## Trades (OOS)
`{"n_trades": 2933, "trades_per_year": 227.6, "win_rate": 0.66, "avg_trade": 0.003, "median_trade": 0.0054, "avg_win": 0.0139, "avg_loss": -0.0182, "profit_factor": 1.485, "payoff": 0.765, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.216, "max_consec_losses": 13, "avg_bars": 3.7, "avg_bars_win": 2.9, "avg_bars_loss": 5.3, "avg_mfe": 0.0119, "avg_mae": -0.0175, "edge_ratio": 0.681, "exit_reasons": {"signal": 2933}, "long_short": {"1": {"count": 2933, "mean": 0.003}}}`

## Robustness
- **delay**: `{"sharpe": 0.721, "sharpe_delayed_1bar": 0.731, "retained": 1.013}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.721, "neighbour_median": 0.789, "share_positive": 1.0, "stability": 1.093}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.706, "sharpe_median": 0.726}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.1617, "random_median_ann": 0.1162, "random_p95_ann": 0.1257, "trades_actual": 6053, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0429, "maxdd_p95": -0.0618, "final_p05": 4.2538, "final_median": 4.2538, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.5786, "terminal_median": 0.0521, "maxdd_p05": -0.6215, "probability_drawdown_below_50pct": 0.157, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 12377, "mean": 0.0005, "hit": 0.526, "t": 5.2, "per_bar": 0.00052}, "2": {"n": 12376, "mean": 0.0013, "hit": 0.548, "t": 8.78, "per_bar": 0.00067}, "3": {"n": 12374, "mean": 0.002, "hit": 0.557, "t": 10.18, "per_bar": 0.00066}, "5": {"n": 12366, "mean": 0.0033, "hit": 0.578, "t": 13.05, "per_bar": 0.00065}, "10": {"n": 12353, "mean": 0.0061, "hit": 0.596, "t": 17.7, "per_bar": 0.00061}, "15": {"n": 12323, "mean": 0.0092, "hit": 0.611, "t": 21.48, "per_bar": 0.00061}, "20": {"n": 12313, "mean": 0.0116, "hit": 0.62, "t": 23.6, "per_bar": 0.00058}, "40": {"n": 12243, "mean": 0.0221, "hit": 0.666, "t": 33.1, "per_bar": 0.00055}, "60": {"n": 12166, "mean": 0.0315, "hit": 0.679, "t": 40.08, "per_bar": 0.00053}, "best_holding_bars": 60}`
![hold](charts/H021_ibs_reversion_us_sectors_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.15, "max_hold": 40, "n": 12377, "mean": 0.0206, "hit": 0.6616, "per_bar": 0.0005, "t": 32.6489}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 12377, "mean": 0.0191, "hit": 0.6668, "per_bar": 0.0005, "t": 32.3326}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 12377, "mean": 0.0211, "hit": 0.6603, "per_bar": 0.0005, "t": 32.2748}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 12377, "mean": 0.0212, "hit": 0.6601, "per_bar": 0.0005, "t": 32.004}, {"stop": NaN, "target": 0.05, "max_hold": 40, "n": 12377, "mean": 0.0143, "hit": 0.7149, "per_bar": 0.0005, "t": 29.5618}]`
![exit](charts/H021_ibs_reversion_us_sectors_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.482, "cagr": 0.0405, "max_dd": -0.2876}, "vol_target_0.1": {"sharpe": 0.359, "cagr": 0.0336, "max_dd": -0.2866}, "vol_target_0.15": {"sharpe": 0.429, "cagr": 0.0496, "max_dd": -0.3565}, "vol_target_0.2": {"sharpe": 0.441, "cagr": 0.055, "max_dd": -0.4033}, "dd_brake_0.1": {"sharpe": 0.508, "cagr": 0.0359, "max_dd": -0.2438}, "dd_brake_0.2": {"sharpe": 0.484, "cagr": 0.0385, "max_dd": -0.2619}, "equity_ma_41": {"sharpe": 0.462, "cagr": 0.0225, "max_dd": -0.1134}, "equity_ma_125": {"sharpe": 0.393, "cagr": 0.0195, "max_dd": -0.1568}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +7.3%, Sharpe 0.721, maks. düşüş -23.9%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | -7.3% | -11.3% |
| china_2015 | -0.5% | -7.0% |
| q4_2018 | -11.3% | -11.2% |
| covid_2020 | -16.6% | -23.9% |
| bear_2022 | -12.0% | -15.1% |
| tariff_apr_2025 | +1.2% | -5.9% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · 0.609 · -16% / (0.1, 0.2): 3/6 · 0.655 · -16% / (0.12, 0.25): 3/6 · 0.72 · -19% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.662 · -14% / 0.15: 3/6 · 0.706 · -15% / 0.25: 1/6 · 0.727 · -19% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.288 · -17% / 60: 6/6 · 0.418 · -12% / 90: 6/6 · 0.372 · -23% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/6 · 0.681 · -26% / 0.05: 0/6 · 0.689 · -26% / 0.07: 0/6 · 0.708 · -26% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.68 · -26% / 0.06: 0/6 · 0.659 · -30% / 0.08: 0/6 · 0.682 · -30% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.858 / OOS 3.195 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.676 / OOS 1.868 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 1.978 / OOS -2.323 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 1.572 / OOS 1.494 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 1.492 / OOS 0.515 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 1.682 / OOS -0.795 — `ibs_reversion|lo=0.1,hi=0.8|f=trend_sma200|x=signal_only`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 1.006 / OOS 2.38 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 0.844 / OOS -0.274 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 0.563 / OOS 0.443 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 0.741 / OOS 1.524 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 0.539 / OOS 1.065 — `ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only`
- 2026-06-18 00:00:00 → 2026-12-04 00:00:00: IS 0.562 / OOS 1.095 — `ibs_reversion|lo=0.3,hi=0.8|f=none|x=signal_only`

## Best variants (full sample, reference only)
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only: Sharpe 0.797
- ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only: Sharpe 0.789
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.776
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only|size=atr_risk0.02: Sharpe 0.763
- ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only: Sharpe 0.763
- ibs_reversion|lo=0.3,hi=0.8|f=trend_sma200|x=signal_only: Sharpe 0.73
- ibs_reversion|lo=0.3,hi=0.8|f=none|x=signal_only: Sharpe 0.721
- ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.718
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.716
- ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.708

## Current targets / signals
```json
{
 "positions": {
  "XLV": 0.0909,
  "XLE": 0.0909
 },
 "entry_long_next_open": [
  "XLK",
  "XLF",
  "XLI",
  "XLY",
  "XLP",
  "XLU",
  "XLC"
 ],
 "exit_long_next_open": [
  "XLE"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).