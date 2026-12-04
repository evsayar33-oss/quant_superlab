# H039 — macro_risk_switch on metals_etf [1d]  🟡 WATCH

- Kind: strategy · Source: Risk-on / risk-off timing with VIX, yield curve and trend
- For system: `metals`
- Data: 2010-01-04 00:00:00 → 2026-12-01 00:00:00 · 8 assets · 251.6 bars/year · survivorship mask: False
- Costs: {'commission': 0.0002, 'slippage': 0.0003, 'funding_annual': 0.0, 'borrow_annual': 0.0}
- Variants tried (DSR trials): 12 (failed: 0)
- Final variant: `macro_risk_switch|vix_max=25,use_curve=True,trend_n=100`

## Verdict reasons
- DSR 0.61 < 0.9 (luck not excluded after 12 trials)
- OOS Sharpe (excess of T-bill) 0.139 < 0.5
- bootstrap P(SR>0) 0.81 < 0.85
- only 46% of OOS years positive
- with 2x costs it does not beat the equal-weight benchmark
- PBO missing or > 0.5 for multiple trials
- Reality Check p missing or > 0.1

## Walk-forward out-of-sample
![equity](charts/H039_macro_risk_switch_metals_etf_1d_equity.png)

| Metric | Strategy | Equal-weight benchmark |
|---|---|---|
| years | 12.88 | 12.88 |
| cagr | 0.0285 | 0.0804 |
| vol | 0.1713 | 0.2481 |
| sharpe | 0.25 | 0.436 |
| sharpe_excess_rf | 0.139 | None |
| sortino | 0.188 | 0.609 |
| max_dd | -0.4137 | -0.4505 |
| max_dd_bars | 1109 | 890 |
| calmar | 0.069 | 0.178 |
| ulcer | 0.196 | 0.1711 |
| var95 | -0.0167 | -0.0241 |
| cvar95 | -0.0279 | -0.0368 |
| omega | 1.062 | 1.079 |
| tail_ratio | 1.063 | 1.006 |
| skew | -1.235 | -0.463 |
| kurtosis | 16.985 | 5.233 |
| hit_rate | 0.273 | 0.521 |
| turnover_ann | 14.13 | None |

- **Gate Sharpe (excess of T-bill): 0.139**
- Deflated Sharpe: **0.61** · PBO: **0.812** · Reality Check p: **0.82**
- PSR 0.813 · Info ratio -0.364 · Beta 0.476 · Up/Down capture 0.491/0.498
- Sharpe with 2× costs: 0.209 · Walk-forward efficiency: 0.699
- Bootstrap: {'p_sharpe_pos': 0.81, 'cagr_p05': -0.0486, 'maxdd_p05': -0.6726, 'method': 'CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP', 'simulated_paths': 1000, 'is_hypothetical_not_broker_fills': True}
- Yearly OOS Sharpe: {'2014': -2.08, '2015': -0.74, '2016': 0.78, '2017': -0.8, '2018': -0.45, '2019': 1.61, '2020': 1.15, '2021': -2.35, '2022': -0.24, '2023': 0.46, '2024': 0.36, '2025': 2.92, '2026': -0.71}

![monthly](charts/H039_macro_risk_switch_metals_etf_1d_monthly.png)

## Regimes (where does it work?)
`{"bull": {"sharpe": 0.87, "ann_ret": 0.1785, "bars": 2038}, "bear": {"sharpe": -2.29, "ann_ret": -0.1869, "bars": 1203}, "calm": {"sharpe": 0.59, "ann_ret": 0.0808, "bars": 1713}, "stressed": {"sharpe": 0.0, "ann_ret": 0.0004, "bars": 1528}, "vix_lt_20": {"sharpe": 0.67, "ann_ret": 0.1157, "bars": 2352}, "vix_20_30": {"sharpe": -0.69, "ann_ret": -0.122, "bars": 730}, "vix_ge_30": {"sharpe": -2.67, "ann_ret": -0.2775, "bars": 159}, "curve_inverted": {"sharpe": 0.65, "ann_ret": 0.1109, "bars": 614}, "curve_normal": {"sharpe": 0.16, "ann_ret": 0.027, "bars": 2627}}`

## Calendar profile (weekday / month / hour)
`{"weekday": {"0": 0.0002, "1": 0.0, "2": 0.00056, "3": 0.00015, "4": -7e-05}, "month": {"1": 0.00041, "2": 0.00064, "3": -0.00026, "4": -5e-05, "5": -0.0005, "6": 0.00014, "7": 0.0004, "8": 0.00035, "9": 0.00024, "10": -0.00019, "11": 4e-05, "12": 0.00097}}`

## Robustness
- **delay**: `{"sharpe": 0.292, "sharpe_delayed_1bar": 0.209, "retained": 0.716}`
- **neighbourhood**: `{"neighbours": 4, "best_sharpe": 0.291, "neighbour_median": 0.331, "share_positive": 1.0, "stability": 1.137}`
- **noise**: `{"noise_bp": 0.002, "sharpe_min": 0.288, "sharpe_median": 0.292}`

## Timing, take-profit, stop-loss and profit studies (in-sample diagnostics)
- Portfolio overlays (vol target, drawdown brake, equity-curve filter): `{"none": {"sharpe": 0.25, "cagr": 0.0285, "max_dd": -0.4137}, "vol_target_0.1": {"sharpe": 0.097, "cagr": 0.0045, "max_dd": -0.3528}, "vol_target_0.15": {"sharpe": 0.15, "cagr": 0.0113, "max_dd": -0.4261}, "vol_target_0.2": {"sharpe": 0.188, "cagr": 0.0178, "max_dd": -0.468}, "dd_brake_0.1": {"sharpe": 0.303, "cagr": 0.031, "max_dd": -0.3022}, "dd_brake_0.2": {"sharpe": 0.244, "cagr": 0.0259, "max_dd": -0.3185}, "equity_ma_41": {"sharpe": 0.324, "cagr": 0.0354, "max_dd": -0.2617}, "equity_ma_125": {"sharpe": 0.417, "cagr": 0.0509, "max_dd": -0.2623}, "best_by_calmar": "equity_ma_125"}`
> Studies are in-sample diagnostics. To use a better exit, register it (exits: [...]) and let the gate judge it.

## Kasa koruma (kriz testi, teşhis)

Piyasa: **multi**. Kapsanan krizler: euro_2011, gold_crash_2013, covid_2020, rates_2022, tariff_apr_2025. Eşikler ve kabul kuralları `config/protection.yaml` içinde, sonuçlardan önce yazıldı. Bu bölüm stratejiyi DEĞİŞTİRMEZ. Bir kuralı kullanmak için hipoteze `overlays:` olarak ekleyin.

Korumasız (tüm geçmiş): CAGR +3.2%, Sharpe 0.292, maks. düşüş -37.1%, MC P(≤−%50) 0.0%

| Kriz | Getiri | Maks. düşüş |
|---|---|---|
| euro_2011 | -5.5% | -6.2% |
| gold_crash_2013 | +0.0% | 0.0% |
| covid_2020 | +0.7% | -0.8% |
| rates_2022 | -3.7% | -7.1% |
| tariff_apr_2025 | -0.1% | 0.0% |

| Kural | Sonuç (tüm eşikler) | Eşik: krizlerde daha iyi · Sharpe · maks. düşüş |
|---|---|---|
| Kasa düşüş sigortası | ❌ geçmedi | (0.08, 0.16): 2/5 · 0.212 · -32% / (0.1, 0.2): 2/5 · 0.194 · -36% / (0.12, 0.25): 2/5 · 0.155 · -39% |
| Volatilite hedefi | ❌ geçmedi | 0.1: 3/5 · 0.181 · -24% / 0.15: 3/5 · 0.226 · -29% / 0.25: 0/5 · 0.275 · -34% |
| Kasa eğrisi filtresi | ❌ geçmedi | 30: 1/5 · 0.334 · -31% / 60: 0/5 · 0.435 · -26% / 90: 1/5 · 0.443 · -31% |
| Günlük kayıp limiti | ❌ geçmedi | 0.03: 0/5 · 0.198 · -42% / 0.05: 0/5 · 0.237 · -42% / 0.07: 0/5 · 0.268 · -40% |
| Piyasa çöküş bekçisi | ❌ geçmedi | 0.04: 0/5 · 0.27 · -38% / 0.06: 0/5 · 0.29 · -36% / 0.08: 0/5 · 0.296 · -36% |

## Walk-forward windows
- 2020-12-23 00:00:00 → 2021-06-23 00:00:00: IS 0.908 / OOS -1.941 — `macro_risk_switch|vix_max=25,use_curve=False,trend_n=200`
- 2021-06-24 00:00:00 → 2021-12-20 00:00:00: IS 0.652 / OOS -2.397 — `macro_risk_switch|vix_max=20,use_curve=False,trend_n=200`
- 2021-12-21 00:00:00 → 2022-06-21 00:00:00: IS 0.383 / OOS -0.211 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=200`
- 2022-06-22 00:00:00 → 2022-12-16 00:00:00: IS 0.107 / OOS 0.0 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2022-12-19 00:00:00 → 2023-06-20 00:00:00: IS -0.014 / OOS 0.0 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2023-06-21 00:00:00 → 2023-12-15 00:00:00: IS -0.047 / OOS 0.555 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2023-12-18 00:00:00 → 2024-06-17 00:00:00: IS -0.337 / OOS 0.851 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2024-06-18 00:00:00 → 2024-12-13 00:00:00: IS 0.065 / OOS 0.448 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2024-12-16 00:00:00 → 2025-06-17 00:00:00: IS 0.386 / OOS 2.038 — `macro_risk_switch|vix_max=30,use_curve=False,trend_n=100`
- 2025-06-18 00:00:00 → 2025-12-15 00:00:00: IS 0.995 / OOS 3.166 — `macro_risk_switch|vix_max=30,use_curve=True,trend_n=200`
- 2025-12-16 00:00:00 → 2026-06-16 00:00:00: IS 1.702 / OOS -0.147 — `macro_risk_switch|vix_max=25,use_curve=True,trend_n=200`
- 2026-06-17 00:00:00 → 2026-12-01 00:00:00: IS 1.087 / OOS -1.867 — `macro_risk_switch|vix_max=25,use_curve=True,trend_n=100`

## Best variants (full sample, reference only)
- macro_risk_switch|vix_max=30,use_curve=True,trend_n=200: Sharpe 0.414
- macro_risk_switch|vix_max=30,use_curve=False,trend_n=200: Sharpe 0.41
- macro_risk_switch|vix_max=25,use_curve=True,trend_n=200: Sharpe 0.403
- macro_risk_switch|vix_max=25,use_curve=False,trend_n=200: Sharpe 0.402
- macro_risk_switch|vix_max=30,use_curve=False,trend_n=100: Sharpe 0.369
- macro_risk_switch|vix_max=25,use_curve=False,trend_n=100: Sharpe 0.335
- macro_risk_switch|vix_max=30,use_curve=True,trend_n=100: Sharpe 0.326
- macro_risk_switch|vix_max=25,use_curve=True,trend_n=100: Sharpe 0.291
- macro_risk_switch|vix_max=20,use_curve=True,trend_n=200: Sharpe 0.248
- macro_risk_switch|vix_max=20,use_curve=False,trend_n=200: Sharpe 0.236

## Current targets / signals
```json
{}
```

> Survivorship bias: unless a membership mask is used, universes are today's members (upper-bound results).