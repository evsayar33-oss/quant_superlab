# H013 — supertrend_flip on bist30 [1d]  ❌ REJECT

- Kind: rule · Source: Supertrend (ATR bands)
- For system: `bist_orderflow_quant`
- Data: 2012-01-02 00:00:00 → 2026-12-18 00:00:00 · 29 assets · 256.1 bars/year · survivorship mask: False
- Costs: {'commission': 0.001, 'slippage': 0.001, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 80 (failed: 0)
- Final variant: `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only`

## Verdict reasons
- OOS Sharpe (USD, excess of US T-bill) -0.628451674882932 < 0.5
- OOS MaxDD -0.7689 worse than -0.45 (local or USD)
- with 2x costs it does not beat the equal-weight benchmark
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H013_supertrend_flip_bist30_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 10.93 | 10.93 |
| cagr | 0.1439 | 0.4244 |
| vol | 0.111 | 0.2647 |
| sharpe | 1.267 | 1.469785473458522 |
| sharpe_excess_rf | 1.065 | None |
| sortino | 1.62 | 2.167 |
| max_dd | -0.1894 | -0.3222 |
| max_dd_bars | 685 | 371 |
| calmar | 0.76 | 1.317 |
| ulcer | 0.0704 | 0.0891 |
| var95 | -0.008 | -0.0241 |
| cvar95 | -0.0162 | -0.0377 |
| omega | 1.388 | 1.299 |
| tail_ratio | 1.382 | 1.085 |
| skew | -0.03 | -0.045 |
| kurtosis | 15.428 | 8.843 |
| hit_rate | 0.508 | 0.537 |
| turnover_ann | 5.44 | None |

- **Gate Sharpe (USD, excess of US T-bill): -0.628451674882932**
- Deflated Sharpe: **0.999211673175905** · PBO: **0.4893964110929853** · Reality Check p: **1.0**
- PSR 1.0 · Info ratio -1.151 · Beta 0.255 · Up/Down capture 0.274/0.248
- Sharpe with 2× costs: 1.1668497139095175 · Walk-forward efficiency: 0.855
- Bootstrap: {'p_sharpe_pos': 0.997, 'cagr_p05': 0.0504, 'maxdd_p05': -0.3064, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2016': 0.6, '2017': 2.08, '2018': -1.62, '2019': 1.08, '2020': 2.81, '2021': 2.13, '2022': 4.17, '2023': 0.22, '2024': 1.82, '2025': 0.04, '2026': -0.5}
- Base-cost research (no allocation permission): **REJECT**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.
- In USD: CAGR -0.119 · Sharpe -0.519 · excess-rf Sharpe -0.628 · MaxDD -0.7689

![monthly](charts/H013_supertrend_flip_bist30_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 1.88, "ann_ret": 0.2291, "bars": 2075}, "bear": {"sharpe": -1.64, "ann_ret": -0.1129, "bars": 724}, "calm": {"sharpe": 2.35, "ann_ret": 0.2015, "bars": 1462}, "stressed": {"sharpe": 0.56, "ann_ret": 0.0741, "bars": 1337}, "vix_lt_20": {"sharpe": 0.84, "ann_ret": 0.0689, "bars": 1950}, "vix_20_30": {"sharpe": 2.06, "ann_ret": 0.3403, "bars": 695}, "vix_ge_30": {"sharpe": 1.19, "ann_ret": 0.1473, "bars": 154}, "curve_inverted": {"sharpe": 0.99, "ann_ret": 0.1214, "bars": 613}, "curve_normal": {"sharpe": 1.36, "ann_ret": 0.146, "bars": 2186}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00142, "1": -0.00014, "2": 0.00031, "3": 0.00076, "4": 0.00039}, "month": {"1": 0.00019, "2": 9e-05, "3": -0.00049, "4": 6e-05, "5": -2e-05, "6": 0.00069, "7": 0.00066, "8": 0.00105, "9": 0.00014, "10": 0.00026, "11": 0.00265, "12": 0.00122}}`

## Trades (OOS)
`{"n_trades": 941, "trades_per_year": 86.1, "win_rate": 0.387, "avg_trade": 0.0247, "median_trade": -0.033, "avg_win": 0.1775, "avg_loss": -0.0717, "profit_factor": 1.562, "payoff": 2.476, "expectancy_r": null, "sqn": null, "kelly_fraction": 0.139, "max_consec_losses": 26, "avg_bars": 21.8, "avg_bars_win": 34.8, "avg_bars_loss": 13.6, "avg_mfe": 0.1593, "avg_mae": -0.064, "edge_ratio": 2.489, "exit_reasons": {"signal": 941}, "long_short": {"1": {"count": 941, "mean": 0.0247}}}`

## Robustness
- **delay**: `{"sharpe": 1.232, "sharpe_delayed_1bar": 1.175, "retained": 0.954}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 1.23, "neighbour_median": 1.216, "share_positive": 1.0, "stability": 0.989}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 1.216, "sharpe_median": 1.242}`
- **random_entry**: `{"actual_ret_per_exposure_ann": 0.397, "random_median_ann": 0.3469, "random_p95_ann": 0.385, "trades_actual": 1172, "p_value": 0.0}`
- **mc_trade_shuffle**: `{"maxdd_median": -0.0372, "maxdd_p95": -0.0537, "final_p05": 17.5124, "final_median": 17.5124, "terminal_wealth_order_invariant": true, "terminal_profit_interval_is_not_a_forecast": true, "method": "TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY", "return_uncertainty_method": "USE_OOS_CIRCULAR_BLOCK_BOOTSTRAP_INSTEAD"}`
- **regime_block_path_stress**: `{"method": "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS", "simulated_paths": 1000, "mean_block": 10, "extra_cost_bps": [0.0, 5.0, 15.0], "positive_bar_skip_probability": 0.02, "terminal_p05": 0.5781, "terminal_median": 2.6186, "maxdd_p05": -0.3385, "probability_drawdown_below_50pct": 0.001, "diagnostic_only": true, "not_broker_fills_or_future_forecast": true}`
- **chronological_fragility**: `{"method": "CHRONOLOGICAL_LEAVE_ONE_BLOCK_OUT", "blocks": [{"from": "2015-12-16 00:00:00", "to": "2018-08-21 00:00:00", "n": 700, "block_return": -0.041563768914604546, "remaining_return": 3.534307800815476}, {"from": "2018-08-22 00:00:00", "to": "2021-05-18 00:00:00", "n": 700, "block_return": 0.5654839576238092, "remaining_return": 1.7760392292943656}, {"from": "2021-05-20 00:00:00", "to": "2024-03-01 00:00:00", "n": 700, "block_return": 1.938133669071971, "remaining_return": 0.47911748363965917}, {"from": "2024-03-04 00:00:00", "to": "2026-12-18 00:00:00", "n": 699, "block_return": -0.014195431670437223, "remaining_return": 3.40842436605735}], "positive_remaining": 4, "worst_remaining_return": 0.47911748363965917, "diagnostic_only": true, "not_new_oos_or_promotion": true}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Event study (forward return by bars held): `{"1": {"n": 1661, "mean": -0.0003, "hit": 0.396, "t": -0.52, "per_bar": -0.00028}, "2": {"n": 1661, "mean": 0.0023, "hit": 0.494, "t": 2.9, "per_bar": 0.00117}, "3": {"n": 1661, "mean": 0.0042, "hit": 0.509, "t": 4.21, "per_bar": 0.0014}, "5": {"n": 1661, "mean": 0.0078, "hit": 0.536, "t": 5.8, "per_bar": 0.00156}, "10": {"n": 1661, "mean": 0.012, "hit": 0.543, "t": 6.17, "per_bar": 0.0012}, "15": {"n": 1660, "mean": 0.0208, "hit": 0.567, "t": 8.84, "per_bar": 0.00139}, "20": {"n": 1660, "mean": 0.0302, "hit": 0.582, "t": 10.53, "per_bar": 0.00151}, "40": {"n": 1646, "mean": 0.0599, "hit": 0.608, "t": 13.93, "per_bar": 0.0015}, "60": {"n": 1646, "mean": 0.088, "hit": 0.622, "t": 16.01, "per_bar": 0.00147}, "best_holding_bars": 60}`
![hold](charts/H013_supertrend_flip_bist30_1d_hold.png)
- Best stop / target / max-hold combinations: `[{"stop": NaN, "target": NaN, "max_hold": 40, "n": 1661, "mean": 0.055, "hit": 0.5936, "per_bar": 0.0014, "t": 12.8778}, {"stop": NaN, "target": 0.25, "max_hold": 40, "n": 1661, "mean": 0.0428, "hit": 0.5966, "per_bar": 0.0012, "t": 12.5451}, {"stop": 0.12, "target": NaN, "max_hold": 40, "n": 1661, "mean": 0.0479, "hit": 0.5575, "per_bar": 0.0014, "t": 11.5081}, {"stop": NaN, "target": 0.15, "max_hold": 40, "n": 1661, "mean": 0.0323, "hit": 0.6171, "per_bar": 0.001, "t": 11.3051}, {"stop": 0.12, "target": 0.25, "max_hold": 40, "n": 1661, "mean": 0.0366, "hit": 0.5617, "per_bar": 0.0012, "t": 11.0814}]`
![exit](charts/H013_supertrend_flip_bist30_1d_exit.png)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 1.267, "cagr": 0.1439, "max_dd": -0.1894}, "vol_target_0.1": {"sharpe": 1.204, "cagr": 0.1111, "max_dd": -0.1776}, "vol_target_0.15": {"sharpe": 1.239, "cagr": 0.154, "max_dd": -0.2167}, "vol_target_0.2": {"sharpe": 1.254, "cagr": 0.1903, "max_dd": -0.2467}, "dd_brake_0.1": {"sharpe": 1.256, "cagr": 0.1317, "max_dd": -0.1737}, "dd_brake_0.2": {"sharpe": 1.267, "cagr": 0.1439, "max_dd": -0.1894}, "equity_ma_42": {"sharpe": 1.591, "cagr": 0.1595, "max_dd": -0.1401}, "equity_ma_128": {"sharpe": 1.367, "cagr": 0.1419, "max_dd": -0.1604}, "best_by_calmar": "equity_ma_42"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **bist**. Kapsanan krizler: gezi_2013, lira_aug_2018, covid_2020, agbal_mar_2021, lira_dec_2021, earthquake_2023, imamoglu_mar_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +15.8%, Sharpe 1.232, maks. düşüş -22.1%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| gezi_2013 | -2.8% | -3.8% |
| lira_aug_2018 | +0.8% | -2.0% |
| covid_2020 | -2.1% | -5.7% |
| agbal_mar_2021 | -7.4% | -7.6% |
| lira_dec_2021 | +14.7% | -16.5% |
| earthquake_2023 | +6.0% | -3.5% |
| imamoglu_mar_2025 | -9.0% | -9.7% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 4/7 · 1.131 · -17% / (0.1, 0.2): 3/7 · 1.166 · -19% / (0.12, 0.25): 2/7 · 1.212 · -18% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 4/7 · 1.193 · -14% / 0.15: 4/7 · 1.263 · -18% / 0.25: 2/7 · 1.251 · -22% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 6/7 · 1.102 · -20% / 60: 4/7 · 1.08 · -22% / 90: 5/7 · 1.08 · -20% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 2/7 · 1.194 · -23% / 0.05: 1/7 · 1.232 · -22% / 0.07: 0/7 · 1.227 · -22% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 3/7 · 1.125 · -22% / 0.06: 3/7 · 1.227 · -22% / 0.08: 3/7 · 1.233 · -22% |

## Walk-forward windows
- 2020-11-26 00:00:00 → 2021-05-31 00:00:00: IS 1.131 / OOS 0.733 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only`
- 2021-06-01 00:00:00 → 2021-12-06 00:00:00: IS 1.068 / OOS 5.193 — `supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only`
- 2021-12-07 00:00:00 → 2022-06-08 00:00:00: IS 2.285 / OOS 1.051 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.1`
- 2022-06-09 00:00:00 → 2022-12-09 00:00:00: IS 2.208 / OOS 5.408 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only`
- 2022-12-12 00:00:00 → 2023-06-16 00:00:00: IS 2.884 / OOS 0.826 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only`
- 2023-06-19 00:00:00 → 2023-12-19 00:00:00: IS 2.688 / OOS 2.007 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.1`
- 2023-12-20 00:00:00 → 2024-06-27 00:00:00: IS 2.513 / OOS 3.676 — `supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.1`
- 2024-06-28 00:00:00 → 2024-12-27 00:00:00: IS 2.922 / OOS -0.506 — `supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.1`
- 2024-12-30 00:00:00 → 2025-07-07 00:00:00: IS 2.191 / OOS -1.458 — `supertrend_flip|cfg=(7, 2.0)|f=regime_bench200|x=signal_only|size=vol0.1`
- 2025-07-08 00:00:00 → 2026-01-06 00:00:00: IS 1.983 / OOS 0.937 — `supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only`
- 2026-01-07 00:00:00 → 2026-07-14 00:00:00: IS 1.193 / OOS -0.064 — `supertrend_flip|cfg=(20, 4.0)|f=none|x=signal_only|size=vol0.1`
- 2026-07-16 00:00:00 → 2026-12-18 00:00:00: IS 1.195 / OOS -1.605 — `supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only`

## Best variants (full sample, reference only)
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.256
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.256
- supertrend_flip|cfg=(7, 2.0)|f=none|x=signal_only: Sharpe 1.24
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.232
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.232
- supertrend_flip|cfg=(10, 3.0)|f=none|x=signal_only: Sharpe 1.23
- supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.228
- supertrend_flip|cfg=(10, 2.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.228
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.2: Sharpe 1.227
- supertrend_flip|cfg=(14, 3.0)|f=none|x=signal_only|size=vol0.1: Sharpe 1.227

## Current targets / signals
```json
{
 "positions": {
  "EREGL.IS": 0.0345,
  "THYAO.IS": 0.0345,
  "TOASO.IS": 0.0345,
  "ALARK.IS": 0.0345,
  "TAVHL.IS": 0.0345,
  "PGSUS.IS": 0.0345
 },
 "entry_long_next_open": [],
 "exit_long_next_open": [],
 "entry_short_next_open": []
}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).