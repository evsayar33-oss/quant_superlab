# H020 — bollinger_reversion on sp_megacap [1d]  ❌ REJECT

- Kind: rule · Source: Bollinger (2001)
- For system: `sp500_shock_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-04 00:00:00 · 30 assets · 251.7 bars/year · survivorship mask: True
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 109 (failed: 0)
- Final variant: `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- DSR 0.266 < 0.9 (luck not excluded after 109 trials)
- OOS Sharpe (excess of T-bill) 0.052 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H020_bollinger_reversion_sp_megacap_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.89 | 12.89 |
| cagr | 0.0201 | 0.1999 |
| vol | 0.0869 | 0.1624 |
| sharpe | 0.272 | 1.204 |
| sharpe_excess_rf | 0.052 | None |
| sortino | 0.075 | 1.734 |
| max_dd | -0.2196 | -0.279 |
| max_dd_bars | 619 | 314 |
| calmar | 0.091 | 0.716 |
| ulcer | 0.0297 | 0.0442 |
| var95 | -0.0037 | -0.0148 |
| cvar95 | -0.0109 | -0.0242 |
| omega | 1.126 | 1.26 |
| tail_ratio | 1.119 | 0.968 |
| skew | -0.03 | -0.292 |
| kurtosis | 129.232 | 15.342 |
| hit_rate | 0.324 | 0.563 |
| turnover_ann | 7.42 | None |

- **Gate Sharpe (excess of T-bill): 0.052**
- Deflated Sharpe: **0.266** · PBO: **0.564** · Reality Check p: **1.0**
- PSR 0.834 · Info ratio -1.278 · Beta 0.3 · Up/Down capture 0.174/0.188
- Sharpe with 2× costs: 0.229 · Walk-forward efficiency: 0.191
- Bootstrap: {'p_sharpe_pos': 0.95, 'cagr_p05': -0.005, 'maxdd_p05': -0.3249, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 2.1, '2015': 2.7, '2016': -0.18, '2017': 1.11, '2018': 0.01, '2019': 0.4, '2020': 0.08, '2021': 0.49, '2022': -0.42, '2023': 0.55, '2024': 1.65, '2025': 0.86, '2026': -0.06}

![monthly](charts/H020_bollinger_reversion_sp_megacap_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.73, "ann_ret": 0.0382, "bars": 2727}, "bear": {"sharpe": -0.29, "ann_ret": -0.0532, "bars": 516}, "calm": {"sharpe": 0.74, "ann_ret": 0.0393, "bars": 1688}, "stressed": {"sharpe": 0.06, "ann_ret": 0.0066, "bars": 1555}, "vix_lt_20": {"sharpe": 1.58, "ann_ret": 0.0679, "bars": 2353}, "vix_20_30": {"sharpe": -0.97, "ann_ret": -0.0678, "bars": 731}, "vix_ge_30": {"sharpe": -0.65, "ann_ret": -0.2109, "bars": 159}, "curve_inverted": {"sharpe": 0.49, "ann_ret": 0.0185, "bars": 614}, "curve_normal": {"sharpe": 0.26, "ann_ret": 0.0248, "bars": 2629}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0001, "1": 0.0004, "2": -8e-05, "3": -3e-05, "4": 7e-05}, "month": {"1": 0.00017, "2": 0.00028, "3": -0.00014, "4": 0.00035, "5": 2e-05, "6": 0.00014, "7": 8e-05, "8": 8e-05, "9": -0.00026, "10": 0.00052, "11": -8e-05, "12": -4e-05}}`

## Trades (OOS)
`{"n_trades": 559, "trades_per_year": 43.4, "win_rate": 0.701, "avg_trade": 0.0072, "median_trade": 0.012, "avg_win": 0.0252, "avg_loss": -0.0348, "profit_factor": 1.696, "payoff": 0.723, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.288, "max_consec_losses": 10, "avg_bars": 9.2, "avg_bars_win": 6.3, "avg_bars_loss": 16.0, "avg_mfe": 0.0245, "avg_mae": -0.0437, "edge_ratio": 0.562, "exit_reasons": {"signal": 559}, "long_short": {"1": {"count": 559, "mean": 0.0072}}}`

## Robustness
- **delay**: `{"sharpe": 0.892, "sharpe_delayed_1bar": 0.943, "retained": 1.057}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.877, "neighbour_median": 0.769, "share_positive": 1.0, "stability": 0.877}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.799, "sharpe_median": 0.858}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.236, "random_median_ann": 0.2291, "random_p95_ann": 0.2965, "trades_actual": 706, "p_value": 0.4}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0806, "maxdd_p95": -0.1187, "final_p05": 3.5291, "final_median": 3.5291, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.2445, "terminal_median": 0.1496, "maxdd_p05": -0.393, "probability_drawdown_below_50pct": 0.006, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1395, "mean": 0.0008, "hit": 0.529, "t": 2.41, "per_bar": 0.00077}, "2": {"n": 1395, "mean": 0.0011, "hit": 0.533, "t": 2.17, "per_bar": 0.00057}, "3": {"n": 1395, "mean": 0.0018, "hit": 0.522, "t": 2.71, "per_bar": 0.0006}, "5": {"n": 1395, "mean": 0.0036, "hit": 0.557, "t": 4.09, "per_bar": 0.00072}, "10": {"n": 1395, "mean": 0.0087, "hit": 0.584, "t": 6.69, "per_bar": 0.00087}, "15": {"n": 1395, "mean": 0.0127, "hit": 0.604, "t": 7.56, "per_bar": 0.00085}, "20": {"n": 1394, "mean": 0.0197, "hit": 0.608, "t": 9.96, "per_bar": 0.00098}, "40": {"n": 1387, "mean": 0.0352, "hit": 0.65, "t": 12.7, "per_bar": 0.00088}, "60": {"n": 1361, "mean": 0.0545, "hit": 0.678, "t": 15.83, "per_bar": 0.00091}, "best_holding_bars": 60}`
![hold](charts/H020_bollinger_reversion_sp_megacap_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1395, "mean": 0.0312, "hit": 0.6409, "per_bar": 0.0008, "t": 12.0126}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1395, "mean": 0.0282, "hit": 0.6452, "per_bar": 0.0008, "t": 11.9554}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 1395, "mean": 0.0301, "hit": 0.6323, "per_bar": 0.0008, "t": 11.9525}, {"stop": 0.12, "target": 0.15, "max_hold": 40, "n": 1395, "mean": 0.0271, "hit": 0.6366, "per_bar": 0.0008, "t": 11.9219}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 1395, "mean": 0.0331, "hit": 0.6409, "per_bar": 0.0008, "t": 11.8669}]`
![exit](charts/H020_bollinger_reversion_sp_megacap_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.272, "cagr": 0.0201, "max_dd": -0.2196}, "vol_target_0.1": {"sharpe": 0.445, "cagr": 0.0337, "max_dd": -0.1285}, "vol_target_0.15": {"sharpe": 0.387, "cagr": 0.0346, "max_dd": -0.1569}, "vol_target_0.2": {"sharpe": 0.336, "cagr": 0.0322, "max_dd": -0.2029}, "dd_brake_0.1": {"sharpe": 0.162, "cagr": 0.0092, "max_dd": -0.233}, "dd_brake_0.2": {"sharpe": 0.243, "cagr": 0.0171, "max_dd": -0.2196}, "equity_ma_41": {"sharpe": -0.077, "cagr": -0.0034, "max_dd": -0.182}, "equity_ma_125": {"sharpe": -0.142, "cagr": -0.007, "max_dd": -0.2105}, "best_by_calmar": "vol_target_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +8.2%, Sharpe 0.892, maks. düşüş -14.2%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| debt_ceiling_2011 | -5.2% | -11.3% |
| china_2015 | -2.9% | -6.5% |
| q4_2018 | +1.3% | -5.3% |
| covid_2020 | -3.8% | -5.0% |
| bear_2022 | -7.1% | -9.6% |
| tariff_apr_2025 | +0.0% | 0.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · 0.919 · -13% / (0.1, 0.2): 2/6 · 0.85 · -16% / (0.12, 0.25): 2/6 · 0.828 · -17% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.845 · -13% / 0.15: 3/6 · 0.873 · -16% / 0.25: 1/6 · 0.896 · -15% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/6 · 0.403 · -21% / 60: 5/6 · 0.59 · -17% / 90: 4/6 · 0.636 · -16% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.85 · -20% / 0.05: 0/6 · 0.867 · -18% / 0.07: 0/6 · 0.892 · -14% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.855 · -20% / 0.06: 0/6 · 0.845 · -18% / 0.08: 0/6 · 0.875 · -14% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.983 / OOS 1.262 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.005`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.15 / OOS 0.13 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.01`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 1.045 / OOS -1.098 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.915 / OOS -0.823 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=vol0.1`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 0.613 / OOS 0.24 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 1.107 / OOS 2.343 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS 1.033 / OOS 2.234 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS 1.218 / OOS 1.727 — `bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=vol0.1`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS 1.188 / OOS 0.453 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 1.587 / OOS 2.354 — `bollinger_reversion|n=20,k=2.5|f=trend_sma200|x=signal_only`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 2.068 / OOS 3.406 — `bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=atr_risk0.01`
- 2026-06-18 00:00:00 → 2026-12-04 00:00:00: IS 2.491 / OOS -1.222 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- bollinger_reversion|n=30,k=2.5|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 0.996
- bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=vol0.1: Sharpe 0.909
- bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=vol0.2: Sharpe 0.909
- bollinger_reversion|n=30,k=2.5|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 0.9
- bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=vol0.2: Sharpe 0.881
- bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=vol0.1: Sharpe 0.881
- bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=atr_risk0.01: Sharpe 0.881
- bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.005: Sharpe 0.878
- bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.878
- bollinger_reversion|n=30,k=2.5|f=low_vol|x=signal_only|size=atr_risk0.02: Sharpe 0.877

## Current targets / signals
```json
{
 "positions": {
  "NVDA": 0.1786,
  "CRM": 0.1231,
  "NFLX": 0.0942
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "BRK-B",
  "V",
  "PG",
  "MA",
  "HD",
  "COST",
  "LLY",
  "MRK",
  "KO",
  "WMT",
  "CSCO",
  "META"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).