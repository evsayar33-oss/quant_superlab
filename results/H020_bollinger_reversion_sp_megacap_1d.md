# H020 — bollinger_reversion on sp_megacap [1d]  ❌ REJECT

- Kind: rule · Source: Bollinger (2001)
- For system: `sp500_shock_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-01 00:00:00 · 30 assets · 251.6 bars/year · survivorship mask: True
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 109 (failed: 0)
- Final variant: `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.01`

## Verdict reasons
- DSR 0.29 < 0.9 (luck not excluded after 109 trials)
- OOS Sharpe (excess of T-bill) 0.082 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H020_bollinger_reversion_sp_megacap_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.88 | 12.88 |
| cagr | 0.0227 | 0.2003 |
| vol | 0.0867 | 0.1624 |
| sharpe | 0.302 | 1.206 |
| sharpe_excess_rf | 0.082 | None |
| sortino | 0.118 | 1.737 |
| max_dd | -0.2196 | -0.279 |
| max_dd_bars | 632 | 314 |
| calmar | 0.103 | 0.718 |
| ulcer | 0.03 | 0.0442 |
| var95 | -0.0037 | -0.0148 |
| cvar95 | -0.0108 | -0.0242 |
| omega | 1.142 | 1.26 |
| tail_ratio | 1.12 | 0.967 |
| skew | -0.022 | -0.292 |
| kurtosis | 130.464 | 15.335 |
| hit_rate | 0.326 | 0.563 |
| turnover_ann | 7.43 | None |

- **Gate Sharpe (excess of T-bill): 0.082**
- Deflated Sharpe: **0.29** · PBO: **0.541** · Reality Check p: **1.0**
- PSR 0.859 · Info ratio -1.262 · Beta 0.3 · Up/Down capture 0.174/0.185
- Sharpe with 2× costs: 0.259 · Walk-forward efficiency: 0.212
- Bootstrap: {'p_sharpe_pos': 0.967, 'cagr_p05': -0.0025, 'maxdd_p05': -0.3154, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 2.16, '2015': 2.75, '2016': -0.22, '2017': 1.09, '2018': 0.01, '2019': 0.3, '2020': 0.1, '2021': 0.44, '2022': -0.35, '2023': 0.56, '2024': 1.4, '2025': 1.0, '2026': 0.24}

![monthly](charts/H020_bollinger_reversion_sp_megacap_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.75, "ann_ret": 0.0394, "bars": 2726}, "bear": {"sharpe": -0.24, "ann_ret": -0.0438, "bars": 515}, "calm": {"sharpe": 0.74, "ann_ret": 0.0394, "bars": 1689}, "stressed": {"sharpe": 0.1, "ann_ret": 0.0118, "bars": 1552}, "vix_lt_20": {"sharpe": 1.61, "ann_ret": 0.0689, "bars": 2352}, "vix_20_30": {"sharpe": -0.89, "ann_ret": -0.0615, "bars": 730}, "vix_ge_30": {"sharpe": -0.63, "ann_ret": -0.2037, "bars": 159}, "curve_inverted": {"sharpe": 0.5, "ann_ret": 0.0188, "bars": 614}, "curve_normal": {"sharpe": 0.3, "ann_ret": 0.0279, "bars": 2627}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0001, "1": 0.0004, "2": -7e-05, "3": -3e-05, "4": 0.00011}, "month": {"1": 0.00019, "2": 0.00028, "3": -0.00014, "4": 0.00035, "5": 2e-05, "6": 0.00015, "7": 8e-05, "8": 8e-05, "9": -0.00026, "10": 0.00052, "11": -8e-05, "12": 8e-05}}`

## Trades (OOS)
`{"n_trades": 560, "trades_per_year": 43.5, "win_rate": 0.7, "avg_trade": 0.0072, "median_trade": 0.012, "avg_win": 0.0252, "avg_loss": -0.0349, "profit_factor": 1.685, "payoff": 0.722, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.285, "max_consec_losses": 10, "avg_bars": 9.2, "avg_bars_win": 6.3, "avg_bars_loss": 16.0, "avg_mfe": 0.0245, "avg_mae": -0.0437, "edge_ratio": 0.56, "exit_reasons": {"signal": 560}, "long_short": {"1": {"count": 560, "mean": 0.0072}}}`

## Robustness
- **delay**: `{"sharpe": 0.916, "sharpe_delayed_1bar": 0.973, "retained": 1.062}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.9, "neighbour_median": 0.77, "share_positive": 1.0, "stability": 0.855}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.834, "sharpe_median": 0.918}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.242, "random_median_ann": 0.2367, "random_p95_ann": 0.2991, "trades_actual": 706, "p_value": 0.44}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0806, "maxdd_p95": -0.1187, "final_p05": 3.5262, "final_median": 3.5262, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.1892, "terminal_median": 0.1895, "maxdd_p05": -0.3701, "probability_drawdown_below_50pct": 0.003, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1395, "mean": 0.0008, "hit": 0.528, "t": 2.41, "per_bar": 0.00077}, "2": {"n": 1395, "mean": 0.0011, "hit": 0.533, "t": 2.17, "per_bar": 0.00057}, "3": {"n": 1395, "mean": 0.0018, "hit": 0.523, "t": 2.71, "per_bar": 0.0006}, "5": {"n": 1395, "mean": 0.0036, "hit": 0.558, "t": 4.09, "per_bar": 0.00072}, "10": {"n": 1395, "mean": 0.0087, "hit": 0.584, "t": 6.69, "per_bar": 0.00087}, "15": {"n": 1394, "mean": 0.0128, "hit": 0.604, "t": 7.65, "per_bar": 0.00086}, "20": {"n": 1391, "mean": 0.0199, "hit": 0.609, "t": 10.08, "per_bar": 0.001}, "40": {"n": 1379, "mean": 0.0351, "hit": 0.65, "t": 12.64, "per_bar": 0.00088}, "60": {"n": 1360, "mean": 0.0544, "hit": 0.678, "t": 15.79, "per_bar": 0.00091}, "best_holding_bars": 60}`
![hold](charts/H020_bollinger_reversion_sp_megacap_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1395, "mean": 0.0316, "hit": 0.6423, "per_bar": 0.0008, "t": 12.2576}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1395, "mean": 0.0286, "hit": 0.6466, "per_bar": 0.0008, "t": 12.2298}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 1395, "mean": 0.0335, "hit": 0.6423, "per_bar": 0.0008, "t": 12.0892}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 1395, "mean": 0.0301, "hit": 0.6315, "per_bar": 0.0008, "t": 11.9523}, {"stop": 0.12, "target": 0.15, "max_hold": 40, "n": 1395, "mean": 0.027, "hit": 0.6358, "per_bar": 0.0008, "t": 11.9192}]`
![exit](charts/H020_bollinger_reversion_sp_megacap_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.302, "cagr": 0.0227, "max_dd": -0.2196}, "vol_target_0.1": {"sharpe": 0.453, "cagr": 0.0344, "max_dd": -0.1317}, "vol_target_0.15": {"sharpe": 0.4, "cagr": 0.036, "max_dd": -0.1604}, "vol_target_0.2": {"sharpe": 0.354, "cagr": 0.0343, "max_dd": -0.2029}, "dd_brake_0.1": {"sharpe": 0.197, "cagr": 0.0118, "max_dd": -0.233}, "dd_brake_0.2": {"sharpe": 0.273, "cagr": 0.0197, "max_dd": -0.2196}, "equity_ma_41": {"sharpe": -0.011, "cagr": -0.001, "max_dd": -0.1812}, "equity_ma_125": {"sharpe": -0.163, "cagr": -0.0078, "max_dd": -0.2155}, "best_by_calmar": "vol_target_0.1"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +8.5%, Sharpe 0.916, maks. düşüş -14.2%, MC P(≤−%50) 0.0%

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
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · 0.932 · -13% / (0.1, 0.2): 2/6 · 0.863 · -16% / (0.12, 0.25): 2/6 · 0.84 · -17% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.854 · -13% / 0.15: 3/6 · 0.885 · -16% / 0.25: 1/6 · 0.916 · -15% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 4/6 · 0.403 · -21% / 60: 5/6 · 0.588 · -17% / 90: 4/6 · 0.636 · -16% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.874 · -20% / 0.05: 0/6 · 0.891 · -18% / 0.07: 0/6 · 0.916 · -14% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.879 · -20% / 0.06: 0/6 · 0.869 · -18% / 0.08: 0/6 · 0.899 · -14% |

## Walk-forward windows
- 2020-12-23 00:00:00 → 2021-06-23 00:00:00: IS 0.984 / OOS 1.153 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.005`
- 2021-06-24 00:00:00 → 2021-12-20 00:00:00: IS 1.138 / OOS 0.109 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.01`
- 2021-12-21 00:00:00 → 2022-06-21 00:00:00: IS 1.035 / OOS -0.952 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only`
- 2022-06-22 00:00:00 → 2022-12-16 00:00:00: IS 0.915 / OOS -0.839 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=vol0.1`
- 2022-12-19 00:00:00 → 2023-06-20 00:00:00: IS 0.611 / OOS 0.269 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005`
- 2023-06-21 00:00:00 → 2023-12-15 00:00:00: IS 1.104 / OOS 2.321 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only`
- 2023-12-18 00:00:00 → 2024-06-17 00:00:00: IS 1.028 / OOS 2.241 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only`
- 2024-06-18 00:00:00 → 2024-12-13 00:00:00: IS 1.218 / OOS 1.999 — `bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=vol0.1`
- 2024-12-16 00:00:00 → 2025-06-17 00:00:00: IS 1.227 / OOS 0.477 — `bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only`
- 2025-06-18 00:00:00 → 2025-12-15 00:00:00: IS 1.585 / OOS 2.388 — `bollinger_reversion|n=20,k=2.5|f=trend_sma200|x=signal_only`
- 2025-12-16 00:00:00 → 2026-06-16 00:00:00: IS 2.066 / OOS 3.436 — `bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=atr_risk0.01`
- 2026-06-17 00:00:00 → 2026-12-01 00:00:00: IS 2.511 / OOS -0.813 — `bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.01`

## Best variants (full sample, reference only)
- bollinger_reversion|n=30,k=2.5|f=trend_sma200|x=signal_only|size=atr_risk0.02: Sharpe 1.005
- bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=vol0.1: Sharpe 0.922
- bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=vol0.2: Sharpe 0.922
- bollinger_reversion|n=30,k=2.5|f=trend_sma200|x=signal_only|size=atr_risk0.01: Sharpe 0.907
- bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.01: Sharpe 0.9
- bollinger_reversion|n=30,k=1.5|f=low_vol|x=signal_only|size=atr_risk0.005: Sharpe 0.895
- bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=atr_risk0.01: Sharpe 0.895
- bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=vol0.1: Sharpe 0.889
- bollinger_reversion|n=30,k=2.0|f=low_vol|x=signal_only|size=vol0.2: Sharpe 0.889
- bollinger_reversion|n=20,k=2.0|f=trend_sma200|x=signal_only|size=atr_risk0.005: Sharpe 0.889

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
  "AAPL",
  "AMZN",
  "GOOGL",
  "BRK-B",
  "V",
  "PG",
  "MA",
  "HD",
  "COST",
  "AVGO",
  "LLY",
  "PEP",
  "WMT",
  "CSCO",
  "META"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).