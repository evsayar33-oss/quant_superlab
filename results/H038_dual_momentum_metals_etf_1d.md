# H038 — dual_momentum on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Antonacci (2014) Dual Momentum Investing
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-18 00:00:00 · 8 assets · 251.7 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 6 (failed: 0)
- Final variant: `dual_momentum|lookback=252,top_n=5`

## Verdict reasons
- selection significance lacks observed complete returns
- DSR 0.0 < 0.9 (luck not excluded after 6 trials)
- OOS Sharpe (excess of T-bill) 0.29149346887933014 < 0.5
- OOS MaxDD -0.5552 worse than -0.45 (local or USD)
- only 54% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1
- INSUFFICIENT_OBSERVED_SELECTION_EVIDENCE

## Walk-forward out-of-sample
![equity](charts/H038_dual_momentum_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.91 | 12.91 |
| cagr | 0.063 | 0.0776 |
| vol | 0.2738 | 0.2487 |
| sharpe | 0.361 | 0.42566426436770677 |
| sharpe_excess_rf | 0.291 | None |
| sortino | 0.397 | 0.593 |
| max_dd | -0.5552 | -0.4505 |
| max_dd_bars | 1158 | 890 |
| calmar | 0.113 | 0.172 |
| ulcer | 0.2804 | 0.1723 |
| var95 | -0.0254 | -0.0242 |
| cvar95 | -0.0439 | -0.0371 |
| omega | 1.075 | 1.077 |
| tail_ratio | 1.07 | 1.009 |
| skew | -0.792 | -0.472 |
| kurtosis | 8.261 | 5.2 |
| hit_rate | 0.447 | 0.522 |
| turnover_ann | 5.19 | None |

- **Gate Sharpe (excess of T-bill): 0.29149346887933014**
- Deflated Sharpe: **0.0** · PBO: **None** · Reality Check p: **None**
- PSR 0.901 · Info ratio -0.041 · Beta 0.881 · Up/Down capture 0.861/0.855
- Sharpe with 2× costs: 0.35198479327605087 · Walk-forward efficiency: 0.829
- Bootstrap: {'p_sharpe_pos': 0.925, 'cagr_p05': -0.0524, 'maxdd_p05': -0.7705, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -0.87, '2015': -0.93, '2016': 0.15, '2017': 1.69, '2018': 0.66, '2019': 1.61, '2020': 0.96, '2021': -0.07, '2022': -1.16, '2023': -2.05, '2024': 0.14, '2025': 2.68, '2026': -0.33}
- Base-cost research (no allocation permission): **WATCH**
- 2× cost pressure (research diagnostic): **AT_OR_BELOW_BASE_COST_BENCHMARK**
- Base costs are modelled; these are not measured live fills.

![monthly](charts/H038_dual_momentum_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.95, "ann_ret": 0.284, "bars": 2038}, "bear": {"sharpe": -0.94, "ann_ret": -0.2121, "bars": 1212}, "calm": {"sharpe": 0.43, "ann_ret": 0.0949, "bars": 1712}, "stressed": {"sharpe": 0.32, "ann_ret": 0.1035, "bars": 1538}, "vix_lt_20": {"sharpe": 0.85, "ann_ret": 0.2119, "bars": 2353}, "vix_20_30": {"sharpe": -0.63, "ann_ret": -0.185, "bars": 738}, "vix_ge_30": {"sharpe": -0.55, "ann_ret": -0.2535, "bars": 159}, "curve_inverted": {"sharpe": -0.24, "ann_ret": -0.0508, "bars": 614}, "curve_normal": {"sharpe": 0.47, "ann_ret": 0.1338, "bars": 2636}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.00154, "1": 0.00055, "2": 0.00052, "3": -0.00054, "4": -4e-05}, "month": {"1": 0.00125, "2": 0.00126, "3": -0.00101, "4": 0.00162, "5": -8e-05, "6": 0.0001, "7": 0.00143, "8": 0.0007, "9": -0.00076, "10": -0.00042, "11": -0.0007, "12": 0.00153}}`

## Robustness
- **delay**: `{"sharpe": 0.298, "sharpe_delayed_1bar": 0.281, "retained": 0.942}`
- **neighbourhood**: `{"neighbours": 3, "best_sharpe": 0.288, "neighbour_median": 0.346, "share_positive": 1.0, "stability": 1.2}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.292, "sharpe_median": 0.302}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.361, "cagr": 0.063, "max_dd": -0.5552}, "vol_target_0.1": {"sharpe": 0.288, "cagr": 0.0263, "max_dd": -0.4069}, "vol_target_0.15": {"sharpe": 0.317, "cagr": 0.0389, "max_dd": -0.5289}, "vol_target_0.2": {"sharpe": 0.319, "cagr": 0.0457, "max_dd": -0.6208}, "dd_brake_0.1": {"sharpe": 0.32, "cagr": 0.0438, "max_dd": -0.4143}, "dd_brake_0.2": {"sharpe": 0.319, "cagr": 0.0474, "max_dd": -0.4204}, "equity_ma_41": {"sharpe": 0.434, "cagr": 0.0689, "max_dd": -0.3598}, "equity_ma_125": {"sharpe": 0.428, "cagr": 0.0733, "max_dd": -0.427}, "best_by_calmar": "equity_ma_41"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +4.2%, Sharpe 0.298, maks. düşüş -48.4%, MC P(≤−%50) 1.7%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| euro_2011 | -24.8% | -26.5% |
| gold_crash_2013 | -3.3% | -6.6% |
| covid_2020 | -15.8% | -31.9% |
| rates_2022 | -14.1% | -17.8% |
| tariff_apr_2025 | -5.7% | -11.5% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 5/5 · 0.23 · -29% / (0.1, 0.2): 5/5 · 0.104 · -42% / (0.12, 0.25): 5/5 · 0.15 · -38% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 5/5 · 0.345 · -29% / 0.15: 4/5 · 0.307 · -38% / 0.25: 3/5 · 0.299 · -43% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 5/5 · -0.01 · -53% / 60: 5/5 · 0.129 · -39% / 90: 5/5 · 0.215 · -40% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 3/5 · 0.292 · -52% / 0.05: 3/5 · 0.29 · -52% / 0.07: 2/5 · 0.294 · -53% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/5 · 0.265 · -52% / 0.06: 0/5 · 0.294 · -48% / 0.08: 0/5 · 0.298 · -48% |

## Walk-forward windows
- 2020-12-24 00:00:00 → 2021-06-24 00:00:00: IS 0.768 / OOS 0.706 — `dual_momentum|lookback=252,top_n=3`
- 2021-06-25 00:00:00 → 2021-12-21 00:00:00: IS 1.002 / OOS -1.532 — `dual_momentum|lookback=126,top_n=5`
- 2021-12-22 00:00:00 → 2022-06-22 00:00:00: IS 0.778 / OOS -1.373 — `dual_momentum|lookback=126,top_n=5`
- 2022-06-23 00:00:00 → 2022-12-19 00:00:00: IS 0.63 / OOS -2.215 — `dual_momentum|lookback=252,top_n=3`
- 2022-12-20 00:00:00 → 2023-06-21 00:00:00: IS 0.355 / OOS -1.751 — `dual_momentum|lookback=252,top_n=3`
- 2023-06-22 00:00:00 → 2023-12-18 00:00:00: IS 0.334 / OOS -1.024 — `dual_momentum|lookback=126,top_n=5`
- 2023-12-19 00:00:00 → 2024-06-18 00:00:00: IS -0.307 / OOS 0.493 — `dual_momentum|lookback=126,top_n=5`
- 2024-06-20 00:00:00 → 2024-12-16 00:00:00: IS -0.334 / OOS 0.301 — `dual_momentum|lookback=252,top_n=5`
- 2024-12-17 00:00:00 → 2025-06-18 00:00:00: IS -0.068 / OOS 2.168 — `dual_momentum|lookback=252,top_n=5`
- 2025-06-20 00:00:00 → 2025-12-16 00:00:00: IS 0.437 / OOS 2.669 — `dual_momentum|lookback=126,top_n=5`
- 2025-12-17 00:00:00 → 2026-06-17 00:00:00: IS 1.054 / OOS 0.515 — `dual_momentum|lookback=252,top_n=5`
- 2026-06-18 00:00:00 → 2026-12-15 00:00:00: IS 1.05 / OOS -1.246 — `dual_momentum|lookback=252,top_n=5`

## Best variants (full sample, reference only)
- dual_momentum|lookback=126,top_n=5: Sharpe 0.428
- dual_momentum|lookback=126,top_n=3: Sharpe 0.384
- dual_momentum|lookback=126,top_n=1: Sharpe 0.366
- dual_momentum|lookback=252,top_n=3: Sharpe 0.346
- dual_momentum|lookback=252,top_n=5: Sharpe 0.288
- dual_momentum|lookback=252,top_n=1: Sharpe 0.203

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).