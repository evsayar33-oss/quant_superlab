# H071 — ibs_reversion on index_futures [1d]  🟡 WATCH

- Kind: rule · Source: Internal Bar Strength
- For system: `research_only`
- Data: 2008-01-02 00:00:00 → 2026-12-02 00:00:00 · 5 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0001, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 36 (failed: 0)
- Final variant: `ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.02`

## Verdict reasons
- DSR 0.833 < 0.9 (luck not excluded after 36 trials)
- OOS Sharpe (excess of T-bill) 0.084 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H071_ibs_reversion_index_futures_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 14.89 | 14.89 |
| cagr | 0.0201 | 0.1332 |
| vol | 0.0604 | 0.1761 |
| sharpe | 0.359 | 0.798 |
| sharpe_excess_rf | 0.084 | None |
| sortino | 0.117 | 1.12 |
| max_dd | -0.1405 | -0.3329 |
| max_dd_bars | 2013 | 530 |
| calmar | 0.143 | 0.4 |
| ulcer | 0.0626 | 0.0698 |
| var95 | -0.0043 | -0.0165 |
| cvar95 | -0.0098 | -0.0263 |
| omega | 1.12 | 1.159 |
| tail_ratio | 1.254 | 0.984 |
| skew | -0.693 | -0.49 |
| kurtosis | 29.17 | 11.852 |
| hit_rate | 0.23 | 0.543 |
| turnover_ann | 31.14 | None |

- **Gate Sharpe (excess of T-bill): 0.084**
- Deflated Sharpe: **0.833** · PBO: **0.878** · Reality Check p: **0.998**
- PSR 0.915 · Info ratio -0.764 · Beta 0.168 · Up/Down capture 0.188/0.193
- Sharpe with 2× costs: 0.153 · Walk-forward efficiency: 0.44
- Bootstrap: {'p_sharpe_pos': 0.951, 'cagr_p05': -0.0023, 'maxdd_p05': -0.2491, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2012': 0.72, '2013': 2.6, '2014': -0.14, '2015': -0.05, '2016': 0.2, '2017': 1.33, '2018': -0.95, '2019': 0.24, '2020': 0.94, '2021': 0.9, '2022': -0.59, '2023': 0.3, '2024': 0.38, '2025': 0.71, '2026': 0.9}

![monthly](charts/H071_ibs_reversion_index_futures_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.79, "ann_ret": 0.0453, "bars": 3170}, "bear": {"sharpe": -1.47, "ann_ret": -0.1082, "bars": 577}, "calm": {"sharpe": 0.73, "ann_ret": 0.0349, "bars": 2032}, "stressed": {"sharpe": 0.08, "ann_ret": 0.006, "bars": 1715}, "vix_lt_20": {"sharpe": 1.51, "ann_ret": 0.0724, "bars": 2815}, "vix_20_30": {"sharpe": -1.16, "ann_ret": -0.0948, "bars": 773}, "vix_ge_30": {"sharpe": -2.81, "ann_ret": -0.3091, "bars": 159}, "curve_inverted": {"sharpe": 0.47, "ann_ret": 0.0283, "bars": 615}, "curve_normal": {"sharpe": 0.34, "ann_ret": 0.0204, "bars": 3132}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00011, "1": 0.00034, "2": -0.00014, "3": 0.0001, "4": 2e-05}, "month": {"1": 0.00031, "2": -5e-05, "3": 5e-05, "4": 0.00021, "5": 0.00015, "6": -5e-05, "7": 0.0002, "8": -5e-05, "9": -3e-05, "10": 4e-05, "11": 0.00016, "12": 0.00011}}`

## Trades (OOS)
`{"n_trades": 1146, "trades_per_year": 77.0, "win_rate": 0.689, "avg_trade": 0.0032, "median_trade": 0.0048, "avg_win": 0.0113, "avg_loss": -0.0148, "profit_factor": 1.692, "payoff": 0.763, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.282, "max_consec_losses": 12, "avg_bars": 2.9, "avg_bars_win": 2.2, "avg_bars_loss": 4.4, "avg_mfe": 0.0112, "avg_mae": -0.0162, "edge_ratio": 0.694, "exit_reasons": {"signal": 1146}, "long_short": {"1": {"count": 1146, "mean": 0.0032}}}`

## Robustness
- **delay**: `{"sharpe": 0.563, "sharpe_delayed_1bar": 0.364, "retained": 0.647}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.559, "neighbour_median": 0.571, "share_positive": 1.0, "stability": 1.021}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.525, "sharpe_median": 0.568}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.1963, "random_median_ann": 0.1396, "random_p95_ann": 0.1871, "trades_actual": 1563, "p_value": 0.04}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.06, "maxdd_p95": -0.0881, "final_p05": 1.7029, "final_median": 1.7029, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.4841, "terminal_median": -0.0239, "maxdd_p05": -0.5084, "probability_drawdown_below_50pct": 0.055, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 2162, "mean": 0.0005, "hit": 0.538, "t": 1.97, "per_bar": 0.0005}, "2": {"n": 2162, "mean": 0.0014, "hit": 0.57, "t": 4.03, "per_bar": 0.00072}, "3": {"n": 2162, "mean": 0.0021, "hit": 0.567, "t": 4.9, "per_bar": 0.00069}, "5": {"n": 2162, "mean": 0.0026, "hit": 0.576, "t": 4.87, "per_bar": 0.00053}, "10": {"n": 2162, "mean": 0.0055, "hit": 0.591, "t": 7.22, "per_bar": 0.00055}, "15": {"n": 2160, "mean": 0.0085, "hit": 0.617, "t": 9.25, "per_bar": 0.00057}, "20": {"n": 2160, "mean": 0.0111, "hit": 0.629, "t": 10.58, "per_bar": 0.00055}, "40": {"n": 2151, "mean": 0.0194, "hit": 0.663, "t": 13.37, "per_bar": 0.00048}, "60": {"n": 2134, "mean": 0.0293, "hit": 0.664, "t": 16.31, "per_bar": 0.00049}, "best_holding_bars": 60}`
![hold](charts/H071_ibs_reversion_index_futures_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.1, "max_hold": 40, "n": 2162, "mean": 0.0178, "hit": 0.6577, "per_bar": 0.0005, "t": 13.0913}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 2162, "mean": 0.0185, "hit": 0.6554, "per_bar": 0.0005, "t": 12.9098}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 2162, "mean": 0.0182, "hit": 0.6545, "per_bar": 0.0005, "t": 12.5784}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 2162, "mean": 0.0182, "hit": 0.6545, "per_bar": 0.0005, "t": 12.5707}, {"stop": 0.12, "target": 0.1, "max_hold": 40, "n": 2162, "mean": 0.0167, "hit": 0.6545, "per_bar": 0.0005, "t": 12.3491}]`
![exit](charts/H071_ibs_reversion_index_futures_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.359, "cagr": 0.0201, "max_dd": -0.1405}, "vol_target_0.1": {"sharpe": 0.37, "cagr": 0.0308, "max_dd": -0.2307}, "vol_target_0.15": {"sharpe": 0.38, "cagr": 0.0365, "max_dd": -0.25}, "vol_target_0.2": {"sharpe": 0.365, "cagr": 0.0364, "max_dd": -0.2618}, "dd_brake_0.1": {"sharpe": 0.275, "cagr": 0.014, "max_dd": -0.1795}, "dd_brake_0.2": {"sharpe": 0.359, "cagr": 0.0201, "max_dd": -0.1405}, "equity_ma_41": {"sharpe": 0.154, "cagr": 0.005, "max_dd": -0.1439}, "equity_ma_125": {"sharpe": 0.154, "cagr": 0.0058, "max_dd": -0.1033}, "best_by_calmar": "vol_target_0.15"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: gfc_2008, euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +3.7%, Sharpe 0.563, maks. düşüş -16.2%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gfc_2008 | -6.3% | -7.9% |
| euro_2011 | +0.0% | 0.0% |
| gold_crash_2013 | +5.1% | -1.8% |
| covid_2020 | +0.0% | 0.0% |
| rates_2022 | -5.8% | -10.6% |
| tariff_apr_2025 | +0.0% | 0.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/6 · 0.504 · -14% / (0.1, 0.2): 1/6 · 0.534 · -13% / (0.12, 0.25): 1/6 · 0.508 · -15% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 2/6 · 0.547 · -15% / 0.15: 0/6 · 0.553 · -17% / 0.25: 0/6 · 0.564 · -16% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 1/6 · 0.182 · -18% / 60: 1/6 · 0.374 · -15% / 90: 2/6 · 0.355 · -16% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/6 · 0.532 · -16% / 0.05: 0/6 · 0.539 · -16% / 0.07: 0/6 · 0.563 · -16% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/6 · 0.516 · -17% / 0.06: 0/6 · 0.557 · -16% / 0.08: 0/6 · 0.56 · -16% |

## Walk-forward windows
- 2020-12-21 00:00:00 → 2021-06-21 00:00:00: IS 0.413 / OOS 1.126 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2021-06-22 00:00:00 → 2021-12-16 00:00:00: IS 1.165 / OOS 0.738 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2021-12-17 00:00:00 → 2022-06-16 00:00:00: IS 1.378 / OOS -2.034 — `ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only|size=vol0.2`
- 2022-06-17 00:00:00 → 2022-12-14 00:00:00: IS 0.421 / OOS 2.411 — `ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only|size=vol0.1`
- 2022-12-15 00:00:00 → 2023-06-15 00:00:00: IS 0.91 / OOS 0.491 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2023-06-16 00:00:00 → 2023-12-12 00:00:00: IS 0.949 / OOS -0.463 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2023-12-13 00:00:00 → 2024-06-12 00:00:00: IS 0.518 / OOS 2.483 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2024-06-13 00:00:00 → 2024-12-10 00:00:00: IS 0.612 / OOS -0.562 — `ibs_reversion|lo=0.1,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2024-12-11 00:00:00 → 2025-06-11 00:00:00: IS 0.586 / OOS -0.295 — `ibs_reversion|lo=0.1,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2025-06-12 00:00:00 → 2025-12-08 00:00:00: IS 0.689 / OOS 1.065 — `ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.005`
- 2025-12-09 00:00:00 → 2026-06-09 00:00:00: IS 0.898 / OOS 2.258 — `ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.02`
- 2026-06-10 00:00:00 → 2026-12-02 00:00:00: IS 1.165 / OOS -0.173 — `ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.02`

## Best variants (full sample, reference only)
- ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.01: Sharpe 0.594
- ibs_reversion|lo=0.3,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.01: Sharpe 0.592
- ibs_reversion|lo=0.3,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02: Sharpe 0.586
- ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only|size=vol0.2: Sharpe 0.583
- ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only|size=atr_risk0.02: Sharpe 0.579
- ibs_reversion|lo=0.1,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.02: Sharpe 0.571
- ibs_reversion|lo=0.3,hi=0.8|f=credit_calm|x=signal_only: Sharpe 0.569
- ibs_reversion|lo=0.3,hi=0.8|f=credit_calm|x=signal_only|size=vol0.2: Sharpe 0.569
- ibs_reversion|lo=0.2,hi=0.7|f=credit_calm|x=signal_only|size=atr_risk0.01: Sharpe 0.568
- ibs_reversion|lo=0.2,hi=0.8|f=credit_calm|x=signal_only: Sharpe 0.56

## Current targets / signals
```json
{
 "positions": {},
 "entry_long_next_open": [],
 "exit_long_next_open": [
  "YM=F"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).