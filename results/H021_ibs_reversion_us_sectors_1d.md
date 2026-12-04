# H021 — ibs_reversion on us_sectors [1d]  🟡 WATCH

- Kind: rule · Source: Internal Bar Strength
- For system: `sp500_shock_quant`
- Data: 2010-01-04 00:00:00 → 2026-12-01 00:00:00 · 11 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0002, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 57 (failed: 0)
- Final variant: `ibs_reversion|lo=0.3,hi=0.8|f=none|x=signal_only`

## Verdict reasons
- DSR 0.809 < 0.9 (luck not excluded after 57 trials)
- OOS Sharpe (excess of T-bill) 0.256 < 0.5
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H021_ibs_reversion_us_sectors_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.88 | 12.88 |
| cagr | 0.0389 | 0.1159 |
| vol | 0.0908 | 0.161 |
| sharpe | 0.466 | 0.762 |
| sharpe_excess_rf | 0.256 | None |
| sortino | 0.357 | 1.066 |
| max_dd | -0.2996 | -0.3634 |
| max_dd_bars | 698 | 329 |
| calmar | 0.13 | 0.319 |
| ulcer | 0.0548 | 0.0539 |
| var95 | -0.0064 | -0.0145 |
| cvar95 | -0.0134 | -0.0241 |
| omega | 1.127 | 1.16 |
| tail_ratio | 1.093 | 0.983 |
| skew | -0.602 | -0.565 |
| kurtosis | 71.477 | 19.155 |
| hit_rate | 0.465 | 0.552 |
| turnover_ann | 49.16 | None |

- **Gate Sharpe (excess of T-bill): 0.256**
- Deflated Sharpe: **0.809** · PBO: **0.212** · Reality Check p: **0.998**
- PSR 0.95 · Info ratio -0.718 · Beta 0.417 · Up/Down capture 0.374/0.379
- Sharpe with 2× costs: 0.249 · Walk-forward efficiency: 0.5
- Bootstrap: {'p_sharpe_pos': 0.982, 'cagr_p05': 0.0023, 'maxdd_p05': -0.3583, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': 0.44, '2015': -0.02, '2016': 0.84, '2017': 1.27, '2018': -1.01, '2019': 0.5, '2020': 0.86, '2021': 2.4, '2022': -0.86, '2023': 0.1, '2024': 0.26, '2025': 0.88, '2026': 0.96}

![monthly](charts/H021_ibs_reversion_us_sectors_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.13, "ann_ret": 0.0765, "bars": 2726}, "bear": {"sharpe": -0.84, "ann_ret": -0.1389, "bars": 515}, "calm": {"sharpe": 1.09, "ann_ret": 0.0529, "bars": 1689}, "stressed": {"sharpe": 0.25, "ann_ret": 0.0307, "bars": 1552}, "vix_lt_20": {"sharpe": 2.03, "ann_ret": 0.1066, "bars": 2352}, "vix_20_30": {"sharpe": -1.01, "ann_ret": -0.0968, "bars": 730}, "vix_ge_30": {"sharpe": -0.93, "ann_ret": -0.27, "bars": 159}, "curve_inverted": {"sharpe": -0.54, "ann_ret": -0.0441, "bars": 614}, "curve_normal": {"sharpe": 0.67, "ann_ret": 0.0625, "bars": 2627}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": -3e-05, "1": 0.00064, "2": -5e-05, "3": 0.00013, "4": 0.00012}, "month": {"1": -1e-05, "2": -0.00021, "3": -0.0001, "4": 0.00075, "5": 0.00036, "6": 0.00025, "7": 0.00037, "8": 7e-05, "9": -0.00015, "10": 0.00016, "11": 0.00051, "12": -1e-05}}`

## Trades (OOS)
`{"n_trades": 2868, "trades_per_year": 222.7, "win_rate": 0.656, "avg_trade": 0.0028, "median_trade": 0.0052, "avg_win": 0.0138, "avg_loss": -0.0181, "profit_factor": 1.45, "payoff": 0.762, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.204, "max_consec_losses": 13, "avg_bars": 3.7, "avg_bars_win": 2.9, "avg_bars_loss": 5.3, "avg_mfe": 0.0118, "avg_mae": -0.0176, "edge_ratio": 0.672, "exit_reasons": {"signal": 2868}, "long_short": {"1": {"count": 2868, "mean": 0.0028}}}`

## Robustness
- **delay**: `{"sharpe": 0.718, "sharpe_delayed_1bar": 0.727, "retained": 1.013}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.718, "neighbour_median": 0.784, "share_positive": 1.0, "stability": 1.092}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.707, "sharpe_median": 0.728}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.1609, "random_median_ann": 0.1085, "random_p95_ann": 0.1377, "trades_actual": 6048, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0423, "maxdd_p95": -0.0604, "final_p05": 4.2346, "final_median": 4.2346, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": -0.5708, "terminal_median": 0.0223, "maxdd_p05": -0.6096, "probability_drawdown_below_50pct": 0.172, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 12371, "mean": 0.0005, "hit": 0.526, "t": 5.18, "per_bar": 0.00052}, "2": {"n": 12366, "mean": 0.0013, "hit": 0.548, "t": 8.78, "per_bar": 0.00067}, "3": {"n": 12365, "mean": 0.002, "hit": 0.557, "t": 10.17, "per_bar": 0.00065}, "5": {"n": 12365, "mean": 0.0033, "hit": 0.578, "t": 13.05, "per_bar": 0.00065}, "10": {"n": 12332, "mean": 0.0061, "hit": 0.596, "t": 17.58, "per_bar": 0.00061}, "15": {"n": 12314, "mean": 0.0092, "hit": 0.611, "t": 21.49, "per_bar": 0.00062}, "20": {"n": 12295, "mean": 0.0116, "hit": 0.62, "t": 23.58, "per_bar": 0.00058}, "40": {"n": 12236, "mean": 0.0221, "hit": 0.665, "t": 33.14, "per_bar": 0.00055}, "60": {"n": 12148, "mean": 0.0315, "hit": 0.679, "t": 39.99, "per_bar": 0.00053}, "best_holding_bars": 60}`
![hold](charts/H021_ibs_reversion_us_sectors_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": 0.15, "max_hold": 40, "n": 12371, "mean": 0.0206, "hit": 0.6614, "per_bar": 0.0005, "t": 32.6419}, {"stop": NaN, "target": 0.1, "max_hold": 40, "n": 12371, "mean": 0.0191, "hit": 0.6666, "per_bar": 0.0005, "t": 32.3267}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 12371, "mean": 0.0211, "hit": 0.66, "per_bar": 0.0005, "t": 32.2672}, {"stop": NaN, "target": NaN, "max_hold": 40, "n": 12371, "mean": 0.0212, "hit": 0.6598, "per_bar": 0.0005, "t": 31.9962}, {"stop": NaN, "target": 0.05, "max_hold": 40, "n": 12371, "mean": 0.0142, "hit": 0.7147, "per_bar": 0.0005, "t": 29.5446}]`
![exit](charts/H021_ibs_reversion_us_sectors_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.466, "cagr": 0.0389, "max_dd": -0.2996}, "vol_target_0.1": {"sharpe": 0.349, "cagr": 0.0325, "max_dd": -0.2939}, "vol_target_0.15": {"sharpe": 0.422, "cagr": 0.0486, "max_dd": -0.3635}, "vol_target_0.2": {"sharpe": 0.43, "cagr": 0.0533, "max_dd": -0.4137}, "dd_brake_0.1": {"sharpe": 0.53, "cagr": 0.0368, "max_dd": -0.2199}, "dd_brake_0.2": {"sharpe": 0.449, "cagr": 0.0353, "max_dd": -0.2744}, "equity_ma_41": {"sharpe": 0.432, "cagr": 0.0209, "max_dd": -0.1177}, "equity_ma_125": {"sharpe": 0.287, "cagr": 0.0139, "max_dd": -0.1836}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **us**. Kapsanan krizler: debt_ceiling_2011, china_2015, q4_2018, covid_2020, bear_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +7.2%, Sharpe 0.718, maks. düşüş -23.9%, MC P(≤−%50) 0.0%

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
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 3/6 · 0.604 · -16% / (0.1, 0.2): 3/6 · 0.651 · -16% / (0.12, 0.25): 3/6 · 0.716 · -19% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/6 · 0.66 · -14% / 0.15: 3/6 · 0.702 · -15% / 0.25: 1/6 · 0.723 · -19% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/6 · 0.3 · -17% / 60: 6/6 · 0.41 · -13% / 90: 6/6 · 0.365 · -23% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 1/6 · 0.677 · -26% / 0.05: 0/6 · 0.685 · -26% / 0.07: 0/6 · 0.705 · -26% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 1/6 · 0.677 · -26% / 0.06: 0/6 · 0.656 · -30% / 0.08: 0/6 · 0.678 · -30% |

## Walk-forward windows
- 2020-12-23 00:00:00 → 2021-06-23 00:00:00: IS 0.852 / OOS 3.269 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2021-06-24 00:00:00 → 2021-12-20 00:00:00: IS 1.673 / OOS 1.673 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2021-12-21 00:00:00 → 2022-06-21 00:00:00: IS 1.941 / OOS -1.875 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2022-06-22 00:00:00 → 2022-12-16 00:00:00: IS 1.59 / OOS 1.349 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2022-12-19 00:00:00 → 2023-06-20 00:00:00: IS 1.497 / OOS 0.52 — `ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only`
- 2023-06-21 00:00:00 → 2023-12-15 00:00:00: IS 1.697 / OOS -0.897 — `ibs_reversion|lo=0.1,hi=0.8|f=trend_sma200|x=signal_only`
- 2023-12-18 00:00:00 → 2024-06-17 00:00:00: IS 1.004 / OOS 2.401 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2024-06-18 00:00:00 → 2024-12-13 00:00:00: IS 0.843 / OOS -0.07 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2024-12-16 00:00:00 → 2025-06-17 00:00:00: IS 0.587 / OOS 0.36 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2025-06-18 00:00:00 → 2025-12-15 00:00:00: IS 0.744 / OOS 1.537 — `ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only`
- 2025-12-16 00:00:00 → 2026-06-16 00:00:00: IS 0.551 / OOS 1.269 — `ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only`
- 2026-06-17 00:00:00 → 2026-12-01 00:00:00: IS 0.602 / OOS 0.677 — `ibs_reversion|lo=0.3,hi=0.8|f=none|x=signal_only`

## Best variants (full sample, reference only)
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only: Sharpe 0.797
- ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only: Sharpe 0.784
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.773
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only|size=atr_risk0.02: Sharpe 0.761
- ibs_reversion|lo=0.2,hi=0.8|f=trend_sma200|x=signal_only: Sharpe 0.755
- ibs_reversion|lo=0.3,hi=0.8|f=trend_sma200|x=signal_only: Sharpe 0.724
- ibs_reversion|lo=0.3,hi=0.8|f=none|x=signal_only: Sharpe 0.718
- ibs_reversion|lo=0.1,hi=0.8|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.716
- ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only|size=atr_risk0.005: Sharpe 0.709
- ibs_reversion|lo=0.2,hi=0.8|f=none|x=signal_only|size=atr_risk0.01: Sharpe 0.701

## Current targets / signals
```json
{
 "positions": {
  "XLF": 0.0909,
  "XLE": 0.0909,
  "XLP": 0.0909,
  "XLB": 0.0909,
  "XLRE": 0.0909
 },
 "entry_long_next_open": [
  "XLF",
  "XLV",
  "XLE"
 ],
 "exit_long_next_open": [
  "XLK",
  "XLI",
  "XLY",
  "XLU",
  "XLC"
 ],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).