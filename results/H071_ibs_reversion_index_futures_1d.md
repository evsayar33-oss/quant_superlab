# H071 — ibs_reversion on index_futures [1d]  🟡 WATCH

- Kind: rule · Source: Internal Bar Strength
- For system: `research_only`
- Data: 2008-01-02 00:00:00 → 2026-12-18 00:00:00 · 5 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0001, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 36 (failed: 0)
- Final variant: `ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.005`

## Verdict reasons
- DSR 0.8278154963796029 < 0.9 (luck not excluded after 36 trials)
- OOS Sharpe (excess of T-bill) 0.08145139732175267 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H071_ibs_reversion_index_futures_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.93 | 14.93 |
| cagr | 0.02 | 0.1315 |
| vol | 0.0603 | 0.1764 |
| sharpe | 0.358 | 0.7889486441626933 |
| sharpe_excess_rf | 0.081 | None |
| sortino | 0.114 | 1.106 |
| max_dd | -0.1405 | -0.3329 |
| max_dd_bars | 2013 | 530 |
| calmar | 0.142 | 0.395 |
| ulcer | 0.0626 | 0.07 |
| var95 | -0.0043 | -0.0166 |
| cvar95 | -0.0098 | -0.0264 |
| omega | 1.12 | 1.157 |
| tail_ratio | 1.259 | 0.983 |
| skew | -0.694 | -0.487 |
| kurtosis | 29.273 | 11.749 |
| hit_rate | 0.229 | 0.543 |
| turnover_ann | 31.04 | None |

- **Gate Sharpe (excess of T-bill): 0.08145139732175267**
- Deflated Sharpe: **0.8278154963796029** · PBO: **0.8629690048939641** · Reality Check p: **1.0**
- PSR 0.915 · Info ratio -0.753 · Beta 0.167 · Up/Down capture 0.187/0.192
- Sharpe with 2× costs: 0.15243646708660008 · Walk-forward efficiency: 0.433
- Bootstrap: {'p_sharpe_pos': 0.951, 'cagr_p05': -0.002, 'maxdd_p05': -0.2532, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.72, '2013': 2.6, '2014': -0.14, '2015': -0.05, '2016': 0.2, '2017': 1.33, '2018': -0.95, '2019': 0.24, '2020': 0.94, '2021': 0.9, '2022': -0.59, '2023': 0.3, '2024': 0.38, '2025': 0.71, '2026': 0.87}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H071_ibs_reversion_index_futures_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.79, "ann_ret": 0.0453, "bars": 3172}, "bear": {"sharpe": -1.46, "ann_ret": -0.1064, "bars": 587}, "calm": {"sharpe": 0.73, "ann_ret": 0.0349, "bars": 2032}, "stressed": {"sharpe": 0.08, "ann_ret": 0.006, "bars": 1727}, "vix_lt_20": {"sharpe": 1.51, "ann_ret": 0.0723, "bars": 2817}, "vix_20_30": {"sharpe": -1.15, "ann_ret": -0.0936, "bars": 783}, "vix_ge_30": {"sharpe": -2.81, "ann_ret": -0.3092, "bars": 159}, "curve_inverted": {"sharpe": 0.47, "ann_ret": 0.0283, "bars": 615}, "curve_normal": {"sharpe": 0.34, "ann_ret": 0.0203, "bars": 3144}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00011, "1": 0.00034, "2": -0.00014, "3": 0.0001, "4": 2e-05}, "month": {"1": 0.00031, "2": -5e-05, "3": 5e-05, "4": 0.00021, "5": 0.00015, "6": -5e-05, "7": 0.0002, "8": -5e-05, "9": -3e-05, "10": 4e-05, "11": 0.00016, "12": 0.00011}}`

## Trades (OOS)
`{"n_trades": 1146, "trades_per_year": 76.7, "win_rate": 0.689, "avg_trade": 0.0032, "median_trade": 0.0048, "avg_win": 0.0113, "avg_loss": -0.0148, "profit_factor": 1.692, "payoff": 0.763, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.282, "max_consec_losses": 12, "avg_bars": 2.9, "avg_bars_win": 2.2, "avg_bars_loss": 4.4, "avg_mfe": 0.0112, "avg_mae": -0.0162, "edge_ratio": 0.694, "exit_reasons": {"signal": 1146}, "long_short": {"1": {"count": 1146, "mean": 0.0032}}}`

## Robustness
- **delay**: `{"sharpe": 0.533, "sharpe_delayed_1bar": 0.328, "retained": 0.617}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.529, "neighbour_median": 0.486, "share_positive": 1.0, "stability": 0.918}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.491, "sharpe_median": 0.522}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.1708, "random_median_ann": 0.0832, "random_p95_ann": 0.1225, "trades_actual": 1577, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0371, "maxdd_p95": -0.0568, "final_p05": 0.9168, "final_median": 0.9168, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.4816, "terminal_median": -0.0346, "maxdd_p05": -0.5164, "probability_drawdown_below_50pct": 0.061, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2012-01-10 00:00:00", "to": "2015-10-05 00:00:00", "n": 940, "block_return": 0.1977294482358164, "remaining_return": 0.12210695578306265}, {"from": "2015-10-06 00:00:00", "to": "2019-07-03 00:00:00", "n": 940, "block_return": -0.05511269108372612, "remaining_return": 0.42237125245451773}, {"from": "2019-07-05 00:00:00", "to": "2023-03-28 00:00:00", "n": 940, "block_return": 0.02717234765999479, "remaining_return": 0.3084274981441492}, {"from": "2023-03-29 00:00:00", "to": "2026-12-18 00:00:00", "n": 939, "block_return": 0.15614131028703354, "remaining_return": 0.16247082692508508}], "positive_remaining": 4, "worst_remaining_return": 0.12210695578306265, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 2162, "mean": 0.0005, "hit": 0.538, "t": 1.97, "per_bar": 0.0005}, "2": {"n": 2162, "mean": 0.0014, "hit": 0.57, "t": 4.03, "per_bar": 0.00072}, "3": {"n": 2162, "mean": 0.0021, "hit": 0.567, "t": 4.9, "per_bar": 0.00069}, "5": {"n": 2162, "mean": 0.0026, "hit": 0.576, "t": 4.87, "per_bar": 0.00053}, "10": {"n": 2162, "mean": 0.0055, "hit": 0.591, "t": 7.22, "per_bar": 0.00055}, "15": {"n": 2162, "mean": 0.0085, "hit": 0.616, "t": 9.23, "per_bar": 0.00057}, "20": {"n": 2162, "mean": 0.011, "hit": 0.628, "t": 10.52, "per_bar": 0.00055}, "40": {"n": 2160, "mean": 0.019, "hit": 0.66, "t": 13.05, "per_bar": 0.00047}, "60": {"n": 2147, "mean": 0.0288, "hit": 0.66, "t": 16.08, "per_bar": 0.00048}, "best_holding_bars": 60}`
![hold](charts/H071_ibs_reversion_index_futures_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.1, "max_hold": 40, "n": 2162, "mean": 0.0177, "hit": 0.6573, "per_bar": 0.0005, "t": 12.9708}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 2162, "mean": 0.0184, "hit": 0.6549, "per_bar": 0.0005, "t": 12.7974}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 2162, "mean": 0.0181, "hit": 0.654, "per_bar": 0.0005, "t": 12.4685}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 2162, "mean": 0.0181, "hit": 0.654, "per_bar": 0.0005, "t": 12.4606}, {"stop": 0.12, "target": 0.1, "max_hold": 40, "n": 2162, "mean": 0.0167, "hit": 0.654, "per_bar": 0.0005, "t": 12.2995}]`
![exit](charts/H071_ibs_reversion_index_futures_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.358, "cagr": 0.02, "max_dd": -0.1405}, "vol_target_0.1": {"sharpe": 0.369, "cagr": 0.0307, "max_dd": -0.2307}, "vol_target_0.15": {"sharpe": 0.38, "cagr": 0.0364, "max_dd": -0.25}, "vol_target_0.2": {"sharpe": 0.365, "cagr": 0.0363, "max_dd": -0.2618}, "dd_brake_0.1": {"sharpe": 0.275, "cagr": 0.014, "max_dd": -0.1795}, "dd_brake_0.2": {"sharpe": 0.358, "cagr": 0.02, "max_dd": -0.1405}, "equity_ma_41": {"sharpe": 0.154, "cagr": 0.005, "max_dd": -0.1439}, "equity_ma_125": {"sharpe": 0.154, "cagr": 0.0058, "max_dd": -0.1033}, "best_by_calmar": "vol_target_0.15"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +2.4%, Sharpe 0.533, maks. düşüş -10.0%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -1.8% | -2.2% |
| euro_2011 | +0.0% | 0.0% |
| gold_crash_2013 | +2.9% | -1.5% |
| covid_2020 | +0.0% | 0.0% |
| rates_2022 | -2.7% | -5.1% |
| tariff_apr_2025 | +0.0% | 0.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 1/6 · 0.503 · -10% / (0.1, 0.2): 0/6 · 0.533 · -10% / (0.12, 0.25): 0/6 · 0.533 · -10% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 0/6 · 0.53 · -11% / 0.15: 0/6 · 0.533 · -10% / 0.25: 0/6 · 0.533 · -10% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 1/6 · 0.142 · -14% / 60: 1/6 · 0.196 · -12% / 90: 1/6 · 0.221 · -10% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/6 · 0.498 · -13% / 0.05: 0/6 · 0.498 · -13% / 0.07: 0/6 · 0.533 · -10% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · 0.47 · -13% / 0.06: 0/6 · 0.523 · -10% / 0.08: 0/6 · 0.528 · -10% |

## Walk-forward windows
- 2021-06-22 00:00:00 → 2021-12-16 00:00:00: IS 1.165 / OOS 0.738 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2021-12-17 00:00:00 → 2022-06-16 00:00:00: IS 1.378 / OOS -2.034 — `ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only|size=vol0.2`
- 2022-06-17 00:00:00 → 2022-12-14 00:00:00: IS 0.421 / OOS 2.411 — `ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only|size=vol0.1`
- 2022-12-15 00:00:00 → 2023-06-15 00:00:00: IS 0.91 / OOS 0.491 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2023-06-16 00:00:00 → 2023-12-12 00:00:00: IS 0.949 / OOS -0.463 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2023-12-13 00:00:00 → 2024-06-12 00:00:00: IS 0.518 / OOS 2.483 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2024-06-13 00:00:00 → 2024-12-10 00:00:00: IS 0.613 / OOS -0.562 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2024-12-11 00:00:00 → 2025-06-11 00:00:00: IS 0.586 / OOS -0.295 — `ibs_reversion|lo=0.1,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2025-06-12 00:00:00 → 2025-12-08 00:00:00: IS 0.689 / OOS 1.065 — `ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.005`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 0.898 / OOS 2.259 — `ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2026-06-10 00:00:00 → 2026-12-07 00:00:00: IS 1.165 / OOS -0.171 — `ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2026-12-08 00:00:00 → 2026-12-18 00:00:00: IS 1.218 / OOS 0.0 — `ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.005`

## Best variants (full sample, reference only)
- ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.01: Sharpe 0.594
- ibs_reversion|lo=0.3,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.01: Sharpe 0.591
- ibs_reversion|lo=0.3,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02: Sharpe 0.586
- ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only|size=vol0.2: Sharpe 0.583
- ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02: Sharpe 0.579
- ibs_reversion|lo=0.1,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.02: Sharpe 0.571
- ibs_reversion|lo=0.3,hi=0.8|f=credit_calm|x=signal_only: Sharpe 0.569
- ibs_reversion|lo=0.3,hi=0.8|f=credit_calm|x=signal_only|size=vol0.2: Sharpe 0.569
- ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.01: Sharpe 0.567
- ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only: Sharpe 0.559

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "ES=F",
  "NQ=F",
  "YM=F",
  "NKD=F"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).